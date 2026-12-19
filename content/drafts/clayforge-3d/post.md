---
title: "ClayForge 3D: cómo nace un personaje 3D por $0"
status: draft
platform: linkedin
format: "post + presentación interactiva (opcional: carrusel 4:5 / demo)"
repo: "https://github.com/leip1493/clayforge-3d"
demo_guide: "https://leip1493.github.io/clayforge-3d/pipeline-3d-guide.html"
demo_viewer: "https://leip1493.github.io/clayforge-3d/viewer-3d.html"
tags:
  - 3D
  - ThreeJS
  - WebGL
  - AgenticAI
  - OpenSource
  - SoftwareEngineering
---

## Concepto del post

Presentar **ClayForge 3D**, un pipeline local de costo $0 que ya tiene lista su presentación visual interactiva (`pipeline-3d-guide.html`) y su visor WebGL PBR (`viewer-3d.html`) en un repositorio independiente.

- **Qué resuelve:** convertir una referencia 2D en un asset 3D PBR (`.glb`) listo para web, riggeado y animado, sin pagar créditos de APIs 3D ni depender de Blender.
- **Cómo está armado:** flujo por etapas con herramientas intercambiables y contratos claros: referencia 2D → malla base 3D → guías ortográficas *clay* + proyección multivista → bake UV/PBR (`xatlas`) → optimización WebP/JPEG para Three.js → auto-rigging, animaciones y compatibilidad con Mixamo → visor interactivo WebGL.
- **Activos ya listos en `clayforge-3d`:** guía interactiva con comparativas y glosario (`guide-webp/`), visor Three.js (`viewer-3d.html`), 3 personajes (`naluffy`, `zorosuke`, `sakumi`), props con Sculta y workflow de despliegue a GitHub Pages (rama `sculta` y `main`).
- **Pendiente antes de publicar:** revisar el copy, confirmar que el deploy de GitHub Pages esté actualizado con el último commit, decidir si se acompaña con carrusel 4:5 en PDF o capturas/GIF del visor, y registrar el post en `data/activity.json`.

---

## Copy del post (borrador listo para ajustar)

```text
¿Cuánto cuesta pasar de un dibujo 2D a un personaje 3D animado para la web? En este experimento, $0.

Armé ClayForge 3D: un pipeline local por etapas para convertir referencias 2D en modelos .glb con texturas PBR, rig y animaciones, sin pagar créditos de APIs 3D y sin depender de Blender.

Lo que más me interesaba no era solo el resultado visual, sino diseñar el flujo con criterio de ingeniería: cada etapa es una pieza intercambiable con entrada y salida claras, así no quedas atado a una sola herramienta.

El recorrido completo incluye:
1️⃣ Malla base desde una referencia 2D.
2️⃣ Guías ortográficas tipo clay y proyección multivista alineada a la silueta.
3️⃣ Bake UV y texturas PBR con xatlas (más variantes optimizadas en WebP/JPEG para web).
4️⃣ Auto-rigging, clips de animación y retargeting compatible con Mixamo.
5️⃣ Visor interactivo en Three.js para inspeccionar los modelos directo en el navegador.

Además dejé una guía visual interactiva que explica cada paso con comparativas reales de antes y después, pensada para entenderse aunque no trabajes en 3D.

En el primer comentario te dejo la guía interactiva, el visor 3D y el repositorio para que puedas probarlo o adaptarlo a tu propio flujo. 👇

¿Qué tipo de herramienta creativa o experimental te gustaría armar con un pipeline modular de costo $0?

#3D #ThreeJS #WebGL #AgenticAI #OpenSource #SoftwareEngineering
```

---

## Notas para el primer comentario

- **Guía visual interactiva:** https://leip1493.github.io/clayforge-3d/pipeline-3d-guide.html
- **Visor 3D PBR (Three.js):** https://leip1493.github.io/clayforge-3d/viewer-3d.html
- **Repositorio:** https://github.com/leip1493/clayforge-3d
