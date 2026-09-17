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

if problems:
    print("\n".join(problems), file=sys.stderr)
    print(f"\n{len(problems)} problem(s)", file=sys.stderr)
    sys.exit(1)

print(f"OK: {len(modules)} module(s), {len(platforms)} platform(s), {len(tests)} test record(s)")
