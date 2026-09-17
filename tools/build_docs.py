#!/usr/bin/env python3
"""Generate docs/<lang>/ from data/ and i18n/<lang>.yml.

docs/ is generated output. Do not edit it by hand.
    python tools/build_docs.py          # write docs/
    python tools/build_docs.py --check  # exit 1 if docs/ is out of date
"""
import glob
import json
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
ICON = {"pass": "✅", "partial": "⚠️", "fail": "❌"}
SICON = {"compatible": "✅", "conditional": "⚠️", "untested": "➖", "incompatible": "❌"}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def files(pattern):
    return sorted(glob.glob(os.path.join(ROOT, pattern), recursive=True))


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def esc(s):
    return "" if s is None else str(s).replace("|", "\\|").replace("\n", " ")


def fmt_range(d):
    if not isinstance(d, dict):
        return esc(d)
    keys = [k for k in ("min", "typ", "max") if k in d] or list(d)
    return ", ".join(f"{k} {d[k]}" for k in keys)


modules = {m["id"]: m for m in map(load, files("data/modules/*.json"))}
platforms = {p["id"]: p for p in map(load, files("data/platforms/*.json"))}
tests = {t["id"]: t for t in map(load, files("data/tests/**/*.json"))}
compat = {c["module"]: c for c in map(load, files("data/compatibility/*.json"))}
langs = {}
for p in files("i18n/*.yml"):
    with open(p, encoding="utf-8") as f:
        langs[os.path.basename(p)[:-4]] = yaml.safe_load(f)

out = {}  # relative path -> content


def emit(*parts, text):
    out["/".join(p for p in parts if p)] = text.rstrip("\n") + "\n"


def banner(L):
    if L["canonical"]:
        return ""
    who = L.get("reviewed_by")
    if who:
        return f"> {L['labels']['original_notes']}. Reviewed: {who['by']}, {who['date']}.\n\n"
    return f"> {L['labels']['original_notes']}. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).\n\n"


