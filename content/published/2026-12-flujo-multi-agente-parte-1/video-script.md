---
title: "Guión de Video Motion Graphics — Cómo armé mi flujo multi-agente sin vendor lock-in (Parte 1)"
series: "Flujo multi-agente sin vendor lock-in"
part: 1
status: published
published_at: "2026-12-02"
linkedin_url: "https://lnkd.in/p/e-cT96Wh"
format: "motion-graphics-voiceover-1m45s"
aspect_ratio: "4:5 (1080×1350 · 30fps)"
audio: "voice-off + música ambiental sutil + SFX suaves"
palette: "verde grafito del portfolio (assets/panel.css)"
---

# Guión de video — Motion graphics + voice-off (1:45 · 105 s)

> **Enfoque:** *Explainer* arquitectónico en HyperFrames con tu voz en off, ritmo ágil, tipografía grande legible en teléfono y subtítulos quemados. Sin capturas pesadas de pantalla: aquí contamos el *porqué* y el diagrama *orquestación vs. ejecución* (la demo real en pantalla queda para la Parte 2).

---

## Escena 1 — Gancho: el golpe de realidad (0:00 – 0:09)
- **Visual (HyperFrames):** Fondo verde grafito. Un único bloque central (`Claude Code · 1 solo proveedor`) con una línea de pulso que se corta en seco y un ícono de bloqueo/restricción. Titular cinético grande: **"Un solo proveedor = un punto único de fallo"**.
- **Voice-off:** *"Cuando Claude Code dejó de funcionar por restricciones regionales en Venezuela, entendí algo de inmediato. Y es que tenía un punto único de fallo en mi forma de trabajar."*

## Escena 2 — Soltar y desacoplar (0:09 – 0:23)
- **Visual (HyperFrames):** El bloque único se divide en dos capas limpias estilo diagrama de arquitectura: arriba la capa de **ORQUESTACIÓN** (Antigravity) y abajo la de **EJECUCIÓN** (OpenCode). Etiqueta sutil: *"Mismo principio que en arquitectura de software: desacoplar"*.
- **Voice-off:** *"Opus y el ecosistema de Anthropic son excelentes, no hay duda de ello, pero en vez de forzar el acceso, decidí soltar y diseñar un flujo multi-agente desacoplado. Básicamente, separar la orquestación de la ejecución."*

## Escena 3 — La orquestación: Antigravity CLI + Neon (0:23 – 0:39)
- **Visual (HyperFrames):** Se ilumina la capa superior: **Antigravity CLI** (`Google AI Pro`). Tarjeta destacada para **Neon** con badge `Orquestador principal · Calidad / Precio`, que al final de la escena muta a `Orquestador intercambiable`, acompañada de chips secundarios más discretos (`Hydrogen`, `Carbon`, `Argon`) para tareas específicas. Animación breve de planificación/revisión.
- **Voice-off:** *"Como orquestador, actualmente utilizo Antigravity en la CLI con mi suscripción de Google y su modelo Neon es el que razona, planifica y revisa que en relación calidad-precio no tiene nada que envidiarle a Opus. La clave es que el orquestador es una pieza intercambiable dentro del flujo."*

## Escena 4 — La ejecución: OpenCode + Junie (0:39 – 0:55)
- **Visual (HyperFrames):** Se iluminan dos tarjetas en la capa inferior:
  - **OpenCode** → badges `Pesos abiertos` · `Tiers gratuitos` · escudo discreto `Zero Data Retention`. Roles: *Ejecución · Research · Tests*.
  - **Junie (JetBrains)** → badge `Velocidad en tests`. Rol: *Iteración · Tests*.
- **Voice-off:** *"Para implementar, investigar y ejecución de test, delegué el trabajo pesado a OpenCode: modelos de peso abierto en su tier gratuito y la suscripción de OpenCode Go, siempre vigilando que tengan políticas de cero retención de datos. Y para la ejecución de testing rápido me apoyo en Junie de JetBrains."*

