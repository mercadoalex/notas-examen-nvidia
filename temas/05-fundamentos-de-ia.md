# Fundamentos de IA

## Entrenar vs inferir

| | Entrenamiento | Inferencia |
|---|---|---|
| Qué hace | Ajusta los pesos | Usa el modelo ya entrenado |
| Dura | Horas o días | Siempre encendida |
| Red | InfiniBand | Menos exigente |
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
| RAG | Busca documentos al momento y los da al modelo. No reentrena. |
| Cuantización | Menos bits (FP8, INT8, FP4) para que el modelo quepa y corra más rápido |

## Paralelismo

| Tipo | Qué reparte |
|---|---|
| Data parallelism | Copia el modelo en cada GPU y reparte los datos |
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
