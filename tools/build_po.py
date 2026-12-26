#!/usr/bin/env python3
"""Tarjima JSON bo'laklaridan (translations/uz/*.json) 0 A.D. .po fayllarini yig'adi.

    python3 tools/build_po.py <pot papkasi> <json papkasi> <chiqish l10n papkasi>

Builds mods/uzbek/l10n/uz.<domain>.po from the game's .pot templates and the JSON translation chunks.
"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from po import parse, q

pot_dir, json_dir, out_dir = sys.argv[1:4]
os.makedirs(out_dir, exist_ok=True)
total = done = 0
for pot in sorted(glob.glob(os.path.join(pot_dir, "*.pot"))):
    dom = os.path.basename(pot)[:-4]
    ents = [e for e in parse(pot) if e["msgid"] != ""]
    tr = {}
    for f in sorted(glob.glob(os.path.join(json_dir, dom + ".*.json"))):
        for u in json.load(open(f, encoding="utf-8")):
            if isinstance(u.get("uz"), str) and u["uz"].strip():
                tr[u["i"]] = u["uz"]
    out = ['# 0 A.D. — o\'zbekcha tarjima (Uzbek translation). https://github.com/SWE-Software-Engineer/0ad-uz',
           'msgid ""', 'msgstr ""',
           '"Project-Id-Version: 0 A.D. 0.28.0\\n"', '"Language: uz\\n"', '"MIME-Version: 1.0\\n"',
           '"Content-Type: text/plain; charset=UTF-8\\n"', '"Content-Transfer-Encoding: 8bit\\n"',
           '"Plural-Forms: nplurals=1; plural=0;\\n"', '']
    for i, e in enumerate(ents):
        total += 1
        t = tr.get(i)
        if t is None:
            continue
        done += 1
        out += [c for c in e["comments"] if c.startswith("#:") or c.startswith("#,")]
        if e["msgctxt"] is not None: out.append("msgctxt " + q(e["msgctxt"]))
        out.append("msgid " + q(e["msgid"]))
        if e["msgid_plural"] is not None:
            out.append("msgid_plural " + q(e["msgid_plural"]))
            out.append("msgstr[0] " + q(t))
        else:
            out.append("msgstr " + q(t))
        out.append("")
    open(os.path.join(out_dir, f"uz.{dom}.po"), "w", encoding="utf-8").write("\n".join(out))
print(f"{done}/{total} qator tarjima qilingan")
