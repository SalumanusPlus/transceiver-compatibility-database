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
SICON = {"compatible": "✅", "conditional": "⚠️", "untested": "➖", "incompatible": "❌", None: "·"}
RANK = {"compatible": 3, "conditional": 2, "untested": 1, "incompatible": 0}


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


def link(text, url):
    return f"[{esc(text)}]({url})" if url else esc(text)


modules = {m["id"]: m for m in map(load, files("data/modules/*.json"))}
platforms = {p["id"]: p for p in map(load, files("data/platforms/*.json"))}
tests = {t["id"]: t for t in map(load, files("data/tests/**/*.json"))}
compat = {c["module"]: c for c in map(load, files("data/compatibility/*.json"))}
hosts = {h["id"]: h for h in map(load, files("data/hosts/*.json"))}
oem = {o["id"]: o for o in map(load, files("data/oem-modules/*.json"))}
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


def vendor_status(module_id, host_vendor):
    """Best register status of a host vendor for a module, or None."""
    best = None
    for r in compat.get(module_id, {}).get("records", []):
        if r["host_vendor"] == host_vendor and (best is None or RANK[r["status"]] > RANK[best]):
            best = r["status"]
    return best


def hosts_for_vendor(host_vendor, form_factor=None):
    return [h for h in hosts.values() if h["register_host_vendor"] == host_vendor and (form_factor is None or form_factor in h.get("form_factors", []))]


def tests_for_host(h):
    names = {n.lower() for n in h["source"].get("manufacturers", [])} | {h["vendor"].lower()}
    return [t for t in tests.values() if platforms[t["platform"]]["vendor"].lower() in names]


def test_path(t):
    for p in files("data/tests/**/*.json"):
        if os.path.basename(p)[:-5] == t["id"]:
            return rel(p)
    raise KeyError(t["id"])


def test_row(L, t, up, second="platform"):
    p = platforms[t["platform"]]
    pl = f"{p['vendor']} {p['model']}" if p["model"] != "not recorded" else f"{p['vendor']} (model not recorded)"
    col2 = esc(pl) if second == "platform" else t["module"]
    ddm = {True: "yes", False: "no", None: "n/r"}[t.get("ddm_readable")]
    res = L["result"].get(t["result"], t["result"])
    vb = " (reviewed)" if t.get("verified_by") else ""
    return f"| [{t['id']}]({up}/../{test_path(t)}) | {col2} | {esc(t.get('firmware') or 'n/r')} | {esc(t['coding'])} | {ICON[t['result']]} {res} | {ddm} | {t['date']} | {t['source']}{vb} |"


def clean(s):
    return "\n".join(s).replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")


