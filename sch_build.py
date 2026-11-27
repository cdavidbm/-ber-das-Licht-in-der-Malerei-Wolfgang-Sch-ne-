#!/usr/bin/env python3
"""sch_build.py — convierte el TSV del Schöne a markdown por capítulo.

Usa ocr_geometry.split_page (cuerpo/notas por geometría) por página y:
  · párrafos reflotados y desguionizados (reflow del propio módulo),
  · cabezales de sección «IX.» + título => ## IX. Título,
  · aparato al final bajo ## Notas con CLAVES GLOBALES del libro: [^263]: …
    (agrupa: línea que empieza «NN)» abre nota nueva; lo demás es continuación),
  · running-heads y folios ya los quita split_page.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, "/mnt/c/ideas/_La_Forja/tools")
from ocr_geometry import split_page, reflow, load_dict, RH_TOP

TSV = Path("ocr_deu.tsv").read_text(encoding="utf-8").split("\f")
PLAN = json.loads(Path("plan.json").read_text())
OUT = Path("markdown"); OUT.mkdir(exist_ok=True)
D = load_dict()
ROMAN = re.compile(r"^[IVXL]+\.$")
SEC = re.compile(r"^§\s*\d+\.$")
NUM = re.compile(r"^\s*(\d{1,3})\s*[).\]”]\s*(.*)$", re.S)

def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:48]

for idx, sec in enumerate(PLAN["sections"], 1):
    lo, hi = sec["start"], sec["end"]
    body, notes, cur = [], [], None
    cont_lines = []
    for p in range(lo, min(hi, len(TSV)) + 1):
        _, b, n = split_page(TSV[p - 1])
        body += b
        for note in n:
            note = note.strip()
            m = NUM.match(note)
            if m and m.group(2):
                cur = (int(m.group(1)), m.group(2))
                notes.append(cur)
            elif re.match(r"^\s*(\d{1,3})\s*$", note):
                continue  # folio u huérfano
            elif cur:
                cur = (cur[0], cur[1] + " " + note); notes[-1] = cur
            else:
                cont_lines.append(note)
    paras = reflow(body, D)
    md = [f"# {sec['title']}", ""]
    i = 0
    while i < len(paras):
        p = paras[i].strip()
        if (ROMAN.match(p) or SEC.match(p)) and i + 1 < len(paras):
            t = paras[i + 1].strip()
            if len(t) < 120:
                md.append(f"## {p[:-1]}. {t}"); i += 2; continue
        if len(md) == 2 and len(p) < 60 and ":" in p:
            md.append(f"## {p}"); i += 1; continue
        md.append(p); md.append(""); i += 1
    # aparato
    if notes or cont_lines:
        md.append("## Notas"); md.append("")
        for num, txt in notes:
            txt = re.sub(r"\s+", " ", txt).strip()
            md.append(f"[^{num}]: {txt}"); md.append("")
        for c in cont_lines:
            md.append(f"[^?]: {re.sub(chr(92)+'s+',' ',c).strip()}"); md.append("")
    fn = OUT / f"{idx:02d}_{slug(sec['title'])}.md"
    fn.write_text("\n".join(md), encoding="utf-8")
    print(f"{fn.name}: {len(paras)} párrafos, {len(notes)} notas")
