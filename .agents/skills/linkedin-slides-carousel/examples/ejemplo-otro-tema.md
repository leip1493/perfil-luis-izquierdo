# Ejemplo completo con otro tema — Modo A (tutorial con capturas)

Tema: **«Tu primer CI en 10 minutos (sin romper `main` un viernes)»** — GitHub Actions para un proyecto Node.
Sirve como plantilla para cualquier tutorial paso a paso. Para un ejemplo de Modo B (editorial con gráficos CSS), usa como referencia `content/drafts/deepseek-flash-1214-vs-1017/assets/carrusel.html`.

---

## 0. Metadatos de ejemplo (`slides.md`)

```yaml
---
title: "Tu primer CI en 10 minutos (sin romper main un viernes)"
series: "Automatización sin drama"
part: 1
status: draft
format: "linkedin-carousel"
style: "verde-grafito"
style_tokens: "content/styles/verde-grafito.css"
style_variant: "carrusel-4-5"
author: "Luis Izquierdo"
role: "Senior Software Engineer"
created_at: "2026-12-15"
updated_at: "2026-12-15"
carousel_html: "assets/carrusel.html"
carousel_pdf: "assets/carrusel.pdf"
tags: [GitHubActions, CI, DevOps, SoftwareEngineering, TDD]
sources:
  - "https://docs.github.com/actions"
---
```

Carpeta: `content/drafts/github-actions-primer-ci/`.

---

## 1. Guion slide a slide (8 slides)

> Formato heredado de `content/drafts/app-super-sheets-parte-3/slides.md`: Badge / Titular / Texto / Visual / Dato clave / Pie.

### Slide 1 — Portada
- **Badge:** `TUTORIAL · PARTE 1` · **Kicker:** `Automatización sin drama`
- **Titular:** Tu primer **CI en 10 minutos** (sin romper `main` un viernes)
- **Subtítulo:** Tests automáticos en cada push con GitHub Actions. Sin servidores, sin magia y sin desplegar a producción a las 6 p. m. del viernes.
- **Visual:** diagrama de flujo simple `git push → tests → ✅ / ❌` dentro de una tarjeta, o captura real del check verde en el PR.
- **Chips:** `GitHub Actions` · `Node` · `0 servidores`

### Slide 2 — El problema
- **Kicker:** `01 · El punto de partida` · **Badge:** `¿En mi máquina sí funciona?`
- **Titular:** «En mi máquina funciona» **no es un plan**
- **Texto:** Sin CI, cada merge es una apuesta: alguien rompe los tests, nadie se entera hasta el deploy y toca arreglar con prisa.
- **Visual:** dos tarjetas de contraste: **Sin CI** (merge a ciegas, error llega a producción) vs **Con CI** (cada push corre tests y avisa antes del merge).
- **Dato clave:** El CI no evita bugs: evita que los bugs lleguen a `main` sin que nadie los vea.

### Slide 3 — El archivo mágico
- **Kicker:** `02 · Paso 1 de 5` · **Badge:** `1 archivo`
- **Titular:** Todo empieza en **`.github/workflows/ci.yml`**
- **Texto:** Un YAML en la raíz del repo le dice a GitHub Actions cuándo correr y qué pasos ejecutar. Nada de servidores propios.
- **Visual:** tarjeta de archivo/código con la estructura mínima (`name`, `on`, `jobs`, `steps`) o captura del árbol de carpetas con el archivo resaltado.
- **Dato clave:** Sin YAML no hay magia: empieza por un archivo pequeño y vuelve a correrlo cada vez.

### Slide 4 — El disparador y el job
- **Kicker:** `03 · Paso 2 de 5` · **Badge:** `push + pull_request`
- **Titular:** Que corra **cuando importa**
- **Texto:** Configura `on: [push, pull_request]`, un `runs-on: ubuntu-latest` y los pasos de checkout, Node y `npm test`.
- **Visual:** bloque de código YAML oscuro con el esqueleto del workflow (mono 24–28px), resaltando `on`, `jobs`, `steps`.
- **Dato clave:** Si los tests tardan 30 segundos, el CI se vuelve parte del flujo y no una molestia.

### Slide 5 — Caché y matriz
- **Kicker:** `04 · Paso 3 de 5` · **Badge:** `rápido y en paralelo`
- **Titular:** Que no tarde **más de lo que tarda tu café**
- **Texto:** Activa la caché de npm y, si tienes varias versiones, usa una matriz para correr los tests en paralelo. Mismo tiempo, más cobertura.
- **Visual:** diagrama de dos carriles (sin caché: 2:40 · con caché: 0:52) o mockup de la UI de Actions con dos jobs en verde; si usas números, que sean de tu propia corrida y dilo.
- **Dato clave:** Primero hazlo verde, después hazlo rápido.

### Slide 6 — Proteger `main`
- **Kicker:** `05 · Paso 4 de 5` · **Badge:** `merge a ciegas: nunca más`
- **Titular:** El check verde como **portero de `main`**
- **Texto:** Activa la protección de rama y exige que el check del CI pase antes de hacer merge. Ahora el error se queda en el PR, no en producción.
- **Visual:** captura de la configuración de *Branch protection rule* con "Require status checks to pass before merging" resaltado (recorte/zoom a la zona).
- **Dato clave:** Un CI que nadie mira no sirve: conviértelo en requisito para mergear.

