# Proyectos destacados

## Proyecto 1: Pipeline de preparación y limpieza de datos de keystrokes

**Estado:** Implementación técnica documentada.  
**Lenguaje:** R.

### Problema

Necesidad de preparar datasets de eventos de escritura y query segments para realizar análisis posteriores, controlando qué observaciones y variables permanecen en el conjunto final.

### Solución

Desarrollo de funciones modulares para automatizar el procesamiento y limpieza de los datos.

### Componentes principales

#### filter_by_qs()

Función destinada a filtrar datasets según el valor de query segment.

Características:
- Permite visualizar la distribución completa de query segments.
- Permite filtrar registros según un valor específico de `qs`.
- Genera gráficos de distribución mediante ggplot2.
- Se contempla registrar la cantidad de observaciones eliminadas.

#### prep_keystrokes()

Función principal para coordinar el procesamiento del dataset.

Parámetros documentados:
- `qs_value`: valor de query segment utilizado para filtrar.
- `apply_qs_filter`: permite activar o desactivar el filtrado.
- `drop_vars`: variables que deben eliminarse.
- `outlier_multiplier`: multiplicador utilizado para la detección de outliers.

Operaciones:
1. Registro del número inicial de observaciones.
2. Conversión de `dificultad_disc` en factor.
3. Filtrado opcional por query segment.
4. Eliminación de datos faltantes.
5. Detección y eliminación de outliers mediante IQR.
6. Eliminación de variables innecesarias.

### Decisiones técnicas

- Modularización mediante funciones reutilizables.
- Parametrización de las operaciones de limpieza.
- Separación de las distintas etapas del procesamiento.
- Flexibilidad para adaptar los criterios de filtrado.

### Tecnologías

- R.
- ggplot2.
- dplyr.
- tidyverse.

### Enlaces

Repositorio: Pendiente.  
Demo: Pendiente.

---

## Proyecto 2: Aprendizaje de arquitecturas RAG y agentes basados en LLMs

**Estado:** Área de especialización y aprendizaje.

### Objetivo

Desarrollar conocimientos para construir aplicaciones de inteligencia artificial generativa basadas en modelos de lenguaje, recuperación de información y agentes autónomos.

### Áreas de interés

- Large Language Models.
- Retrieval-Augmented Generation.
- Sistemas de recuperación de información.
- Agentes basados en LLMs.
- Arquitecturas de aplicaciones de IA generativa.

### Estado

No se ha documentado todavía una implementación concreta, arquitectura técnica, framework utilizado o resultados de evaluación.

### Enlaces

Repositorio: Pendiente.