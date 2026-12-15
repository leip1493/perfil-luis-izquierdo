# Ejemplo replicable con otro tema

Ejercicio completo para mostrar cómo se aplica la skill a un tema distinto de DeepSeek: **«Git sin miedo: ramas, merge y rebase en simple»**. Sirve como plantilla mental: cambia el tema, los datos, el glosario y las recetas; conserva la arquitectura, el estilo verde grafito, el tono y el QA.

---

## 0. Metadatos de ejemplo (`slides.md`)

```yaml
---
title: "Git sin miedo: ramas, merge y rebase en simple"
series: "Fundamentos de ingeniería"
status: draft
format: "presentacion-interactiva-html + linkedin-carousel"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "deck-interactivo-16-9 / carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "2026-12-15"
updated_at: "2026-12-15"
assets: "assets/slides.html"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
tags: [Git, SoftwareEngineering, TDD, BuenasPracticas]
sources:
  - "https://git-scm.com/book/es/v2"
  - "https://git-scm.com/docs/git-rebase"
  - "https://git-scm.com/docs/git-merge"
---
```

Carpeta destino: `content/drafts/git-sin-miedo-merge-rebase/` (o `content/published/2026-12-...` cuando se publique).

---

## 1. Gancho y tono (ejemplo de copy)

**Portada (título):** «Mi primer `merge` fue un viernes a las 6 p. m. y sobreviví para contarlo»

**Bajada:**
> Yo también me quedé mirando la pantalla cuando Git me dijo «CONFLICT (content): Merge conflict in app.js». No pasó nada: solo hay que respirar, abrir el archivo y decidir qué línea se queda. Aquí va, en simple y sin humo: qué es una rama, cuándo usar `merge`, cuándo `rebase` y cuándo mejor no tocar nada.

**Cierre (CTA):**
> ¿Cuál fue tu primer conflicto de Git? ¿Lo resolviste a mano, con `git checkout --theirs` o cerrándolo todo y volviendo mañana? Te leo en comentarios.

Notas de tono: primera persona, tuteo, humor suave y real; sin "para niños"; nada de "Git es facilísimo" ni humo.

---

## 2. Presentación interactiva (13 diapositivas)

| # | Slide | Contenido / copy | Componente interactivo |
| --- | --- | --- | --- |
| 1 | **Portada** | Título + duelo visual `caos de ramas → historia clara`; 3 cifras: `1 rama = 1 línea de tiempo`, `0 miedo a experimentar`, `100 % reversible con reflog` | Contadores animados `data-count` |
| 2 | **En 30 segundos** | 4 piezas: **La foto** (commit), **La copia paralela** (rama), **El puente** (merge), **La base nueva** (rebase). Una frase por tarjeta + chips | Términos enlazados al glosario |
| 3 | **Chuleta ilustrada** | 6 tarjetas `.gloss-card`: rama 🪴, commit 📸, HEAD 👉, merge 🔀, rebase 🧱, conflicto ⚔️ | Tooltip hover/focus + clic a glosario |
| 4 | **¿Dónde lo uso?** | Tabs: **En mi día a día** (rama por feature, commits chicos, `git switch -c`), **En equipo** (PR, revisión, squash, protección de `main`), **Cuando algo sale mal** (`git status`, `git restore`, `git reflog`, `git rebase --abort`) | 3 pestañas × 4 tarjetas |
| 5 | **El boletín: merge vs rebase** | 5 criterios con "notas" comparadas y barras: historia limpia, seguridad en ramas compartidas, facilidad de resolver conflictos, trazabilidad del PR, riesgo de meter la pata. Con nota: "no hay ganador absoluto; depende del contexto" | Filas seleccionables + panel de detalle + toggle puntos / % |
| 6 | **El mecanismo: dos caminos** | Simulador de bloques: **merge** (`main` + rama → commit de unión) vs **rebase** (reaplica los commits de la rama sobre la punta de `main`). Resultado: mismo código, historia distinta | Simulador `.lane.old` / `.lane.new` con playhead y auto-run |
| 7 | **Resolver un conflicto sin drama** | Números: 0 pérdida si haces commit antes, 4 pasos (`git status` → abrir archivo → elegir → `git add` + `git rebase --continue`), aviso: "si te enredas, `git rebase --abort` te devuelve a donde estabas" | Pasos + chips de comandos |
| 8 | **La perilla: ¿cuánto reescribo?** | 4 niveles: **No tocar** (dejo merge commits), **Local** (`rebase` de mi rama sin push), **Ordenar** (`rebase -i` pick/reword/squash), **Cirugía** (split de commits, autosquash). Slider + barras ilustrativas de "historia limpia" vs "riesgo si ya hiciste push" | Dial + presets + tarjetas |
| 9 | **Recetas y cuándo NO usar rebase** | Tabs de receta: actualizar rama (`git rebase main`), ordenar commits (`git rebase -i HEAD~3`), abortar (`git rebase --abort`); lista "NO usar rebase en ramas compartidas / ya publicadas a main / si no tienes tiempo de resolver conflictos otra vez" | Tabs con código + tildes ✕ |
| 10 | **¿Renta o no?** | Semáforo: 🟢 Renta (rama local por feature, actualizar antes de PR, commits atómicos), 🟡 Depende (equipos con squash merge, ramas largas, muchos colaboradores), 🔴 Aquí no (rebasar `main` compartido, reescribir commits ya publicados, sin backup/reflog). Banner **Sweet spot**: rama propia + commits chicos + rebase local antes de abrir el PR | Chips de casos + panel de resultado semáforo |
| 11 | **Ficha y comandos de emergencia** | "Calculadora" de riesgo: eliges escenario (rama local / rama compartida / push forzado) y te dice si `merge` o `rebase` y el comando recomendado. Tabla de 6 comandos base (`status`, `switch -c`, `merge --no-ff`, `rebase -i`, `rebase --abort`, `reflog`) | Selector + "copiar comando" |
| 12 | **Versus otros flujos** | Ranking de 5 estrategias: merge commit, squash merge, rebase + merge, fast-forward, rebase interactivo. Chips por criterio: historia, trazabilidad, riesgo, facilidad en PR | Chips + barras ordenadas + insight |
| 13 | **Veredicto y fuentes** | Úsalo ya / mídelo / no lo fuerces + CTA + fuentes (libro Pro Git en español, docs oficiales) | Botones glosario / reiniciar / índice |

