#!/usr/bin/env python3
"""insert_figures.py — inserta las láminas y figuras (recortadas del escaneo)
en los markdown-es, junto a sus leyendas existentes (o anclas designadas)."""
import re, unicodedata
from pathlib import Path

MD = Path("markdown-es")

def slugnum(s):
    return s

# leyendas: «Abb. N.» o «Fig. N» / «Fig. x)»
CAP_ABB = re.compile(r"^Abb\.?\s*(\d{1,2})[.\s]")
CAP_FIG = re.compile(r"^Fig\.\s*([1-6a-g])[\).]?")
def img_for(ln):
    m = CAP_ABB.match(ln)
    if m: return f"abb{int(m.group(1)):02d}.png", "85%"
    m = CAP_FIG.match(ln)
    if m:
        f = m.group(1)
        return f"fig{f}.png", ("80%" if f.isdigit() else "70%")
    return None

for p in sorted(MD.glob("0*.md")):
    lines = p.read_text(encoding="utf-8").splitlines()
    out = []
    for ln in lines:
        r = img_for(ln)
        if r:
            img, w = r
            if (Path("figuras")/img).exists():
                out.append(f"![]({img}){{width={w}}}")
                out.append("")
        out.append(ln)
    p.write_text("\n".join(out), encoding="utf-8")

# (b) anclas especiales en la Einleitung y frontispicio en el Vorwort
pe = MD/"03_einleitung.md"; t = pe.read_text(encoding="utf-8")
t = t.replace("## II. Leccionario", "![](frontispicio.png){width=85%}\n\n*Frontispicio (lámina en color). La Ascensión de Cristo, miniatura del Leccionario de Enrique II (1007/1014), Múnich, Clm 4452.*\n\n## II. Leccionario", 1)
pe.write_text(t, encoding="utf-8")

pv = MD/"01_vorwort.md"; t = pv.read_text(encoding="utf-8")
t = t.replace("# Prólogo\n", "# Prólogo\n", 1)  # deja el frontispicio solo en la Einleitung
pv.write_text(t, encoding="utf-8")

# Abb. 1 (no quedó leyenda en ES): antes del primer párrafo del ## I.
t = pe.read_text(encoding="utf-8")
a1 = "«El gran Pan» de Signorelli (figura 1,"
t = t.replace(a1, "![](abb01.png){width=85%}\n\n*Abb. 1: Signorelli, «El gran Pan», hacia 1490; destruido en 1945.*\n\n"+a1, 1)
# Abb. 2: tras el párrafo del Leccionario (segunda mención de «resplandece como tal. De ello resultan de nuevo tres cosas:» + lista), colocarlo antes de ## III.
t = t.replace("## III.", "![](abb02.png){width=85%}\n\n*Abb. 2 (lámina en color): Cristo en la cruz, miniatura del Sacramentario de Enrique II (1002/1014), Múnich, Clm 4456.*\n\n## III.", 1)
pe.write_text(t, encoding="utf-8")
print("inserciones listas")