def module_page(lang, L, m):
    lb = L["labels"]
    up = "../.." if lang else ".."
    s = [f"# {m['id']} - {m['vendor']} {m['form_factor']} {m['standard']}", "", banner(L).rstrip()]
    s += ["", f"{m.get('description', '')}", "",
          f"- {lb['source']}: [`data/modules/{m['id']}.json`]({up}/../data/modules/{m['id']}.json)",
          f"- {lb['datasheet']}: [{m['datasheet']['revision']}]({m['datasheet']['source']}) (retrieved {m['datasheet']['retrieved']})",
          (f"- {link(lb['product_page'] + ' · ' + m['vendor'], m['product_url'])}"
           if m.get("product_url") else "")]
    for rv in m.get("reviewed_by", []):
        s.append(f"- Reviewed by: {esc(rv.get('by'))} ({esc(rv.get('role'))}), {rv.get('date')}, scope: {esc(rv.get('scope'))}")
    s.append("")
    s += [f"## {lb['datasheet']}", "", "| Parameter | Value |", "|---|---|"]
    rows = [
        ("Form factor / MSA", f"{m['form_factor']} / {m.get('msa', '')}"),
        ("Standard", f"{m['standard']} ({m['ieee']})" if m.get("ieee") else m["standard"]),
        ("Lanes x rate",
         (f"{m['lanes']} x {m['lane_rate_gbps']} Gb/s" if m.get("lane_rate_gbps")
          else f"{m['lanes']} x {m['lane_baud_gbd']} GBd" if m.get("lane_baud_gbd")
          else f"{m['lanes']} x {m['aggregate_rate_gbps']} Gb/s" if m.get("aggregate_rate_gbps")
          else f"{m['lanes']} lane(s)") + f" ({m.get('modulation', '')})"),
        ("Transmitter / receiver",
         f"{m.get('transmitter') or 'not stated'} / {m.get('receiver') or 'not stated'}"),
    ]
    if m.get("optical_amplifier"):
        rows.append(("Optical amplifier", m["optical_amplifier"]))
    if m.get("wdm_channel"):
        wc = m["wdm_channel"]
        fam = (m.get("wdm_family") or {}).get("members") or []
        rows.append(("WDM channel", f"ch {wc.get('channel')} · {wc.get('wavelength_nm')} nm · fixed"
                                    + (f" · 1 of {len(fam)} in the family" if fam else "")))
    if m.get("frequency_thz"):
        fr = m["frequency_thz"]
        sp = m.get("channel_spacing_ghz") or []
        rows.append(("Tuning", f"{fr.get('min')}-{fr.get('max')} THz"
                               + (", " + " / ".join(f"{x} GHz" for x in sp) + " spacing" if sp else "")
                               + (" (ITU-T grid)" if m.get("wdm") == "DWDM" else "")))
    ppc = m.get("product_page_conflict")
    for c in (ppc if isinstance(ppc, list) else [ppc] if ppc else []):
        rows.append(("Product page conflict",
                     f"{c.get('field','?')} — page says {c.get('product_page_says','?')}, "
                     f"datasheet says {c.get('datasheet_says','?')}; "
                     f"the {c.get('resolution','datasheet')} is followed"))
    if m.get("bidi"):
        bd = m["bidi"]
        rows.append(("BiDi", f"side {bd.get('side','?')} · TX {bd.get('tx_nm','?')} nm · "
                             f"RX {bd.get('rx_nm','?')} nm · pairs with {bd.get('counterpart_part_number','?')}"))
    if m.get("rates"):
        rows.append(("Rates", " · ".join(
            f"{x['name']} {x.get('aggregate_gbps','')} Gb/s"
            + (" with FEC" if x.get("fec") else "") for x in m["rates"])))
    if m.get("breakout", {}).get("modes"):
        rows.append(("Operating modes", " or ".join(m["breakout"]["modes"])))
    rows += [
        ("Fiber / reach", f"{m.get('fiber', '')} / {', '.join(f'{k} {v} m' for k, v in m.get('reach_m', {}).items())}"),
        ("Connector", m["connector"]),
        ("DDM", "yes" if m["ddm"] else "no"),
        ("Case temperature", f"{m['temperature_c']['case_min']} to {m['temperature_c']['case_max']} °C"),
        ("Supply voltage", fmt_range(m["datasheet"].get("supply_voltage_v")) + " V"),
        ("Power draw max", f"{m['datasheet'].get('power_draw_w_max', '')} W"),
    ]
    for k, v in m.get("wavelengths_nm", {}).items():
        rows.append((f"Wavelength {k}", fmt_range(v) + " nm"))
    for k, v in m["datasheet"].get("tx", {}).items():
        rows.append((f"TX {k}", fmt_range(v)))
    for k, v in m["datasheet"].get("rx", {}).items():
        rows.append((f"RX {k}", fmt_range(v)))
    for mode, spec in (m["datasheet"].get("modes") or {}).items():
        for side in ("tx", "rx"):
            for k, v in (spec.get(side) or {}).items():
                rows.append((f"{mode} {side.upper()} {k}", fmt_range(v)))
    s += [f"| {esc(k)} | {esc(v)} |" for k, v in rows]
    if m.get("derived"):
        s += ["", f"## {lb['derived']}", "", "| Value | Result | Basis |", "|---|---|---|"]
        for k, v in m["derived"].items():
            if k == "note" or not isinstance(v, dict):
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
    # OEM part numbers of the same class
    for o in oem.values():
        if m["id"] not in o["gbc_modules"]:
            continue
        s += ["", f"## {lb['oem_modules']}: {o['standard']} {o['form_factor']}", "", esc(o["description"]), "",
              f"| {lb['host_vendor']} | {lb['oem_pn']} | {lb['relation']} | {lb['coding']} | {lb['datasheet']} | {lb['notes']} |", "|---|---|---|---|---|---|"]
        for r in o["modules"]:
            cs = L["status"].get(r["coding_status"], "-") if r["coding_status"] else lb["no_coding"]
            note = "; ".join(x for x in (r.get("relation_note"), r.get("coding_note")) if x)
            s.append(f"| {esc(r['vendor'])} | {esc(r['part_number'])} | {L['relation'][r['relation']]} | {SICON[r['coding_status']]} {cs} | {link(lb['datasheet'], r.get('datasheet_url')) if r.get('datasheet_url') else '-'} | {esc(note)} |")
    # host models per vendor
    if c and hosts:
        vendors = sorted({r["host_vendor"] for r in c["records"]})
        shown = [h for v in vendors for h in hosts_for_vendor(v, m["form_factor"])]
        ptypes = sorted({h.get("source", {}).get("port_type") for h in shown} - {None}) or [m["form_factor"]]
        s += ["", f"## {lb['host_models']}", "",
              lb["host_models_note"].format(ports=" / ".join(ptypes)), "",
              f"| {lb['host_vendor']} | {lb['coding']} | {lb['models']} | {lb['ports']} | {lb['tested']} |", "|---|---|---|---|---|"]
        for v in vendors:
            hs = hosts_for_vendor(v, m["form_factor"])
            if not hs:
                continue
            st = vendor_status(m["id"], v)
            for h in hs:
                n = len(h["models"]); ports = sum(x["port_count"] for x in h["models"])
                tested = [t for t in tests_for_host(h) if t["module"] == m["id"]]
                tl = ", ".join(f"[{t['id']}]({up}/../{test_path(t)})" for t in sorted(tested, key=lambda t: t["date"])) or "-"
                s.append(f"| [{esc(h['vendor'])}](../hosts/{h['id']}.md) | {SICON[st]} {L['status'].get(st, '-')} | {n} | {ports} | {tl} |")
    mt = [t for t in tests.values() if t["module"] == m["id"]]
    s += ["", f"## {lb['test_records']}", ""]
    if mt:
        s += [f"| {lb['test']} | {lb['platform']} | {lb['firmware']} | {lb['coding']} | {lb['result']} | {lb['ddm']} | {lb['date']} | {lb['source']} |", "|---|---|---|---|---|---|---|---|"]
        for t in sorted(mt, key=lambda t: t["date"]):
            s.append(test_row(L, t, up))
    else:
        s.append("-")
    return clean(s)