### Glosario mínimo (20 términos)
`rama`, `main`, `commit`, `HEAD`, `merge`, `merge commit`, `fast-forward`, `rebase`, `rebase interactivo`, `squash`, `conflicto`, `remoto (origin)`, `fetch / pull / push`, `reflog`, `stash`, `cherry-pick`, `tags`, `PR / pull request`, `working tree`, `upstream`. Cada uno con definición simple y, si aplica, `slide: "sN"`.

### Datos y matices para este tema
- No hay benchmarks que citar: las "notas" del slide 5 son criterios cualitativos; rotúlalos como "comparación práctica, no existe un ganador universal".
- El simulador de merge/rebase es ilustrativo: no promete que "rebase siempre sea mejor"; dibuja la diferencia de historia.
- En el slide 10, "Aquí no" se refiere a reescribir historia compartida; deja claro que con `git revert` se deshace sin reescribir.

---

## 3. Carrusel LinkedIn 4:5 (9 slides, 1080×1350)

| Slide | Título | Visual |
| --- | --- | --- |
| 01 | «Mi primer merge fue un viernes a las 6 p. m.» + `caos → claridad` + 3 cifras | Tarjetas de antes/después + chips |
| 02 | «Git en 4 piezas: foto, rama, puente y base» | 4 tarjetas con icono + mini diagrama |
| 03 | «Merge vs rebase: dos caminos, mismo código» | Dos diagramas de carriles con commits (`●─●─●`) antes/después |
| 04 | «Resolver un conflicto en 4 pasos» | 4 bloques numerados + bloque de comando mono |
| 05 | «La perilla: ¿cuánto reescribo?» | Perilla 0–100 con 4 niveles + tarjetas de una línea |
| 06 | «¿Dónde renta y dónde no?» | Semáforo en 3 bandas + banner sweet spot |
| 07 | «Comandos que salvan el día» | 3 tarjetas de comando mono: `status`, `rebase --abort`, `reflog` |
| 08 | «Versus otros flujos» | Barras horizontales / tabla visual de 4 estrategias |
| 09 | «Git sin miedo: en una servilleta» | 3 veredictos ✓/≈/! + CTA de comentarios + fuentes |

Mismo pie `Luis Izquierdo · Senior Software Engineer` + `01/09`; cuerpo 24–32px; etiquetas 18–22px; dejar 45–140px libres antes del pie; exportar `carrusel.pdf` y revisar capturas.

---

## 4. Cómo reutilizar la implementación de referencia

1. Copia `content/drafts/deepseek-flash-1214-vs-1017/assets/slides.html` y `carrusel.html` como base (la implementación validada usa **10 slides**, **130 % de texto por defecto** con `tsIdx = 3` / `rem` + `vw * var(--fs)`, barras permanentes `.kbd-bar` en escritorio, acordeón móvil en `#s2` y `#termTip` táctil). Si tu tema pide más detalle, puedes extenderla a 12–13 slides.
2. Reemplaza los arrays de datos:
   - `GLOSSARY` → tus 20–30 términos.
   - `USES` → tus 3 categorías × 4 ejemplos.
   - `BENCH` → tu comparativa (`merge` vs `rebase`, o `criterios` A/B).
   - `RECIPES` → tus recetas de comandos/código (con ejemplo + por qué).
   - `CASES` → tus casos de "¿Renta o no?" con `verdict` green/yellow/red.
   - `THINK`/perilla → renómbrala conceptualmente (`cuánto reescribo`) manteniendo 4 presets y 3 barras ilustrativas.
3. Mantén los IDs/clases que usa el JS (`#tsUp`, `#tsDown`, `#tsVal`, `#dots`, `#counter`, `#progressBar`, `#flowSteps`, `#flowDetail`, `#duelChart`, `#duelDetail`, `#sim`, `#thinkRange`, `#dialNum`, `#dialName`, `#dialTip`, `#recipeTabs`, `#recipeCode`, `#recipeTask`, `#recipeWhy`, `#caseChips`, `#rentResult`, `#checkList`, `#compChips`, `#compChart`, `#compInsight`, `#glossary*`, `#termTip`, `#termTipGo`, `#termTipClose`, `#overview*`) o actualiza el JS a la par. Cuando el tema no sea de precios/costes, reemplaza calculadoras comerciales por `#checkList` (checklist práctico) + enlaces externos oficiales en `.ref-row`.
4. Ajusta el copy de `slides.md`, `content/IDEAS.md` y (si aplica) `content/styles/README.md`.
5. Ejecuta el QA de `references/qa-playbook.md` y corrige hasta que todo pase.
