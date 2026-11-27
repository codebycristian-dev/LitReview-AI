# Flujo de trabajo de revisión bibliográfica protocolizada

Derivación en español de la especificación `literature-review-engine` v1.12.22
(`LitReviewE_v1.12.22.md`, 478 líneas), con figuras TikZ y trazabilidad por secciones y líneas.

## Qué es y qué no es

- **Es** un documento explicativo del flujo que la especificación define: fases 0–3, compuertas
  G0–G5, estados de completitud, obligaciones e ítems acotados, salida única
  `InputGatedEvidence.md` y su contabilidad.
- **No es** una ejecución del flujo. No contiene un protocolo aprobado, ni consultas ejecutadas,
  ni estudios cribados, ni verificación científica. Los archivos `.tex` y `.pdf` son material
  explicativo y distintos del único entregable que produce el flujo cuando se ejecuta realmente.

## Archivos

| Ruta | Contenido |
|---|---|
| `litreviewe-workflow.tex` | Documento principal: preámbulo, portada, índice e inclusión de secciones |
| `secciones/01…11-*.tex` | Capítulos en español, cada uno con su tabla de trazabilidad |
| `secciones/A-checklist.tex` | Las 28 verificaciones finales de la fuente (26 `[V]` y 2 `[C]`), en su orden original |
| `secciones/B-matriz.tex` | Matriz sección de la fuente → líneas → capítulo de este documento → figura |
| `secciones/C-glosario.tex` | Glosario de identificadores, estados y marcadores literales |
| `secciones/D-limites.tex` | Límites de fidelidad, tensiones ya resueltas por la fuente y detalles no especificados |
| `figures/fig01…fig08-*.tex` | Ocho figuras TikZ, cada una con su ancla declarada en el pie |
| `litreviewe-workflow.pdf` | PDF entregable (copia de `build/litreviewe-workflow.pdf`) |
| `build/` | Directorio de compilación: auxiliares, PDF y renders de inspección (no forma parte del paquete) |

## Compilación reproducible

Desde este directorio (`docs/litreviewe-workflow`), con TeX Live y `pdflatex`:

```bash
mkdir -p build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build litreviewe-workflow.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build litreviewe-workflow.tex
cp build/litreviewe-workflow.pdf litreviewe-workflow.pdf
```

La segunda pasada es necesaria para resolver índice, referencias y numeración de figuras. Una
tercera pasada solo hace falta si se agrega contenido que desplace esas referencias.

No se requiere `latexmk`, `biber` ni paquetes fuera de TeX Live estándar (`babel` con
`spanish,es-noshorthands`, `tikz`, `fancyvrb`, `fvextra`, `pmboxdraw`, `booktabs`, `longtable`,
`tabularx`, `ragged2e`, `hyperref`).

### Nota de compilación

Compilación observada en este entorno (TeX Live 2025): dos pasadas con `pdflatex`, código de salida
0 en ambas; 11 avisos del tipo `ignored error: Infinite glue shrinkage found in box being split`
emitidos por `longtable` al partir tablas entre páginas; 0 cajas `Overfull`; 0 referencias sin
resolver; 0 errores `!`. Se inspeccionaron visualmente en el PDF final las páginas 8, 13, 14, 16, 20, 25 y 34; la figura 6 se
revisó en su render previo a un reflujo de páginas posterior, sin cambios de contenido. No se investigó la causa de los avisos ni se aplicó ningún cambio de diseño para
silenciarlos; los avisos son de composición tipográfica y no constituyen verificación de contenido.

## Límite de fidelidad

La fuente normativa es el snapshot con **SHA-256
`c12b023142e4c6b2bf5975e2afb7e62ff78e0f50a820bf1d839a0875056093b3`** y **478 líneas**. Este
documento no la modifica ni la sustituye.

- Las anclas `§n` y `L###` remiten a ese snapshot. Si el archivo cambia, las anclas dejan de ser
  válidas.
- Los identificadores, estados, etiquetas y marcadores se conservan en su forma original
  (`PROTOCOL_MET`, `per_query_stop`, `— no included evidence (bounded search)`, etc.). Las dos
  líneas de alcance (`machine` y `manual`) se reproducen literalmente en inglés, como exige la
  fuente, aunque el resto del texto esté en español.
- Cuando la fuente no fija un detalle operativo, el documento lo declara como no especificado
  (Apéndice D) en lugar de inventar una regla.

## Verificación rápida

```bash
sha256sum ../../LitReviewE_v1.12.22.md          # debe coincidir con el SHA-256 anterior
grep -c '^- `\[V\]`' ../../LitReviewE_v1.12.22.md   # 26 verificaciones
grep -c '^- `\[C\]`' ../../LitReviewE_v1.12.22.md   # 2 verificaciones de completitud
awk '/^## 2\. Inputs/,/^## 3\. Phase 0/' ../../LitReviewE_v1.12.22.md | grep -c '^| `'  # 18 parámetros
pdfinfo litreviewe-workflow.pdf                 # número de páginas
pdftotext litreviewe-workflow.pdf - | grep -F -c '\_'   # 0 coincidencias; grep sale con código 1, es lo esperado
```

Los comandos verifican hash, 26 `[V]`, 2 `[C]` y 18 parámetros; los invariantes, las compuertas y las
ecuaciones se verifican por lectura del `§1`, del `§3.1` y del `§7` de la fuente (no hay un comando de
una línea para contarlos).
