---
title: "Cómo dejé de depender de un solo proveedor de IA y armé mi flujo multi-agente (Parte 1)"
series: "Flujo multi-agente sin vendor lock-in"
part: 1
status: draft
platform: linkedin
format: "video nativo (motion graphics + voice-off)"
tags:
  - AgenticAI
  - SoftwareEngineering
  - Productividad
  - OpenCode
  - Gemini
  - IA
---

## Concepto del post

Copy corto y guardable que acompaña al video de motion graphics (65–75 s). La historia completa y el ritmo visual viven en el video; el texto sirve para frenar el scroll en el feed, dejar la lista clara de herramientas como referencia y abrir conversación sobre *vendor lock-in* en herramientas de IA.

---

## Copy del post (listo para LinkedIn)

```text
Cuando Claude Code dejó de funcionar por restricciones regionales en Venezuela, me di cuenta de algo incómodo: tenía un vendor lock-in enorme en mi forma diaria de programar.

Opus y el ecosistema de Anthropic son buenísimos, pero en lugar de pelearme con el bloqueo decidí aplicar el mismo principio que uso en arquitectura de software: desacoplar el flujo de trabajo del proveedor.

En este video de poco más de un minuto te muestro cómo separé "el cerebro" de "las manos" en mi flujo multi-agente actual:

🧠 Orquestación (el cerebro): Antigravity CLI con Google AI Pro. Uso Neon como orquestador principal por su relación calidad/precio para razonar, planificar y revisar (apoyado en Hydrogen, Carbon y Argon según la tarea).
🛠️ Ejecución, research y tests (las manos): OpenCode con modelos de pesos abiertos y tiers gratuitos (siempre revisando políticas de cero retención de datos) + Junie de JetBrains para iterar y testear rápido.
🔗 Coordinación: Herdr como pegamento para orquestar sesiones y agentes en paralelo sin perder el control.

Lo mejor de este enfoque es que si mañana cambia una regla, un precio o una disponibilidad regional, cambias una pieza y sigues trabajando.

🔜 En la Parte 2 te muestro qué hice cuando me comí la cuota semanal de Antigravity y cómo terminé duplicándola armando un MCP local para Herdr conectado a la app de escritorio de Gemini.

¿Tú hoy dependes de un solo proveedor de IA para programar o ya combinas varios? 👇

#AgenticAI #SoftwareEngineering #Productividad #OpenCode #Gemini #IA
```

---

## Notas para el primer comentario (opcional)

- Listar brevemente enlaces oficiales a las herramientas mencionadas (Antigravity, OpenCode, Herdr, Junie) para no afectar el alcance del post principal.
