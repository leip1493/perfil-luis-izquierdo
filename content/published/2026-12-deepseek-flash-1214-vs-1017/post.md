---
title: "DeepSeek 1214 vs 1017: mi regalo de cumpleaños, explicado en simple"
series: "Análisis de modelos de IA"
status: ready-to-publish
platform: linkedin
format: "post + carrusel (carrusel.pdf) + presentación interactiva (slides.html)"
created_at: "2026-12-15"
published_at: "2026-12-15"
linkedin_url: ""
presentation_url: "https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/"
presentation_direct_url: "https://leip1493.github.io/perfil-luis-izquierdo/content/published/2026-12-deepseek-flash-1214-vs-1017/assets/slides.html"
demo_url: "https://leip1493.github.io/tamagotchi-3d/"
repo_url: "https://github.com/leip1493/tamagotchi-3d"
carousel_pdf: "assets/carrusel.pdf"
thumbnail: "assets/og-preview.png"
tags:
  - DeepSeek
  - AgenticAI
  - IA
  - OpenSource
  - SoftwareEngineering
  - OpenCode
---

## Copy final para LinkedIn

```text
El 14 de diciembre fue mi cumpleaños y DeepSeek lanzó la build 1214 de V4.1-Flash justo ese día. Regalo aceptado.

La versión anterior (1017) ya me había abierto los ojos sobre lo lejos que llegaron los modelos de pesos abiertos. En mi flujo diario uso un orquestador fuerte para planificar y revisar, pero delego la implementación, los tests y la investigación en OpenCode Go coordinado con Herdr. Ahí es donde DeepSeek Flash me viene rindiendo muy bien.

Lo interesante de la build 1214 es que no cambia el tamaño del modelo ni el precio: sigue siendo deepseek-flash, con licencia MIT y las mismas tarifas, pero suma tres mejoras concretas para trabajar con agentes:

- Herramientas en paralelo: antes pedía una herramienta, esperaba, pedía otra y volvía a esperar. Ahora lanza varias a la vez en una sola ronda.
- Computer use entrenado: salta de 74.9 a 83.3 en OSWorld V2.1 (siempre con un harness compatible, permisos y revisión humana).
- Saltos fuertes en terminal y código: +21.9 puntos en Terminal-Bench 4.1 y x4.1 en Terminal-Bench Science 0.1 (cifras publicadas por DeepSeek).

Para no quedarme solo en la teoría, la puse a prueba con algo que me divierte: me gustan los videojuegos, así que le pedí construir un Tamagotchi 3D jugable desde una sola imagen de referencia hecha con Nano Banana 2.

Todo lo demás lo armó DeepSeek 1214 en OpenCode Go: geometría 3D procedural en Three.js (sin archivos .glb externos), cadena con física real, pantalla LCD pixel-art interactiva, audio sintetizado y 21 pruebas unitarias con CI/CD en GitHub Pages. Todo en 9 turnos y $0 extra dentro de la suscripción.

En el carrusel te dejo el resumen visual: qué cambió, cómo usar la perilla de thinking, dónde rinde (y dónde no) y las métricas reales de esa sesión.

En el primer comentario te dejo la presentación interactiva completa (con simulador en paralelo, glosario de 30 términos pensado también si no eres técnico y las fuentes oficiales) y el enlace para jugar el Tamagotchi 3D directo en el navegador.

¿Tú ya estás probando modelos de pesos abiertos en tu flujo o sigues 100 % con modelos cerrados? Te leo en comentarios.

#DeepSeek #AgenticAI #IA #OpenSource #SoftwareEngineering #OpenCode
```

**Adjunto en LinkedIn:** `assets/carrusel.pdf` (carrusel vertical 4:5 · 10 slides · 1080×1350 px).

---

## Primer comentario (enlaces)

```text
Aquí te dejo los enlaces que mencioné en el post:

Presentación interactiva completa (11 slides, simulador en paralelo, perilla de thinking y glosario de 30 términos):
https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/

Tamagotchi 3D jugable directo en el navegador (construido con DeepSeek 1214):
https://leip1493.github.io/tamagotchi-3d/

Repositorio del Tamagotchi 3D (código, skills y el BUILD-LOG.md real de la sesión):
https://github.com/leip1493/tamagotchi-3d

Fuentes oficiales de DeepSeek:
- Model card DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Changelog API y Thinking Mode: https://api-docs.deepseek.com/updates/
```

---

## Notas de publicación

- **Antes de publicar en LinkedIn:** hacer commit y push de esta carpeta + `deepseek-1214/index.html` a `main` para que la URL `https://leip1493.github.io/perfil-luis-izquierdo/deepseek-1214/` responda en vivo en GitHub Pages (tarda ~30–90 s tras el push).
- **Después de publicar en LinkedIn:** pegar el enlace corto (`https://lnkd.in/...`) en `linkedin_url` de este archivo, registrar la entrada en `data/activity.json` con `thumbnail: "content/published/2026-12-deepseek-flash-1214-vs-1017/assets/og-preview.png"` y ejecutar `python scripts/build_standalone.py`.
