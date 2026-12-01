---
name: ai-search-visibility-auditor
description: Audita de forma manual y muestral cómo aparecen marcas, dominios y fuentes en respuestas de búsqueda generativa. Úsala cuando se pidan menciones, recomendaciones, citas o comparación entre ChatGPT, Google AI Overviews/AI Mode, Gemini, Copilot, Perplexity u otras interfaces; no para tráfico, rankings, backlinks o auditorías SEO tradicionales.
---

# AI Search Visibility Auditor

Mide observaciones verificables de respuestas generativas mediante una muestra pequeña y explícita. Entrega incidencias y patrones descriptivos, no estimaciones de cuota de mercado ni promesas de posicionamiento.

## Activación y límites

Activa esta Skill para medir si una marca aparece, se recomienda, se describe correctamente o se cita su dominio/fuentes en respuestas de búsqueda generativa; también para comparar esos resultados entre plataformas o fechas.

No la actives para tráfico orgánico, posiciones de keywords, backlinks, SEO técnico o auditorías generales del sitio: deriva a `seo-audit`, `seo-competitor-analysis` o `website-traffic-checker` según corresponda. No afirmes que puedes automatizar consultas a plataformas, cubrir todo el mercado o garantizar visibilidad. No recomiendes “hacks GEO” sin evidencia específica y verificable.

## Flujo

1. **Definir la auditoría.** Identifica marca, dominio(s) oficiales, mercado/país, idioma, oferta y plataformas objetivo. Para comparación, usa competidores nombrados por el usuario; no inventes competidores ni presentes su selección como validada. Sin comparadores, haz una lectura de marca individual. Si falta un dato que cambie materialmente el análisis, formula una sola pregunta concreta.
2. **Fijar consultas antes de observar.** Usa preguntas reales aportadas por el usuario. Si no existen, propone un conjunto claramente marcado como borrador: problema/categoría, necesidad o caso de uso y comparación/alternativas. En comparaciones, usa el mismo texto, idioma y mercado para cada plataforma y marca.
3. **Elegir profundidad.** Por defecto, ofrece una instantánea rápida de 3 consultas × 1 respuesta por plataforma y etiquétala *exploratoria*. Para una comparación más útil, recomienda 5 consultas × 3 ejecuciones independientes por plataforma; no la llames estadísticamente representativa. Para tendencias, repite el mismo protocolo en varias fechas. No existe aquí un tamaño de muestra universal.
4. **Tomar observaciones manuales.** Usa interfaces accesibles sin coste adicional, materiales que aporte el usuario o herramientas autorizadas disponibles. Registra fecha, plataforma/modo/modelo visible, país/idioma, consulta literal, resultado y fuentes. Siempre que sea posible, usa una conversación nueva por ejecución y conserva ajustes de búsqueda y personalización comparables. Si la interfaz no está disponible o exige login no autorizado, detente y pide resultados/capturas al usuario; no simules la consulta.
5. **Registrar evidencia mínima.** Crea una fila por respuesta. Para `valid_response`, usa `yes` si se obtuvo una respuesta que se puede analizar y `no` si no. Para `brand_mentioned`, `brand_recommended` y `owned_domain_cited`, usa `yes`, `no` o `unknown`; no conviertas falta de acceso o evidencia ambigua en `no`. Separa varias URLs con punto y coma en `source_urls`. Guarda solo una cita breve y elimina cualquier dato privado; no copies respuestas completas.
6. **Calcular y comparar.** Si se aporta el CSV basado en `templates/observations.csv`, ejecutar `scripts/summarize_observations.py` para resumir tasas descriptivas por plataforma. De otro modo, contar de forma explícita los denominadores. Comparar plataformas solo si idioma, mercado, consulta, modo web y condiciones son suficientemente parecidos; explicar cualquier diferencia relevante.
7. **Informar límites y siguientes pasos.** Entregar resultados, evidencia, cobertura y acciones proporcionales a lo observado. No extrapolar una muestra a todo el mercado ni a futuras respuestas. No afirmar causalidad entre una táctica y una mención.

## Métricas válidas

- **Tasa de mención observada:** respuestas válidas con mención clara ÷ respuestas válidas cuyo estado de mención es sí/no.
- **Tasa de recomendación observada:** mismo cálculo para recomendaciones explícitas.
- **Tasa de cita de dominio propio observada:** respuestas válidas con cita de dominio propio ÷ respuestas válidas cuyo estado de cita es sí/no.

Mostrar siempre numerador/denominador y tamaño de muestra. Excluir estados desconocidos del denominador y mostrarlos como desconocidos. Estas tasas describen solo la muestra; no son cuota de mercado, “share of voice” del mercado ni prueba de tendencia. No sumar respuestas y citas como si fueran unidades equivalentes.

## Privacidad, permisos y coste

No enviar datos personales, credenciales, información confidencial de clientes ni prompts internos a buscadores públicos. Minimizar el texto guardado y usar citas breves. No iniciar sesión, contratar planes, usar APIs de pago, automatizar consultas ni generar tareas recurrentes sin autorización y aviso de coste. Si el análisis requiere más consultas manuales, explicar el tiempo adicional antes de ampliarlo.

## Formato de entrega

Usar `templates/report.md` como estructura flexible. Separar claramente: observaciones directas, interpretación, incertidumbres y recomendaciones. Citar enlaces/capturas del material realmente revisado; marcar “no observado” cuando falte acceso. Consultar `references/platform-notes.md` para no confundir reportes first-party de Google con una auditoría manual ni asumir que la interfaz de Copilot expone siempre las mismas fuentes.

## Ejemplos de activación

- “Compara cómo aparecen mi marca y estos tres competidores en respuestas sobre CRM en España.”
- “¿Qué fuentes cita Copilot o ChatGPT al resolver esta necesidad y aparece nuestro dominio?”

Ejemplo de **no activación**: “Audita el tráfico orgánico, los backlinks y las keywords de mi web.” Debe derivarse a la Skill SEO pertinente.
