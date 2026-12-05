# ADR-0007: LLM con Claude tras una abstracción; RAG con citas obligatorias

- **Estado:** Propuesto
- **Fecha:** 2026-12-04
- **Tarjetas:** T-025

## Contexto
El asistente trabaja con documentos regulatorios largos. Un error sin fuente tiene un costo reputacional alto. Además, los documentos externos pueden contener texto que intente manipular al modelo (prompt injection).

## Decisión
- **Proveedor inicial:** Anthropic Claude, detrás de una interfaz propia `LLMClient` (los tests usan un cliente falso). El modelo concreto se fija en la configuración y se elige consultando la documentación vigente al implementar.
- **Patrón:** recuperación híbrida (SQL estructurado + texto + vectores), con contexto etiquetado por id de cita.
- **Regla dura:** la API verifica que cada cita de la respuesta exista en el contexto entregado. Si falla, responde "no tengo información suficiente".
- **Seguridad:** el system prompt declara el contenido recuperado como **datos no confiables**. Los documentos no habilitan herramientas con efectos laterales.
- **Evaluación:** set dorado de al menos 50 preguntas; las métricas de fidelidad y precisión de citas bloquean el deploy si retroceden.

## Consecuencias
- **Positivas:** respuestas verificables; se puede cambiar de proveedor sin reescribir la lógica.
- **Negativas:** el costo por consulta debe monitorearse (RNF-08); habrá respuestas conservadoras.
- **Cómo se verifica:** evals en la CI; tests de prompt injection.
