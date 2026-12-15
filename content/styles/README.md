# Registro de estilos de contenido

Este directorio lleva el control de los estilos visuales usados en las piezas de `content/` (carruseles, videos, posts visuales y presentaciones HTML). La idea es que cualquier pieza declare qué estilo usa y que los tokens vivan en un solo lugar.

## Estilos registrados

| Estilo | Archivo base | Variantes | Piezas que lo usan |
| --- | --- | --- | --- |
| **Verde grafito** | `content/styles/verde-grafito.css` (espejo de `assets/panel.css` y `assets/styles.css`) | `carrusel-4-5` (LinkedIn, 1080×1350, exportable a PDF), `deck-interactivo-16-9` (presentación HTML autocontenida, mobile-first) | `content/published/2026-11-app-super-sheets-parte-2/assets/slides.html`, `content/drafts/deepseek-flash-1214-vs-1017/assets/slides.html`, `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.html` (+ `carrusel.pdf`) |

## Tokens canónicos (verde grafito)

- **Superficies:** `--bg #0f1211`, `--bg-deep #080a09`, `--surface #151918`, `--card #191e1c`, `--card-hover #1f2623`.
- **Texto:** `--ink #edf1ee`, `--ink-soft #c5cec8`, `--muted #8a958e`, `--muted-dim #626d67`.
- **Acento principal:** `--forest #214a36`, `--forest-border #386e54`, `--moss #6d987b`, `--lichen #8db89a`, `--moss-soft`.
- **Acento cálido / comparativo:** `--amber #d8b374`, `--amber-soft`, `--amber-border`. Se usa para la versión anterior o advertencias.
- **Líneas:** `--line rgba(237,241,238,.09)`, `--line-strong rgba(237,241,238,.18)`.
- **Tipografía:** títulos en `--font-serif` (Iowan Old Style / Palatino / Georgia), peso 400, con énfasis en *itálica* `--lichen`; cuerpo en `--font-sans`; etiquetas, cifras pequeñas y kickers en `--font-mono`.
- **Fondo:** `#0f1211` con halos radiales verdes (`rgba(56,110,84,.22)` arriba a la derecha) y textura de líneas verticales cada 96 px (`rgba(237,241,238,.028)`).

## Reglas de uso

1. Toda pieza dentro de `content/` declara en el frontmatter de su `.md`:
   - `style: "verde-grafito"`
   - `style_tokens: "content/styles/verde-grafito.css"`
   - `style_variant: "carrusel-4-5"` o `"deck-interactivo-16-9"`, según corresponda.
2. Las piezas HTML autocontenidas (un solo archivo, sin servidor) copian los tokens dentro de su `<style>` para poder abrirse con doble clic; si cambia un token canónico, se actualiza `verde-grafito.css`, la pieza afectada y la tabla de arriba.
3. Si una pieza estrena variante o familia visual nueva, se agrega una fila a la tabla y se documentan sus reglas antes de publicarla.
4. Los estilos de slides 4:5 tienen su propia guía en `AGENTS.md` (sección «Estilo de presentaciones y carruseles»): legibilidad móvil primero, mínimo 24–28 px en cuerpo sobre lienzo de 1080×1350.
5. La variante `deck-interactivo-16-9` es **mobile-first** (base de una columna con acordeón en maestro-detalle y scroll vertical natural; mejoras progresivas desde 700 px y 1024 px) y añade controles propios: tamaño de texto ajustable (100–130 % con **130 % por defecto** en `rem` y `vw * var(--fs)`; en escritorio las diapositivas caben sin scroll interno y sin encoger el contenedor en 1366×768, 1440×900 y 1920×1080), barras de atajos permanentes `.kbd-bar` en escritorio, glosario de términos con tooltip al **hover/focus y 1er tap táctil** (con acceso directo al glosario y enlaces oficiales de herramientas), índice de diapositivas y respeto a `prefers-reduced-motion`. El guion y los matices de cada pieza viven en su `slides.md`.