def module_page(lang, L, m):
    lb = L["labels"]
    up = "../.." if lang else ".."
    s = [f"# {m['id']} - {m['vendor']} {m['form_factor']} {m['standard']}", "", banner(L).rstrip()]
    s += ["", f"{m.get('description', '')}", "",
          f"- {lb['source']}: [`data/modules/{m['id']}.json`]({up}/../data/modules/{m['id']}.json)",
          f"- {lb['datasheet']}: [{m['datasheet']['revision']}]({m['datasheet']['source']}) (retrieved {m['datasheet']['retrieved']})",
          f"- Product page: {m.get('product_url', '')}", ""]
    s += [f"## {lb['datasheet']}", "", "| Parameter | Value |", "|---|---|"]
    rows = [
        ("Form factor / MSA", f"{m['form_factor']} / {m.get('msa', '')}"),
        ("Standard", f"{m['standard']} ({m.get('ieee', '')})"),
        ("Lanes x rate", f"{m['lanes']} x {m.get('lane_rate_gbps', '')} Gb/s ({m.get('modulation', '')})"),
        ("Transmitter / receiver", f"{m.get('transmitter', '')} / {m.get('receiver', '')}"),
        ("Fiber / reach", f"{m.get('fiber', '')} / {', '.join(f'{k} {v} m' for k, v in m.get('reach_m', {}).items())}"),
        ("Connector", m["connector"]),
        ("DDM", "yes" if m["ddm"] else "no"),
        ("Case temperature", f"{m['temperature_c']['case_min']} to {m['temperature_c']['case_max']} °C"),
        ("Supply voltage", fmt_range(m["datasheet"].get("supply_voltage_v")) + " V"),
        ("Power draw max", f"{m['datasheet'].get('power_draw_w_max', '')} W"),
    ]
    for k, v in m.get("wavelengths_nm", {}).items():
        rows.append((f"Wavelength {k}", fmt_range(v) + " nm"))
    tx = m["datasheet"].get("tx", {})
    rx = m["datasheet"].get("rx", {})
    for k, v in tx.items():
        rows.append((f"TX {k}", fmt_range(v)))
    for k, v in rx.items():
        rows.append((f"RX {k}", fmt_range(v)))
    s += [f"| {esc(k)} | {esc(v)} |" for k, v in rows]
    if m.get("derived"):
        s += ["", f"## {lb['derived']}", "", "| Value | Result | Basis |", "|---|---|---|"]
        for k, v in m["derived"].items():
            if k == "note":
                continue
            s.append(f"| {esc(k)} | {esc(v.get('value'))} | {esc(v.get('formula') or v.get('source'))} |")
    s += ["", f"## {lb['measured_batches']}", ""]
    if not m.get("measured_batches"):
        s.append(lb["no_measurements"])
    else:
        s += ["| Batch | Date | n | Instrument | TX power dBm | Power W | Operator |", "|---|---|---|---|---|---|---|"]
        for b in m["measured_batches"]:
            s.append(f"| {b['batch']} | {b['date']} | {b['sample_size']} | {esc(b['instrument'])} | {fmt_range(b.get('tx_power_dbm'))} | {fmt_range(b.get('power_draw_w'))} | {esc(b['operator'])} |")
    c = compat.get(m["id"])
    if c:
        s += ["", f"## {lb['coding_register']}", "", f"{lb['source']}: {esc(c['source'].get('description'))} Snapshot {c['source']['snapshot_date']}.", "",
              f"| {lb['host_vendor']} | {lb['oem_pn']} | {lb['status']} | {lb['notes']} |", "|---|---|---|---|"]
        for r in c["records"]:
            st = L["status"].get(r["status"], r["status"])
            s.append(f"| {esc(r['host_vendor'])} | {esc(r['oem_pn'] or '-')} | {SICON[r['status']]} {st} | {esc(r.get('notes') or '')} |")
    mt = [t for t in tests.values() if t["module"] == m["id"]]
    s += ["", f"## {lb['test_records']}", ""]
    if mt:
        s += [f"| {lb['test']} | {lb['platform']} | {lb['firmware']} | {lb['coding']} | {lb['result']} | {lb['ddm']} | {lb['date']} | {lb['source']} |", "|---|---|---|---|---|---|---|---|"]
        for t in sorted(mt, key=lambda t: t["date"]):
            s.append(test_row(L, t, up))
    else:
        s.append("-")
    return "\n".join(s).replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")


def test_row(L, t, up, second="platform"):
    p = platforms[t["platform"]]
    pl = f"{p['vendor']} {p['model']}" if p["model"] != "not recorded" else f"{p['vendor']} (model not recorded)"
    col2 = esc(pl) if second == "platform" else t["module"]
    ddm = {True: "yes", False: "no", None: "n/r"}[t.get("ddm_readable")]
    res = L["result"].get(t["result"], t["result"])
    link = f"[{t['id']}]({up}/../{test_path(t)})"
    return f"| {link} | {col2} | {esc(t.get('firmware') or 'n/r')} | {esc(t['coding'])} | {ICON[t['result']]} {res} | {ddm} | {t['date']} | {t['source']} |"


def test_path(t):
    for p in files("data/tests/**/*.json"):
        if os.path.basename(p)[:-5] == t["id"]:
            return rel(p)
    raise KeyError(t["id"])


