# Fundamentos de IA

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · **IA** · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 1, 7 y 8 de `00-la-historia-completa.md`. Para qué se necesita todo el hardware: para que un modelo aprenda (entrenar) y luego trabaje (inferir). Aquí está lo que ocurre dentro del modelo: aprender sin memorizar, dividir los datos, ajustar un modelo ya entrenado y decidir si corre en la nube o en el borde.

## Entrenar vs inferir

| | Entrenamiento | Inferencia |
|---|---|---|
| Qué hace | Ajusta los pesos | Usa el modelo ya entrenado |
| Dura | Horas o días | Siempre encendida |
| Red | InfiniBand (red de alto rendimiento y baja latencia para clústeres) | Menos exigente |
| Meta | Terminar rápido | Baja latencia |
| Si falla | Checkpoint | Réplicas |

## Overfitting y underfitting

![Overfitting: cuándo parar](../infografias/overfitting.png)

| Caso | Entrenamiento | Datos nuevos |
|---|---|---|
| Overfitting (memoriza) | Muy bien | Mal |
| Underfitting | Mal | Mal |
| Bien ajustado | Bien | Bien |

Cómo verlo: el error de entrenamiento baja siempre. Cuando el error de validación empieza a subir, empieza el overfitting.

Regularización: L1/L2, dropout, early stopping, más datos o aumento de datos.

## Datos

| Conjunto | Uso |
|---|---|
| Entrenamiento (~70%) | El modelo aprende |
| Validación (~15%) | Vigilar y ajustar decisiones |
| Prueba (~15%) | Nota final, una sola vez |

Si se usa el conjunto de prueba para ajustar, la nota final deja de ser honesta.

## Ciclo de vida

Recolectar y preparar datos → entrenar → evaluar → desplegar → monitorear → reentrenar.

Deriva de datos (data drift): los datos reales cambian y el modelo pierde calidad. Se detecta con monitoreo y se arregla reentrenando.

## Ajuste fino, RAG y cuantización

| Técnica | Qué hace |
|---|---|
| Ajuste fino (fine-tuning) | Sigue entrenando un modelo base con datos propios |
| RAG (Retrieval-Augmented Generation: buscar documentos y luego responder con ellos) | Busca documentos al momento y los da al modelo. No reentrena. |
| Cuantización | Menos bits (FP8 (Floating Point de 8 bits), INT8 (Integer de 8 bits), FP4 (Floating Point de 4 bits: número con decimales guardado en 4 bits)) para que el modelo quepa y corra más rápido |

## Paralelismo

| Tipo | Qué reparte |
|---|---|
| Data parallelism | Copia el modelo en cada GPU (Graphics Processing Unit: chip con miles de núcleos que hace muchos cálculos a la vez) y reparte los datos |
| Model / pipeline parallelism | Reparte las capas entre GPUs |

## Borde vs nube

| Razón para el borde | Detalle |
|---|---|
| Latencia | No viaja al centro de datos |
| Sin internet | Funciona sin red |
| Ancho de banda | Se envían solo resultados |
| Privacidad | Los datos no salen del sitio |
| Costo | Menos datos enviados |

Patrón común: se entrena en la nube y se infiere en el borde.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA: qué es RAG](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/)
- [Google: overfitting (curso de ML)](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting)
- [NVIDIA NeMo Guardrails (GitHub)](https://github.com/NVIDIA/NeMo-Guardrails)
- [NVIDIA: entrenamiento vs inferencia](https://blogs.nvidia.com/blog/difference-deep-learning-training-inference-ai/)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Operaciones](04-operaciones-y-monitoreo.md) · **Siguiente:** [Siglas](06-siglas.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
