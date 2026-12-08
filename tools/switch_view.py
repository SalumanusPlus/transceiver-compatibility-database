#!/usr/bin/env python3
"""Switch-centric view of the dataset: one host vendor (or one model) -> every
module that fits its form factor, the OEM part number the module is coded as,
the register status, and the test records behind it.

Read-only. Nothing here changes data; confirmations go into data/tests/ as a
test record whose `verified_by` names the person who checked it.

    python tools/switch_view.py --list                    # vendors and model counts
    python tools/switch_view.py cisco                     # whole vendor, all modules
    python tools/switch_view.py cisco --model "C9500"     # models matching text
    python tools/switch_view.py cisco --out worklist.md   # same, written to a file
    python tools/switch_view.py --pending                 # tests not yet verified
"""
import argparse
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def data(sub):
    return sorted(glob.glob(os.path.join(ROOT, "data", sub, "**", "*.json"), recursive=True))


def hosts():
    out = {}
    for f in data("hosts"):
        d = load(f)
        out[d["id"]] = d
    return out


def modules():
    return {load(f)["id"]: load(f) for f in data("modules")}


def compat():
    out = {}
    for f in data("compatibility"):
        d = load(f)
        out[d["module"]] = d["records"]
    return out


def tests():
    return [load(f) for f in data("tests")]


STATUS_ORDER = {"compatible": 0, "conditional": 1, "untested": 2, "incompatible": 3}


def vendor_view(host_file, model_filter, mods, comp, tst):
    vendor = host_file["register_host_vendor"]
    ffs = set(host_file.get("form_factors", []))
    models = host_file["models"]
    if model_filter:
        q = model_filter.lower()
        models = [m for m in models if q in m["model"].lower() or q in (m.get("part_number") or "").lower()]

    lines = [f"# {host_file['vendor']} ({', '.join(sorted(ffs))})", ""]
    lines.append(f"Register vendor: `{vendor}` · host models in scope: {len(models)}")
    if model_filter:
        lines.append("")
        lines.append("Models: " + ", ".join(m["model"] for m in models[:60]) + (" …" if len(models) > 60 else ""))
    lines += ["", "| Module | Form factor | Coded as (OEM PN) | Register status | Tests (result, model, verified_by) |",
              "|---|---|---|---|---|"]

    rows = []
    for mid, m in mods.items():
        if m.get("form_factor") not in ffs:
            continue
        for r in comp.get(mid, []):
            if r["host_vendor"] != vendor:
                continue
            ts = [t for t in tst if t["module"] == mid and (t.get("oem_pn") == r["oem_pn"] or t.get("oem_pn") is None)
                  and vendor.split()[0].lower() in (t.get("platform", "") + " " + (t.get("model") or "")).lower()]
            if model_filter:
                ts = [t for t in ts if model_filter.lower() in (t.get("model") or "").lower()] or ts
            tcell = "; ".join(f"{t['result']}, {t.get('model') or t['platform']}, {t.get('verified_by') or '—'}" for t in ts) or "none"
            rows.append((STATUS_ORDER.get(r["status"], 9), mid, m["form_factor"], r["oem_pn"] or "— (native)", r["status"], tcell))
    for _, mid, ff, pn, st, tc in sorted(rows):
        lines.append(f"| {mid} | {ff} | {pn} | {st} | {tc} |")
    if not rows:
        lines.append("| — | — | no coding for this vendor in the register | — | — |")
    lines += ["", "Register status is the vendor's coding register, not a test. Only rows in the Tests column "
              "are interoperability evidence; `verified_by` = — means nobody has confirmed that record yet."]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("vendor", nargs="?", help="host file id, e.g. cisco, juniper-qsfpdd")
    ap.add_argument("--model", help="substring of model or part number")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--pending", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    hs = hosts()
    if a.list:
        for hid, h in sorted(hs.items()):
            print(f"{hid:28} {h['vendor']:22} {len(h['models']):4} models  {','.join(h.get('form_factors', []))}")
        return
    tst = tests()
    if a.pending:
        for t in sorted(tst, key=lambda t: t["id"]):
            if not t.get("verified_by"):
                print(f"{t['id']:22} {t['module']:20} {t['result']:8} {t.get('model') or t['platform']}")
        return
    if not a.vendor or a.vendor not in hs:
        sys.exit("give a host file id (see --list)")
    text = vendor_view(hs[a.vendor], a.model, modules(), compat(), tst)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print(f"written {a.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main()