def matrix_page(lang, L):
    lb = L["labels"]
    up = ".." if lang else "."
    s = [f"# {lb['compatibility_matrix']}", "", banner(L).rstrip(), "",
         "Three result states: pass, partial (link works, something else does not, see notes), fail. No test = no row.", "",
         f"| {lb['module']} | {lb['platform']} | {lb['firmware']} | {lb['coding']} | {lb['result']} | {lb['ddm']} | {lb['test']} | {lb['date']} |", "|---|---|---|---|---|---|---|---|"]
    for t in sorted(tests.values(), key=lambda t: (t["module"], t["date"], t["id"])):
        if t.get("superseded_by"):
            continue
        p = platforms[t["platform"]]
        pl = f"{p['vendor']} {p['model']}" if p["model"] != "not recorded" else f"{p['vendor']} (model not recorded)"
        ddm = {True: "yes", False: "no", None: "n/r"}[t.get("ddm_readable")]
        res = L["result"].get(t["result"], t["result"])
        s.append(f"| [{t['module']}]({up}/modules/{t['module']}.md) | {esc(pl)} | {esc(t.get('firmware') or 'n/r')} | {esc(t['coding'])} | {ICON[t['result']]} {res} | {ddm} | [{t['id']}]({up}/../{test_path(t)}) | {t['date']} |")
    s += ["", f"## {lb['coding_register']}", "", "Vendor-declared coding status per module (not a test result). Details and notes on each module page.", "",
          f"| {lb['module']} | {lb['host_vendor']} | {lb['oem_pn']} | {lb['status']} |", "|---|---|---|---|"]
    for mid, c in sorted(compat.items()):
        for r in c["records"]:
            st = L["status"].get(r["status"], r["status"])
            s.append(f"| [{mid}]({up}/modules/{mid}.md) | {esc(r['host_vendor'])} | {esc(r['oem_pn'] or '-')} | {SICON[r['status']]} {st} |")
    return "\n".join(s).replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")


def platform_page(lang, L, p):
    lb = L["labels"]
    up = "../.." if lang else ".."
    s = [f"# {p['vendor']} {p['model']}", "", banner(L).rstrip(), "",
         f"- Family: {p.get('family', '')}", f"- Role: {p.get('role', '')}", f"- 100G ports: {p.get('ports_100g', '')}",
         f"- Firmware tested: {', '.join(p.get('firmware_tested', []))}", f"- {lb['notes']}: {p.get('notes', '')}", "",
         f"## {lb['test_records']}", "",
         f"| {lb['test']} | {lb['module']} | {lb['firmware']} | {lb['coding']} | {lb['result']} | {lb['ddm']} | {lb['date']} | {lb['source']} |", "|---|---|---|---|---|---|---|---|"]
    for t in sorted((t for t in tests.values() if t["platform"] == p["id"]), key=lambda t: t["date"]):
        s.append(test_row(L, t, up, second="module"))
    return "\n".join(s).replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")


for lang, L in langs.items():
    base = "" if L["canonical"] else lang
    for m in modules.values():
        emit(base, "modules", m["id"] + ".md", text=module_page(base, L, m))
    for p in platforms.values():
        emit(base, "platforms", p["id"] + ".md", text=platform_page(base, L, p))
    emit(base, "compatibility-matrix.md", text=matrix_page(base, L))

# index of languages
idx = ["# docs", "", "Generated from `data/` by `tools/build_docs.py`. Do not edit by hand.", "",
       "| Language | Canonical | Reviewed by | Matrix |", "|---|---|---|---|"]
for lang, L in sorted(langs.items(), key=lambda kv: (not kv[1]["canonical"], kv[0])):
    base = "" if L["canonical"] else lang + "/"
    r = L.get("reviewed_by")
    idx.append(f"| {L['name']} (`{lang}`) | {'yes' if L['canonical'] else 'no'} | {r['by'] + ', ' + r['date'] if r else 'not yet'} | [{base}compatibility-matrix.md]({base}compatibility-matrix.md) |")
emit("README.md", text="\n".join(idx))

check = "--check" in sys.argv
stale = []
for relp, text in out.items():
    path = os.path.join(DOCS, *relp.split("/"))
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if cur != text:
        stale.append(relp)
        if not check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
# orphaned generated files
for p in files("docs/**/*.md"):
    r = os.path.relpath(p, DOCS).replace(os.sep, "/")
    if r not in out:
        stale.append(r + " (orphan)")
        if not check:
            os.remove(p)

if check:
    if stale:
        print("docs/ out of date:\n  " + "\n  ".join(stale), file=sys.stderr)
        sys.exit(1)
    print("docs/ up to date")
else:
    print(f"wrote {len(out)} file(s), {len(stale)} changed")
