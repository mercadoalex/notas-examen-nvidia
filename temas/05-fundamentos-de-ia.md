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

## El gradiente: cómo aprende un modelo

**La idea en una frase:** el gradiente le dice a cada peso del modelo hacia dónde moverse, y cuánto, para que baje el error.

**Una imagen: bajar un cerro con niebla.** Quieres llegar al valle y no ves el camino. Solo sientes con los pies hacia dónde baja el piso.

| La imagen | La parte real |
|---|---|
| Tu posición en el cerro | Los valores actuales de los pesos |
| La altura | El error (la pérdida, o loss) |
| La inclinación que sientes con los pies | **El gradiente** |
| Dar un paso cuesta abajo | **Descenso del gradiente**: ajustar los pesos |
| El largo de tu paso | **Tasa de aprendizaje** (learning rate) |
| Llegar al valle | El modelo ya aprendió: error mínimo |

**Un ejemplo con números.** Un modelo con un solo peso `w` hace la cuenta: predicción = `w × x`. El dato es `x = 2` y la respuesta correcta es `10`, así que el `w` ideal es 5. El modelo no lo sabe. Empieza con `w = 1` y usa una tasa de aprendizaje de 0.05.

| Paso | w | Predicción | Error | Gradiente | Qué dice |
|---|---|---|---|---|---|
| 1 | 1.00 | 2.0 | 64.0 | -32.0 | Negativo: sube w |
| 2 | 2.60 | 5.2 | 23.0 | -19.2 | Sigue subiendo, pero menos |
| 3 | 3.56 | 7.1 | 8.3 | -11.5 | Ya casi |
| ... | → 5.00 | → 10.0 | → 0 | → 0 | Gradiente 0: llegó |

La regla de cada paso es: **peso nuevo = peso − tasa de aprendizaje × gradiente.**

- El **signo** del gradiente da la dirección: negativo es subir el peso, positivo es bajarlo.
- El **tamaño** del gradiente dice qué tan lejos estás: grande es lejos, chico es cerca.

**En un modelo real** hay miles de millones de pesos. El gradiente es una lista con un número por cada peso.

| Término | Qué es |
|---|---|
| Gradiente | Cuánto y hacia dónde mover cada peso |
| Backpropagation | El método que calcula los gradientes de todos los pesos, de la última capa a la primera |
| Descenso del gradiente | Mover los pesos un poco en contra del gradiente, y repetir millones de veces |
| Tasa de aprendizaje | El tamaño del paso |

**Por qué sale en el examen:**

| Dónde aparece | Qué pasa con el gradiente |
|---|---|
| Tasa de aprendizaje muy alta | Los pasos son tan largos que te pasas del valle. El error sube y baja sin parar. |
| Tasa muy baja | Pasos diminutos. Aprende muy lento. |
| Data parallelism y all-reduce | Cada GPU calcula sus gradientes con su parte de los datos. El all-reduce promedia los gradientes de todas, y todas dan el mismo paso. |
| Memoria al entrenar | Entrenar guarda los gradientes de cada peso. Por eso necesita más memoria que inferir. |
| Inferencia | No hay gradientes. El modelo ya no aprende, solo responde. |

Lo corto: **el gradiente es la pendiente del error. Entrenar es bajar esa pendiente, paso a paso.**

## Overfitting y underfitting

![Overfitting: cuándo parar](../infografias/overfitting.png)

| Caso | Entrenamiento | Datos nuevos |
|---|---|---|
| Overfitting (memoriza) | Muy bien | Mal |
| Underfitting | Mal | Mal |
| Bien ajustado | Bien | Bien |

Cómo verlo: el error de entrenamiento baja siempre. Cuando el error de validación empieza a subir, empieza el overfitting.

Regularización: L1/L2, dropout, early stopping, más datos o aumento de datos.

## k-means: agrupar sin etiquetas

**k-means** agrupa datos **sin etiquetas** en **k grupos** de cosas parecidas. Es aprendizaje **no supervisado** (clustering).

| Paso | Qué hace |
|---|---|
| 1 | Eliges k, por ejemplo 3 grupos |
| 2 | Pone 3 centros al azar |
| 3 | Cada dato se va con el centro más cercano |
| 4 | Mueve cada centro al medio de su grupo |
| 5 | Repite hasta que los grupos ya no cambian |

**Ejemplo:** una tienda agrupa a sus clientes por gasto y frecuencia de compra. Salen 3 grupos: "compran poco", "frecuentes" y "grandes compradores". Nadie le dijo los grupos antes.

| Sirve para | No sirve para |
|---|---|
| Agrupar clientes, documentos o datos parecidos | Clasificar con etiquetas (perro o gato) |
| Encontrar patrones sin respuesta conocida | Imágenes: para eso va la CNN |

En GPU, k-means corre con **cuML** de RAPIDS.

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

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Operaciones](04-operaciones-y-monitoreo.md) · **Siguiente:** [Siglas](06-siglas.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