## Escena 5 — La coordinación: Herdr (0:55 – 1:07)
- **Visual (HyperFrames):** Aparece el nodo central **Herdr** conectando con líneas animadas el bloque superior (**Antigravity · Neon**) hacia múltiples agentes en paralelo abajo (**OpenCode** + **Junie**).
- **Voice-off:** *"¿Y cómo conecto todo esto sin volverme loco entre tantas terminales? Pues utilizo Herdr. Antigravity planifica y orquesta, y Herdr coordina a los ejecutores en paralelo dentro del mismo flujo."*

## Escena 6 — Cierre + Teaser Parte 2 (1:07 – 1:45)
- **Visual (HyperFrames):** El diagrama completo se estabiliza con check verde (`Flujo desacoplado`). Cuando la voz menciona la cuota, la barra de Antigravity baja a `0%` en ámbar; después el diagrama se retira y aparece un conector **`MCP`** iluminándose. Tarjeta final: **"Parte 2: cómo dupliqué mi cuota con un MCP propio →"** + firma `Luis Izquierdo · Senior Software Engineer`, que se mantiene durante la despedida.
- **Voice-off:** *"Cuando desacoplas la orquestación de la ejecución, de verdad que no hay ningún proveedor que te frene. Hace poco lo puse a prueba, me puse a implementar directo sin delegar, y me comí toda la cuota semanal de Antigravity, faltándome unos cuantos días para el reinicio. Realmente pude haber cambiado el orquestador usando OpenCode, pero realmente es que Neon razona muy bien y no quería perderlo. Así que aproveché que mi flujo estaba desacoplado para enchufar Gemini y duplicar prácticamente mi cuota. Si quieres ver cómo lo hice, nos vemos en la Parte 2."*

---

## Texto corrido para grabar locución (~304 palabras · ~1:45)

> Cuando Claude Code dejó de funcionar por restricciones regionales en Venezuela, entendí algo de inmediato. Y es que tenía un punto único de fallo en mi forma de trabajar.
>
> Opus y el ecosistema de Anthropic son excelentes, no hay duda de ello, pero en vez de forzar el acceso, decidí soltar y diseñar un flujo multi-agente desacoplado. Básicamente, separar la orquestación de la ejecución.
>
> Como orquestador, actualmente utilizo Antigravity en la CLI con mi suscripción de Google y su modelo Neon es el que razona, planifica y revisa que en relación calidad-precio no tiene nada que envidiarle a Opus. La clave es que el orquestador es una pieza intercambiable dentro del flujo.
>
> Para implementar, investigar y ejecución de test, delegué el trabajo pesado a OpenCode: modelos de peso abierto en su tier gratuito y la suscripción de OpenCode Go, siempre vigilando que tengan políticas de cero retención de datos. Y para la ejecución de testing rápido me apoyo en Junie de JetBrains.
>
> ¿Y cómo conecto todo esto sin volverme loco entre tantas terminales? Pues utilizo Herdr. Antigravity planifica y orquesta, y Herdr coordina a los ejecutores en paralelo dentro del mismo flujo.
>
> Cuando desacoplas la orquestación de la ejecución, de verdad que no hay ningún proveedor que te frene. Hace poco lo puse a prueba, me puse a implementar directo sin delegar, y me comí toda la cuota semanal de Antigravity, faltándome unos cuantos días para el reinicio. Realmente pude haber cambiado el orquestador usando OpenCode, pero realmente es que Neon razona muy bien y no quería perderlo. Así que aproveché que mi flujo estaba desacoplado para enchufar Gemini y duplicar prácticamente mi cuota. Si quieres ver cómo lo hice, nos vemos en la Parte 2. Realmente agradecido por que hayas llegado hasta acá. Y bueno, te leo en los comentarios. Gracias, nos leemos.

---

## Notas de producción (antes de montar en HyperFrames)

- [x] Definir formato del lienzo: `16:9` (clásico desktop/portfolio) o `4:5` (`1080×1350`, ocupa más pantalla en el feed móvil de LinkedIn).
- [x] Grabar voice-off primero para fijar tiempos exactos de cada escena (regla del pipeline de HyperFrames: el audio manda el timing).
- [x] Normalizar audio (`-16 LUFS`), generar `.srt` y extraer miniatura para `data/activity.json`.