def hosts_page(lang, L, h):
    lb = L["labels"]
    up = "../.." if lang else ".."
    src = h["source"]
    s = [f"# {h['vendor']} - {lb['host_models']} ({', '.join(h.get('form_factors', []))})", "", banner(L).rstrip(), "",
         f"{lb['source']}: [{src['type']}]({src['repository']}), port type `{src['port_type']}`, imported {src['imported']}. {esc(src.get('note', ''))}", ""]
    # coding status per module
    s += [f"## {lb['coding']}", "", f"| {lb['module']} | {lb['status']} | {lb['oem_pn']} |", "|---|---|---|"]
    for mid, c in sorted(compat.items()):
        recs = [r for r in c["records"] if r["host_vendor"] == h["register_host_vendor"]]
        if recs:
            best = vendor_status(mid, h["register_host_vendor"])
            pns = ", ".join(esc(r["oem_pn"] or "-") + f" ({L['status'].get(r['status'], r['status'])})" for r in recs)
            s.append(f"| [{mid}](../modules/{mid}.md) | {SICON[best]} {L['status'].get(best, '-')} | {pns} |")
    th = tests_for_host(h)
    s += ["", f"## {lb['test_records']}", ""]
    if th:
        s += [f"| {lb['test']} | {lb['module']} | {lb['firmware']} | {lb['coding']} | {lb['result']} | {lb['ddm']} | {lb['date']} | {lb['source']} |", "|---|---|---|---|---|---|---|---|"]
        for t in sorted(th, key=lambda t: t["date"]):
            s.append(test_row(L, t, up, second="module"))
    else:
        s.append(lb["no_tests_vendor"])
    s += ["", f"## {lb['models']} ({len(h['models'])})", "",
          f"| {lb['model']} | {lb['part_number']} | {lb['ports']} | {lb['datasheet']} | {lb['source']} |", "|---|---|---|---|---|"]
    for x in h["models"]:
        ds = link(lb["datasheet"], x.get("datasheet_url")) if x.get("datasheet_url") else "-"
        origin = f"[{esc(x['source_path'])}]({src['repository']}/blob/master/{x['source_path']})" if x.get("source_path") else "manual entry (vendor datasheet)"
        s.append(f"| {esc(x['model'])} | {esc(x.get('part_number') or '-')} | {x['port_count']} | {ds} | {origin} |")
    return clean(s)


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
    if hosts:
        allp = sorted({h.get("source", {}).get("port_type") for h in hosts.values()} - {None})
        s += ["", f"## {lb['host_models']}", "",
              lb["host_models_note"].format(ports=" / ".join(allp)), "",
              f"| {lb['host_vendor']} | Form factor | {lb['models']} | {lb['ports']} | {lb['test_records']} |", "|---|---|---|---|---|"]
        for h in sorted(hosts.values(), key=lambda h: h["vendor"].lower()):
            ff = ", ".join(h.get("form_factors", [])) or "-"
            s.append(f"| [{esc(h['vendor'])}]({up}/hosts/{h['id']}.md) | {ff} | {len(h['models'])} | {sum(x['port_count'] for x in h['models'])} | {len(tests_for_host(h))} |")
    return clean(s)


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
    return clean(s)


for lang, L in langs.items():
    base = "" if L["canonical"] else lang
    for m in modules.values():
        emit(base, "modules", m["id"] + ".md", text=module_page(base, L, m))
    for p in platforms.values():
        emit(base, "platforms", p["id"] + ".md", text=platform_page(base, L, p))
    for h in hosts.values():
        emit(base, "hosts", h["id"] + ".md", text=hosts_page(base, L, h))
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