### Slide 7 — Cuando falla (y va a fallar)
- **Kicker:** `06 · Paso 5 de 5` · **Badge:** `rojo → verde`
- **Titular:** Un check rojo es **un favor, no un castigo**
- **Texto:** Entra al log, mira el primer error real, repítelo en tu máquina, arregla y vuelve a hacer push. El CI te está avisando antes que un usuario.
- **Visual:** tarjeta con 3 pasos numerados (`Abrir log → reproducir local → push de arreglo`) + mini bloque de log con la línea del error resaltada.
- **Dato clave:** Nunca arregles el CI desactivando el test. Arregla el test o el código.

### Slide 8 — Cierre + CTA
- **Kicker:** `07 · Para cerrar` · **Badge:** `Tutorial completo`
- **Titular:** Tu primer CI en una **servilleta**
- **Texto:** Recap de 3 puntos: un YAML, tests en cada push, check obligatorio antes de mergear. Puente: «En la Parte 2: deploy automático sin sustos».
- **CTA:** ¿Qué fue lo primero que automatizaste en tu primer CI? ¿Y qué te gustaría automatizar después? Te leo en comentarios.
- **Pie:** `Luis Izquierdo · Senior Software Engineer · 08/08`

---

## 2. Copy real para dos slides (tono de Luis)

**Slide 1 (portada):**
> **Kicker:** Automatización sin drama · **Badge:** Tutorial · Parte 1
> **Titular:** Tu primer **CI en 10 minutos** (sin romper `main` un viernes)
> **Subtítulo:** En mi máquina funcionaba… hasta que lo subí. Si quieres que los tests corran solos en cada push y dejen de ser una promesa, este es tu punto de partida. Sin servidores, sin humo y sin tocar producción un viernes a las 6.

**Slide 7 (cuando falla):**
> **Titular:** Un check rojo es **un favor, no un castigo**
> **Lead:** A todos nos ha pasado: subes un cambio, el CI se pone rojo y el corazón se acelera. Respira: el CI está haciendo su trabajo antes que un usuario.
> **Pasos:** 01 Abre el log y busca el primer error real → 02 Repítelo en tu máquina → 03 Arregla, push y espera el verde.
> **Dato clave:** El check verde no es burocracia: es tu red de seguridad barata.

---

## 3. Mapa visual por slide (resumen)

| # | Tipo de slide | Patrón CSS/HTML | Recurso visual |
| --- | --- | --- | --- |
| 1 | Portada | `.cover-title` + `.lead` + `.chips` + 2 tarjetas o `.cover-stage` | Diagrama `push → tests → ✅` o captura del check verde |
| 2 | Contraste | Dos tarjetas `.card` lado a lado con rol ámbar vs liquen | Sin CI vs Con CI |
| 3 | Concepto + archivo | Título + lead + tarjeta de código/archivo + takeaway | Mockup de árbol de archivos o bloque YAML |
| 4 | Paso con código | Título + lead + `.code-block` + takeaway | YAML con pasos resaltados |
| 5 | Paso con dato | Título + lead + diagrama de carriles/tarjetas de tiempos + takeaway | Carriles sin caché vs con caché |
| 6 | Paso con captura | Título + lead + `.shot` con zoom + takeaway | Captura de branch protection |
| 7 | Paso + lista | Título + lead + 3 `.step` numerados + takeaway | Log con error resaltado |
| 8 | Cierre | Título + recap en 3 pasos + `.cta` + fuentes/nota + pie | Sin visual extra; manda la pregunta |

Reglas de aire: cada slide deja 45–140 px entre el último bloque y el pie; cuerpo 24–32 px; etiquetas 18–22 px; capturas legibles al 38 % del tamaño.

---

## 4. Variante editorial del mismo tema (si quisieras Modo B)

Si en vez de tutorial quisieras una pieza de análisis «¿Vale la pena GitHub Actions para un proyecto chiquito?», el mapa de 9 slides sería:
1. Portada gancho + duelo `sin CI → con CI` + 3 cifras (tiempo, errores, café).
2. Qué es en 30 s: 4 piezas (evento, runner, job, check).
3. Tabla comparativa: Actions vs pegar y rezar vs otros CI (criterios, con caveats).
4. Diagrama de bloques: `push → runner → steps → check`.
5. Capacidad: minutos gratuitos / matriz / caché con números verificados.
6. Perilla: nivel de CI (solo lint → tests → build → deploy) con 4 tarjetas.
7. ¿Renta o no?: semáforo (proyecto chico, equipo, monorepo, legacy sin tests) + sweet spot.
8. Ficha: coste/limites/cuándo duele + trucos.
9. Cierre en una servilleta + CTA.

---

## 5. Cómo producir el HTML y el PDF

1. Copia `.agents/skills/linkedin-slides-carousel/templates/carrusel-base.html` a `content/drafts/github-actions-primer-ci/assets/carrusel.html`.
2. Reemplaza las 3 slides de ejemplo por las 8 slides del guion; agrega los componentes de `carrusel-base.html` o copia patrones de `content/published/2026-11-app-super-sheets-parte-2/assets/slides.html` (capturas, prompt-card, takeaway, bridge) y de `carrusel.html` de DeepSeek (si usas barras o diagramas).
3. Ajusta `NN/08` en cada pie y el `@page` se mantiene igual (`1080px 1350px`).
4. Ejecuta el QA/export de `references/qa-export.md`, revisa las capturas al 38 % y corrige aire/legibilidad.
5. Registra la pieza (`slides.md`, `content/IDEAS.md`, `content/styles/README.md` si hay variante) y reporta sin commitear salvo que te lo pidan.
