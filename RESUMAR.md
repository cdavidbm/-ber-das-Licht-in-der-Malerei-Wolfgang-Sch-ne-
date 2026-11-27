# RESUMIR — Schöne «Über das Licht» (pausado 26-Nov-2026 noche)

Directorio: `/home/chris/forja-work/uber-das-licht` · Skill: `/forja` (flujo: convertir→notas→traducir→QA→PDF)

## Estado al pausar
- ✅ Re-OCR `deu` best 324 pp.: `ocr_deu.txt` + `ocr_deu.tsv` (no rehacer).
- ✅ Markdown por capítulo: `markdown/` (12 secciones, plan en `plan.json`, driver `sch_build.py`).
- ✅ Aparato reconstruido: **03 Einleitung (19/19) · 05 Kap.2 (62/62) · 07 Kap.4 (42/42) · 08 Anhang (67/67)** — ver informes en la sesión.
- 🔄 Agentes editores en vuelo al pausar (pueden haber terminado): 04 Kap.1, 06 Kap.3, 09–12 registros.
- ⏸️ Traducciones detenidas (cache en `_work/NN/_trozos/`, se reanuda re-lanzando): 03 (1/2+defs), 07 (1/7+defs). 05 y 08 sin empezar.
- ⏸️ Automación «Impulsar pipeline Schöne v2» PAUSADA (`aut_21adae774001bvPbZcPKShs8Sj`).

## Retomar (mañana)
1. Decir al agente «retoma el Schöne» (o reactivar la automación).
2. Comprobar informes de editores; relanzar traducciones pendientes:
```bash
cd /home/chris/forja-work/uber-das-licht
for N in 03 05 07 08; do  # y 04, 06, 09-12 según cierren editores
  [ -f markdown-es/${N}_*.md ] && continue
  setsid nohup python3 /mnt/c/ideas/_La_Forja/tools/agy_retranslate_chunks.py \
    markdown/${N}_*.md --out markdown-es/${N}_corto.md \
    --glosario glosario.md --prompt TRANSLATE_PROMPT.txt \
    --model "Gemini 4 Neon (High)" --workdir _work/$N --chunk-words 1800 \
    > _work/$N.log 2>&1 < /dev/null & disown
done
```
MÁX 2 CONCURRENTES. **SIEMPRE `--model "Gemini 4 Neon (High)"`** (el default viejo del script ya está parcheado en el repo, pero pasarlo explícito).
3. QA por archivo con `check_translation.py` (ratio 1,0–1,3, paridad [^N], encabezados, sin alemán residual en prosa — los títulos citados SÍ van en alemán).
4. Compilar: `python3 /mnt/c/ideas/_La_Forja/tools/md_to_pdf.py schoene_licht.pdf markdown-es/*.md --title "Sobre la luz en la pintura" --toc --footnotes chapter`.
5. Copiar `markdown/`, `markdown-es/` y el PDF a `/mnt/c/Users/chris/OneDrive/Documents/Libros/schoene_luz/`.

## Claves para el QA
- Notas: GLOBALES (1–456 + letras 16a/364a/367a/384a/397a/421a/433a/446a); no renumerar.
- El offset impreso↔PDF es +8 p. ej. p.19↔p.27 (no afecta al md).
- Ortografía de 1954 (daß, weiß): NO modernizar al revisar prosa.
- `glosario.md`: terminología Eigenlicht/Sendelicht… fijar al refrendar traducciones.
