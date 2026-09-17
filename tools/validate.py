#!/usr/bin/env python3
"""Validate every JSON record against its schema and check referential integrity.

Exit code 0 = dataset consistent, 1 = at least one problem (printed to stderr).
Run from the repository root:  python tools/validate.py
"""
import glob
import json
import os
import sys

from jsonschema import Draft202012Validator, FormatChecker

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def schema(name):
    return Draft202012Validator(load(os.path.join(ROOT, "schema", name)), format_checker=FormatChecker())


def files(pattern):
    return sorted(glob.glob(os.path.join(ROOT, pattern), recursive=True))


def check(validator, path, obj):
    for err in sorted(validator.iter_errors(obj), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in err.path) or "<root>"
        problems.append(f"{rel(path)}: {loc}: {err.message}")


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


modules, platforms, tests = {}, {}, {}

v = schema("module.schema.json")
for p in files("data/modules/*.json"):
    m = load(p)
    check(v, p, m)
    if m.get("id") != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: id {m.get('id')!r} does not match file name")
    modules[m.get("id")] = m

# BiDi pairs: when both sides are held, they must mirror. A transcription slip in one
# wavelength is otherwise invisible — the module simply never links in the field.
for mid, m in modules.items():
    bd = m.get("bidi") or {}
    other = modules.get(bd.get("counterpart_part_number"))
    if not bd or other is None:
        continue
    obd = other.get("bidi") or {}
    if bd.get("tx_nm") != obd.get("rx_nm") or bd.get("rx_nm") != obd.get("tx_nm"):
        problems.append(f"module {mid}: BiDi wavelengths do not mirror {other.get('id')} "
                        f"({bd.get('tx_nm')}/{bd.get('rx_nm')} vs {obd.get('tx_nm')}/{obd.get('rx_nm')})")
    if bd.get("side") == obd.get("side"):
        problems.append(f"module {mid}: BiDi counterpart {other.get('id')} is the same side {bd.get('side')!r}")
    if obd.get("counterpart_part_number") != mid:
        problems.append(f"module {mid}: BiDi counterpart {other.get('id')} points back at "
                        f"{obd.get('counterpart_part_number')!r}")

v = schema("platform.schema.json")
for p in files("data/platforms/*.json"):
    h = load(p)
    check(v, p, h)
    if h.get("id") != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: id {h.get('id')!r} does not match file name")
    platforms[h.get("id")] = h

v = schema("test-record.schema.json")
for p in files("data/tests/**/*.json"):
    t = load(p)
    check(v, p, t)
    tid = t.get("id")
    if tid != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: id {tid!r} does not match file name")
    if tid in tests:
        problems.append(f"{rel(p)}: duplicate test id {tid}")
    tests[tid] = t
    if t.get("module") not in modules:
        problems.append(f"{rel(p)}: unknown module {t.get('module')!r}")
    if t.get("platform") not in platforms:
        problems.append(f"{rel(p)}: unknown platform {t.get('platform')!r}")
    cli = t.get("cli_output")
    if cli and not os.path.exists(os.path.join(ROOT, cli)):
        problems.append(f"{rel(p)}: cli_output file {cli!r} does not exist")
    # notes must explain anything that is not a clean pass
    if t.get("result") in ("partial", "fail") and not (t.get("notes") or "").strip():
        problems.append(f"{rel(p)}: result {t['result']} requires notes")

for tid, t in tests.items():
    s = t.get("superseded_by")
    if s and s not in tests:
        problems.append(f"test {tid}: superseded_by {s!r} does not exist")

v = schema("compatibility.schema.json")
for p in files("data/compatibility/*.json"):
    c = load(p)
    check(v, p, c)
    if c.get("module") != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: module {c.get('module')!r} does not match file name")
    if c.get("module") not in modules:
        problems.append(f"{rel(p)}: unknown module {c.get('module')!r}")
    seen = set()
    for i, r in enumerate(c.get("records", [])):
        key = (r.get("host_vendor"), r.get("oem_pn"))
        if key in seen:
            problems.append(f"{rel(p)}: records[{i}]: duplicate {key}")
        seen.add(key)
        if r.get("status") in ("conditional", "incompatible") and not (r.get("notes") or "").strip():
            problems.append(f"{rel(p)}: records[{i}]: status {r['status']} requires notes")
        # every test id mentioned in notes must exist
        for tok in (r.get("notes") or "").replace(",", " ").replace(".", " ").split():
            if tok.startswith("T-") and tok not in tests:
                problems.append(f"{rel(p)}: records[{i}]: notes reference unknown test {tok}")

for m in modules:
    if not os.path.exists(os.path.join(ROOT, "data", "compatibility", m + ".json")):
        problems.append(f"module {m}: no data/compatibility/{m}.json")

# register lookup: (module, host_vendor, oem_pn upper) -> status; and set of host vendors
reg_status, reg_vendors = {}, set()
for p in files("data/compatibility/*.json"):
    c = load(p)
    for r in c.get("records", []):
        reg_vendors.add(r.get("host_vendor"))
        if r.get("oem_pn"):
            key = r["oem_pn"].split(" (")[0].upper()
            reg_status[(c["module"], r["host_vendor"], key)] = r["status"]
            reg_status[(c["module"], r["host_vendor"], r["oem_pn"].upper())] = r["status"]

v = schema("hosts.schema.json")
for p in files("data/hosts/*.json"):
    h = load(p)
    check(v, p, h)
    if h.get("id") != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: id {h.get('id')!r} does not match file name")
    if h.get("register_host_vendor") not in reg_vendors:
        problems.append(f"{rel(p)}: register_host_vendor {h.get('register_host_vendor')!r} has no record in any coding register")
    slugs = [x.get("slug") for x in h.get("models", [])]
    if len(slugs) != len(set(slugs)):
        problems.append(f"{rel(p)}: duplicate model slugs")

v = schema("oem-modules.schema.json")
for p in files("data/oem-modules/*.json"):
    o = load(p)
    check(v, p, o)
    if o.get("id") != os.path.basename(p)[:-5]:
        problems.append(f"{rel(p)}: id {o.get('id')!r} does not match file name")
    for gm in o.get("gbc_modules", []):
        if gm not in modules:
            problems.append(f"{rel(p)}: unknown gbc module {gm!r}")
    seen = set()
    for i, r in enumerate(o.get("modules", [])):
        key = (r.get("vendor"), r.get("part_number"))
        if key in seen:
            problems.append(f"{rel(p)}: modules[{i}]: duplicate {key}")
        seen.add(key)
        # coding_status must agree with the register of every listed GBC module
        for gm in o.get("gbc_modules", []):
            st = reg_status.get((gm, r.get("vendor"), (r.get("part_number") or "").upper()))
            if st is not None and st != r.get("coding_status"):
                problems.append(f"{rel(p)}: modules[{i}]: coding_status {r.get('coding_status')!r} differs from register {st!r}")
            if st is None and r.get("coding_status") is not None:
                problems.append(f"{rel(p)}: modules[{i}]: coding_status set but {key} is not in the register of {gm}")

if problems:
    print("\n".join(problems), file=sys.stderr)
    print(f"\n{len(problems)} problem(s)", file=sys.stderr)
    sys.exit(1)

n_hosts = sum(len(load(p)["models"]) for p in files("data/hosts/*.json"))
n_oem = sum(len(load(p)["modules"]) for p in files("data/oem-modules/*.json"))
print(f"OK: {len(modules)} module(s), {len(platforms)} platform(s), {len(tests)} test record(s), "
      f"{len(files('data/hosts/*.json'))} host vendor file(s) / {n_hosts} models, {n_oem} OEM part number(s)")
