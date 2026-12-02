---
title: "Me quedé sin cuota en Antigravity, armé un MCP local para Herdr y enchufé Gemini como segundo orquestador (Parte 2)"
series: "Flujo multi-agente sin vendor lock-in"
part: 2
status: draft
depends_on: "content/drafts/flujo-multi-agente-parte-1/"
platform: linkedin
format: "video nativo (demo real + motion graphics)"
related_post: "PENDIENTE — agregar link de Parte 1 al publicar"
tags:
  - AgenticAI
  - MCP
  - Gemini
  - OpenCode
  - SoftwareEngineering
  - Productividad
---

## Concepto del post

Continuación directa de la Parte 1. Muestra con un caso real cómo resolver el límite de cuota semanal de Antigravity CLI sin perder el flujo multi-agente: aprovechar la cuota independiente de la app de escritorio de Gemini conectándola a Herdr mediante un servidor MCP local propio.

---

## Copy del post (listo para LinkedIn)

```text
En la Parte 1 te mostré cómo armé mi flujo multi-agente con Antigravity CLI (Neon) orquestando a OpenCode y Junie a través de Herdr.

Funcionaba genial… hasta que un día implementé directo sin orquestar y me comí la cuota semanal de Antigravity CLI faltando varios días.

En vez de cambiar toda mi forma de trabajar, me hice una pregunta simple: la app de escritorio de Gemini también viene en mi plan de Google AI Pro, tiene cuota independiente y casi no la usaba. Además accede a mis archivos locales y tiene Neon, Hydrogen, Argon y Carbon.

El único detalle era conectarla con Herdr.

Busqué un MCP oficial de Herdr y no existía, pero su documentación está pensada para agentes. Así que con OpenCode y DeepSeek 4.1 armé un servidor MCP local en mi máquina para exponer Herdr.

En el video te muestro el resultado en vivo:
1️⃣ Le doy una instrucción a Neon desde la app de escritorio de Gemini.
2️⃣ Gemini dispara Herdr a través del MCP local.
3️⃣ Herdr coordina a OpenCode y Junie para implementar y correr tests, igual que antes.

Con eso prácticamente dupliqué mi cuota de Google sin cambiar mi workflow. Y lo más valioso a largo plazo: al estandarizar la entrada con MCP, hoy es Gemini y mañana puede ser cualquier cliente compatible actuando como orquestador.

En el primer comentario te dejo el enlace a la Parte 1 por si te la perdiste. 👇

¿Ya estás armando tus propios servidores MCP locales para conectar herramientas de tu día a día?

#AgenticAI #MCP #Gemini #OpenCode #SoftwareEngineering #Productividad
```

---

## Notas para el primer comentario

- Enlace a la **Parte 1** (una vez publicada).
- Enlace al repositorio del MCP local de Herdr (si decides hacerlo público).
