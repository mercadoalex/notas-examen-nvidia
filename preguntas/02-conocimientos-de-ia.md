# Conocimientos de IA (80 preguntas)

<!-- nav -->
[Inicio](../README.md) · [Historia](../temas/00-la-historia-completa.md) · [Resumen](../temas/07-resumen-una-pagina.md) · [Infraestructura](../temas/01-infraestructura.md) · [Redes y datos](../temas/02-redes-y-datos.md) · [Software](../temas/03-software-nvidia.md) · [Operaciones](../temas/04-operaciones-y-monitoreo.md) · [IA](../temas/05-fundamentos-de-ia.md) · [Siglas](../temas/06-siglas.md) · [Preguntas: infraestructura](01-infraestructura.md) · **Preguntas: IA** · [Preguntas: operaciones](03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

Preguntas originales de práctica. IA-01 a IA-20 vienen del primer borrador. IA-21 a IA-39 son nuevas.

### IA-01
¿Cuál es la diferencia entre entrenamiento e inferencia?

- A) Son lo mismo
- B) El entrenamiento ajusta los pesos del modelo. La inferencia usa el modelo ya entrenado.
- C) La inferencia necesita más datos
- D) El entrenamiento no usa GPU

**Respuesta: B.** Entrenar ajusta los pesos. Inferir usa el modelo ya listo.

### IA-02
¿Qué software sirve modelos en producción en varias plataformas y formatos (TensorRT, PyTorch, ONNX)?

- A) Nsight
- B) Docker Hub
- C) Triton Inference Server
- D) Jupyter

**Respuesta: C.** Triton sirve modelos de varios formatos en producción.

### IA-03
¿Qué es un NVIDIA NIM?

- A) Un tipo de GPU
- B) Un switch
- C) Un sistema de archivos
- D) Un microservicio en contenedor con un modelo optimizado para inferencia

**Respuesta: D.** NIM = NVIDIA Inference Microservices: contenedores listos para desplegar modelos de IA.

### IA-04
¿Qué librería realiza operaciones colectivas (all-reduce) entre GPUs?

- A) NCCL
- B) cuBLAS
- C) cuDF
- D) DALI

**Respuesta: A.** NCCL hace all-reduce y otras operaciones entre GPUs.

### IA-05
Entrenas un modelo muy grande que no cabe en una GPU. ¿Qué técnica reparte las capas entre GPUs?

- A) Data parallelism
- B) Early stopping
- C) Model (pipeline) parallelism
- D) Dropout

**Respuesta: C.** Model/pipeline parallelism reparte las capas entre GPUs. Data parallelism copia el modelo entero en cada GPU.

### IA-06
¿Qué formato de precisión reduce memoria y acelera la inferencia con poca pérdida de calidad?

- A) FP64
- B) FP8 / INT8 con TensorRT
- C) FP128
- D) Decimal

**Respuesta: B.** Usa menos memoria y corre más rápido. Se usa en inferencia, no al entrenar.
*FP = Floating Point (con decimales). INT = Integer (entero).*

### IA-07
¿Qué es NGC?

- A) Un tipo de GPU
- B) Un cable de red
- C) Un sistema de archivos
- D) Un catálogo de contenedores y modelos de NVIDIA

**Respuesta: D.** NGC (NVIDIA GPU Cloud) trae contenedores con drivers y librerías que ya funcionan juntos. Registro: `nvcr.io`.

### IA-08
¿Qué hace TensorRT?

- A) Optimiza modelos para inferencia rápida
- B) Entrena modelos
- C) Monitorea GPUs
- D) Reparte trabajos

**Respuesta: A.** TensorRT convierte el modelo a formatos como FP8/INT8 y lo hace correr más rápido en la GPU.

### IA-09
¿Qué significa FP8?

- A) Número entero de 8 bits
- B) Número con decimales de 8 bits
- C) 8 GPUs
- D) 8 nodos

**Respuesta: B.** FP8 = Floating Point de 8 bits.

### IA-10
Un servicio de inferencia recibe muchas peticiones pequeñas. Debes subir el rendimiento sin romper el límite de latencia. ¿Qué función de Triton ayuda más?

- A) Entrenamiento distribuido
- B) MIG
- C) Dynamic batching
- D) Checkpointing

**Respuesta: C.** Junta peticiones pequeñas en un lote sin pasar el límite de latencia.

### IA-11
Un LLM no cabe en la memoria de una GPU para inferencia. Quieres ejecutarlo en una sola GPU. ¿Qué opción es la más directa?

- A) Más épocas de entrenamiento
- B) Aumentar la tasa de aprendizaje
- C) Usar más nodos de entrenamiento
- D) Cuantizar a FP8/INT8 con TensorRT

**Respuesta: D.** Cuantizar reduce la memoria para que el modelo quepa.

### IA-12
Un equipo ajusta (fine-tuning) un modelo de lenguaje ya entrenado con sus propios documentos legales. ¿Qué describe mejor este proceso?

- A) Seguir entrenando un modelo base con datos propios para una tarea concreta
- B) Entrenar un modelo desde cero con datos aleatorios
- C) Convertir el modelo a INT8 para inferencia
- D) Repartir el modelo entre varias GPUs

**Respuesta: A.** El fine-tuning parte de un modelo base y lo adapta con datos propios.

### IA-13
Un chatbot debe responder con datos internos de la empresa que cambian cada día, sin reentrenar el modelo. ¿Qué técnica usas?

- A) Entrenar de nuevo cada noche
- B) Aumentar la temperatura del modelo
- C) RAG (generación aumentada por recuperación)
- D) Usar MIG

**Respuesta: C.** RAG busca los documentos en el momento y se los pasa al modelo. No hay que reentrenar.

### IA-14
¿Cuál es el orden típico de un proyecto de IA?

- A) Desplegar, entrenar, recolectar datos, evaluar
- B) Recolectar y preparar datos, entrenar, evaluar, desplegar, monitorear
- C) Entrenar, recolectar datos, desplegar, borrar
- D) Monitorear, entrenar, preparar datos, desplegar

**Respuesta: B.** Primero van los datos. Después entrenar, evaluar, desplegar y monitorear.

### IA-15
Un modelo en producción da peores resultados que hace 6 meses, porque los datos reales cambiaron. ¿Cómo se llama y qué haces?

- A) Overfitting. Entrenas menos.
- B) Cuantización. Cambias a INT8.
- C) Latencia. Compras más GPUs.
- D) Deriva de datos (data drift). Monitoreas y reentrenas con datos nuevos.

**Respuesta: D.** Los datos del mundo cambian y el modelo queda viejo. Se detecta con monitoreo y se corrige reentrenando.

### IA-16
Un modelo tiene 99% de exactitud con los datos de entrenamiento, pero solo 70% con datos nuevos. ¿Qué pasa y qué haces?

- A) Overfitting. Usas más datos, aplicas regularización o paras antes (early stopping).
- B) Underfitting. Entrenas menos tiempo.
- C) Deriva de datos. Cambias de GPU.
- D) Cuantización. Pasas a INT8.

**Respuesta: A.** El modelo memorizó los datos de entrenamiento y no aprendió la regla general.

### IA-17
Entrenas una red neuronal y obtienes estas curvas:

| Época | Error de entrenamiento | Error de validación |
|---|---|---|
| 5 | 0.40 | 0.42 |
| 15 | 0.15 | 0.30 |
| 30 | 0.02 | 0.45 |

¿Cuál es la mejor acción?

- A) Seguir entrenando hasta 100 épocas
- B) Parar cerca de la época 15 (early stopping) y añadir regularización o más datos
- C) Cambiar a INT8 para bajar el error
- D) Subir la tasa de aprendizaje y entrenar más

**Respuesta: B.** El error de entrenamiento siempre baja. El de validación baja hasta la época 15 y luego sube: ahí empieza el overfitting. INT8 es para inferencia y no arregla el aprendizaje.

### IA-18
Un modelo tiene 98% de exactitud en entrenamiento y 72% en validación. ¿Qué técnica de regularización ayuda?

- A) Subir el número de capas
- B) Pasar a FP8
- C) Dropout
- D) Usar más GPUs

**Respuesta: C.** Dropout apaga neuronas al azar durante el entrenamiento, así el modelo no depende de unas pocas.

### IA-19
¿Para qué sirve el conjunto de validación?

- A) Que el modelo aprenda los pesos
- B) Dar la nota final, usado muchas veces
- C) Guardar el modelo en producción
- D) Vigilar el modelo mientras entrena y ajustar decisiones (época de parada, hiperparámetros)

**Respuesta: D.** La validación guía las decisiones. Los pesos se aprenden con el conjunto de entrenamiento.

### IA-20
Un equipo ajusta el modelo mirando el conjunto de prueba una y otra vez, hasta que la nota sube. En producción el modelo rinde peor. ¿Qué falló?

- A) El conjunto de prueba se filtró al proceso de ajuste, así la nota final ya no es honesta
- B) Se usó poca GPU
- C) El modelo usó INT8
- D) Faltó RAG

**Respuesta: A.** El conjunto de prueba se usa una sola vez, al final.

## Preguntas nuevas

### IA-21
¿Cuál es la relación correcta entre IA, aprendizaje automático (ML) y aprendizaje profundo (DL)?

- A) El ML contiene a la IA y al DL
- B) La IA contiene al ML, y el ML contiene al DL
- C) El DL contiene al ML y a la IA
- D) Son tres cosas separadas

**Respuesta: B.** El DL es un tipo de ML, y el ML es un tipo de IA.

### IA-22
Un banco entrena un modelo con miles de correos ya marcados como "spam" o "no spam". ¿Qué tipo de aprendizaje es?

- A) No supervisado
- B) Por refuerzo
- C) Supervisado
- D) Generativo

**Respuesta: C.** Hay datos con etiqueta (la respuesta correcta), así que es aprendizaje supervisado.

### IA-23
Una tienda quiere agrupar clientes parecidos, sin ninguna etiqueta previa. ¿Qué tipo de aprendizaje usa?

- A) Supervisado
- B) Por refuerzo
- C) Clasificación con etiquetas
- D) No supervisado (clustering)

**Respuesta: D.** Sin etiquetas, el modelo busca grupos por su cuenta.

### IA-24
Un robot aprende a caminar probando acciones y recibiendo premios o castigos. ¿Qué tipo de aprendizaje es?

- A) Por refuerzo
- B) Supervisado
- C) No supervisado
- D) Transferencia

**Respuesta: A.** En el aprendizaje por refuerzo, un agente aprende de la recompensa.

### IA-25
¿Por qué las GPUs son mejores que las CPUs para aprendizaje profundo?

- A) Tienen más RAM de sistema
- B) Tienen mayor frecuencia de reloj por núcleo
- C) Tienen miles de núcleos que hacen muchas operaciones de matrices en paralelo
- D) Consumen siempre menos energía

**Respuesta: C.** El aprendizaje profundo son multiplicaciones de matrices, y una GPU las hace en paralelo.

### IA-26
¿Qué aceleran los Tensor Cores de una GPU de NVIDIA?

- A) La lectura de discos
- B) La multiplicación de matrices con precisión mixta
- C) La red entre servidores
- D) El cifrado de datos

**Respuesta: B.** Los Tensor Cores están hechos para matrices en FP16, FP8 y otros formatos de baja precisión.

### IA-27
¿Qué tipo de red neuronal se usa de forma clásica para analizar imágenes?

- A) RNN
- B) Árbol de decisión
- C) Regresión lineal
- D) CNN (red neuronal convolucional)

**Respuesta: D.** Las CNN detectan patrones en imágenes: bordes, formas, objetos.

### IA-28
¿Qué mecanismo es la base de los transformers y de los LLMs?

- A) Atención (attention)
- B) Convolución
- C) Dropout
- D) Clustering

**Respuesta: A.** La atención permite que el modelo pese qué partes del texto importan para cada palabra.
*LLM = Large Language Model (modelo de lenguaje grande).*

### IA-29
¿Qué es un token en un LLM?

- A) Una contraseña
- B) Una GPU
- C) Un trozo de texto (palabra o parte de palabra) que el modelo procesa
- D) Un tipo de memoria

**Respuesta: C.** El texto se parte en tokens antes de entrar al modelo. El costo y la velocidad se miden en tokens.

### IA-30
¿Qué limita la ventana de contexto de un LLM?

- A) Cuántas GPUs hay
- B) Cuántos tokens puede considerar el modelo a la vez
- C) Cuántos usuarios usan el servicio
- D) Cuánto disco hay

**Respuesta: B.** Es el máximo de tokens (pregunta más respuesta) que el modelo puede tener en cuenta.

### IA-31
Un chatbot inventa un dato falso con mucha seguridad. ¿Cómo se llama el problema y qué ayuda a reducirlo?

- A) Overfitting. Entrenar más épocas.
- B) Deriva de datos. Cambiar de GPU.
- C) Cuantización. Pasar a INT8.
- D) Alucinación. Usar RAG con documentos confiables.

**Respuesta: D.** RAG da al modelo fuentes reales y baja las alucinaciones.

### IA-32
En una solución RAG, ¿qué se usa para encontrar los documentos más parecidos a la pregunta?

- A) Embeddings y una base de datos vectorial
- B) Un firewall
- C) Un switch
- D) MIG

**Respuesta: A.** Los embeddings son vectores numéricos que representan el significado. La base vectorial busca los más cercanos.

### IA-33
En un LLM, ¿qué efecto tiene subir la temperatura?

- A) Respuestas más cortas
- B) Respuestas más variadas y menos predecibles
- C) Respuestas más rápidas
- D) Respuestas cifradas

**Respuesta: B.** Temperatura baja da respuestas más estables. Temperatura alta da más variedad.

### IA-34
Un equipo tiene pocos datos y quiere un buen modelo. ¿Qué técnica le conviene?

- A) Entrenar desde cero
- B) Quitar el conjunto de validación
- C) Transferencia (transfer learning): partir de un modelo preentrenado y ajustarlo
- D) Subir las épocas

**Respuesta: C.** Un modelo preentrenado ya aprendió reglas generales, así que necesita menos datos.

### IA-35
¿Qué es NVIDIA NeMo?

- A) Un switch
- B) Una GPU
- C) Un monitor de red
- D) Un marco para construir, personalizar y desplegar IA generativa (LLMs, voz)

**Respuesta: D.** NeMo cubre el ciclo de la IA generativa: datos, entrenamiento, ajuste fino y despliegue.

### IA-36
Una empresa quiere que su asistente no hable de temas prohibidos ni dé respuestas inseguras. ¿Qué usa?

- A) NeMo Guardrails
- B) DCGM
- C) NVLink
- D) MIG

**Respuesta: A.** NeMo Guardrails pone reglas y límites a las respuestas de un LLM.

### IA-37
Entrenando, la pérdida (loss) sube y baja con saltos grandes y no converge. ¿Qué ajustas primero?

- A) Más épocas
- B) Bajar la tasa de aprendizaje
- C) Subir la tasa de aprendizaje
- D) Quitar la validación

**Respuesta: B.** Con una tasa de aprendizaje muy alta, el modelo da pasos tan grandes que se pasa del mínimo.

### IA-38
El entrenamiento falla con un error de memoria de GPU (out of memory). ¿Qué haces primero?

- A) Subir la tasa de aprendizaje
- B) Aumentar las épocas
- C) Bajar el tamaño del lote (batch size)
- D) Quitar el ECC

**Respuesta: C.** Un lote más chico usa menos memoria de GPU. También ayuda la precisión mixta.

### IA-39
Un modelo de contratación trata peor a un grupo de personas, porque sus datos de entrenamiento estaban sesgados. ¿Qué haces?

- A) Nada, el modelo es neutral
- B) Más GPUs
- C) Pasar a INT8
- D) Auditar y balancear los datos, y evaluar el modelo por grupo

**Respuesta: D.** El sesgo viene de los datos. En IA responsable se revisan los datos y se mide el resultado por grupo.

## Preguntas de los simulacros del chat

Preguntas de las rondas hechas en el chat antes del examen (ver `simulacro/resultados-chat.md`).

### IA-40
Un modelo de visión entrenado con fotos de día falla con fotos de noche en producción. ¿Qué describe mejor el problema?

- A) Fallo de ECC
- B) Los datos de producción no se parecen a los de entrenamiento
- C) Poca memoria de GPU
- D) Falta de NVLink

**Respuesta: B.** Es deriva de datos: el modelo nunca vio ese tipo de datos.

### IA-41
Un asistente debe responder con políticas internas que cambian cada semana y citar el documento. ¿Qué arquitectura usas?

- A) RAG con embeddings y base de datos vectorial
- B) Entrenar el modelo de cero cada semana
- C) Subir la temperatura
- D) Cuantizar a INT8

**Respuesta: A.** RAG busca el documento al momento y lo da al modelo, sin reentrenar.

### IA-42
¿Qué ventaja da la precisión mixta (FP16 o FP8 junto con FP32) al entrenar?

- A) Elimina la necesidad de GPU
- B) Aumenta el consumo de memoria
- C) Reduce memoria y acelera el cálculo, con calidad parecida
- D) Cifra los pesos

**Respuesta: C.** Menos bits por número significa menos memoria y más velocidad.

### IA-43
Tras muchas épocas, el error de entrenamiento es 0.90 y el de validación 0.92. Los dos son altos. ¿Qué pasa?

- A) Overfitting
- B) Deriva de datos
- C) Fuga de datos
- D) Underfitting: el modelo no aprendió lo suficiente

**Respuesta: D.** Los dos errores altos indican underfitting. En overfitting, el de entrenamiento sería bajo.

### IA-44
Un LLM da respuestas a veces precisas y a veces inventadas, con temperatura 1.2. ¿Qué ajustas primero?

- A) Subir la temperatura
- B) Bajar la temperatura
- C) Quitar la ventana de contexto
- D) Cambiar de GPU

**Respuesta: B.** Una temperatura alta da respuestas más variadas y menos estables.

### IA-45
Tienes 20,000 tickets de soporte ya clasificados por personas en 5 categorías. Quieres un modelo que clasifique los nuevos. ¿Qué enfoque usas?

- A) No supervisado
- B) Por refuerzo
- C) Clustering
- D) Supervisado

**Respuesta: D.** Hay datos con etiqueta, así que es supervisado. Por refuerzo es un agente que aprende con premios.

### IA-46
¿Qué es un embedding?

- A) Un vector de números que representa el significado de un texto o una imagen
- B) Un tipo de GPU
- C) Un formato de precisión
- D) Un switch de red

**Respuesta: A.** Las cosas parecidas tienen embeddings parecidos.

### IA-47
Entrenas un modelo en 64 GPUs. Cada GPU tiene una copia del modelo y recibe una parte del lote de datos. ¿Qué técnica es?

- A) Model parallelism
- B) Pipeline parallelism
- C) Data parallelism
- D) Early stopping

**Respuesta: C.** Data parallelism copia el modelo y reparte los datos.

### IA-48
¿Por qué entrenar un modelo necesita más memoria de GPU que usarlo para inferencia?

- A) Porque usa menos datos
- B) Porque guarda gradientes, estados del optimizador y activaciones
- C) Porque usa INT8
- D) Porque no usa Tensor Cores

**Respuesta: B.** La inferencia no calcula gradientes. El entrenamiento sí, y los guarda.

### IA-49
Una empresa tiene miles de transacciones sin etiqueta. Quiere encontrar patrones raros que puedan ser fraude, sin ejemplos previos. ¿Qué enfoque usa?

- A) Supervisado
- B) Por refuerzo
- C) No supervisado (detección de anomalías)
- D) Fine-tuning

**Respuesta: C.** Sin etiquetas, el modelo busca lo que se sale de lo normal.

### IA-50
Un sistema de un almacén aprende qué ruta tomar probando caminos y ganando puntos por entregar rápido. ¿Qué tipo de aprendizaje es?

- A) Por refuerzo
- B) Supervisado
- C) No supervisado
- D) RAG

**Respuesta: A.** Aprende de premios y castigos.

### IA-51
Entrenas con 8 GPUs en un servidor usando data parallelism. En cada paso, las GPUs esperan mucho para ponerse de acuerdo. ¿Qué operación es la que tarda?

- A) Checkpointing
- B) All-reduce de los gradientes
- C) Cuantización
- D) Dynamic batching

**Respuesta: B.** El all-reduce promedia los gradientes de todas las GPUs en cada paso.

### IA-52
Un modelo clasifica fotos de perros y gatos. ¿Qué tipo de modelo es la opción clásica para imágenes?

- A) CNN (red neuronal convolucional)
- B) Regresión lineal
- C) k-means
- D) Árbol de decisión

**Respuesta: A.** La CNN busca bordes y formas. k-means agrupa sin etiquetas, no clasifica imágenes.

### IA-53
Un LLM tiene una ventana de contexto de 8,000 tokens. Un usuario pega un documento de 20,000 tokens y el modelo "olvida" el inicio. ¿Qué solución es más adecuada?

- A) Subir la temperatura
- B) Pasar a INT8
- C) Partir el documento y usar RAG para traer solo las partes relevantes
- D) Entrenar más épocas

**Respuesta: C.** RAG mete en el contexto solo lo que hace falta.

### IA-54
Un equipo tiene datos en tablas de clientes y quiere predecir quién cancelará el servicio, acelerado en GPU. ¿Qué herramienta de NVIDIA encaja mejor?

- A) Riva
- B) RAPIDS (cuDF y cuML)
- C) Omniverse
- D) DRIVE

**Respuesta: B.** Datos en tablas en GPU: RAPIDS. Riva es voz.

### IA-55
La pérdida baja muy despacio y casi no cambia después de muchas épocas. Los errores de entrenamiento y de validación siguen altos. ¿Qué ajuste probarías primero?

- A) Quitar el conjunto de validación
- B) Bajar el lote a 1
- C) Agregar dropout
- D) Un modelo con más capacidad o una tasa de aprendizaje mejor ajustada

**Respuesta: D.** Es underfitting: hay que empujar al modelo. Dropout lo frena más.

### IA-56
Un data scientist entrena una CNN en PyTorch sobre una H100. Las convoluciones corren rápido, pero nunca escribió código para la GPU. ¿Qué componente da esas convoluciones rápidas?

- A) TensorRT
- B) cuDNN
- C) Triton Inference Server
- D) DCGM

**Respuesta: B.** cuDNN trae las operaciones de aprendizaje profundo ya optimizadas.

### IA-57
¿Qué afirmación sobre CUDA es correcta?

- A) CUDA es un framework de aprendizaje automático como PyTorch
- B) CUDA es una herramienta para servir modelos
- C) CUDA solo se usa en inferencia
- D) CUDA es la plataforma de cálculo paralelo de NVIDIA, con modelo de programación, compilador, runtime y librerías

**Respuesta: D.** CUDA es una plataforma. Los frameworks corren encima de ella.

### IA-58
Un modelo entrena en 16 GPUs en 2 servidores con data parallelism. ¿Qué librería de CUDA usan PyTorch y TensorFlow para promediar los gradientes entre GPUs?

- A) NCCL
- B) cuBLAS
- C) cuDNN
- D) cuDF

**Respuesta: A.** "Entre GPUs" apunta a NCCL. cuBLAS y cuDNN trabajan dentro de una sola GPU.

### IA-59
Un equipo quiere evitar conflictos de versiones entre el framework, CUDA y cuDNN al montar un clúster nuevo. ¿Cuál es la opción más directa?

- A) Compilar cada librería desde el código en cada nodo
- B) Usar contenedores de NGC, que traen el framework, CUDA y sus librerías ya probados juntos
- C) Instalar la versión más nueva de cada pieza por separado
- D) Usar solo la CPU

**Respuesta: B.** NGC trae versiones que funcionan juntas.

### IA-60
Un modelo de fraude da 60% de exactitud en entrenamiento y 59% en validación, después de muchas épocas. ¿Qué haces?

- A) Agregar dropout
- B) Parar antes (early stopping)
- C) Usar un modelo con más capacidad o mejores variables de entrada
- D) Quitar datos de entrenamiento

**Respuesta: C.** Los dos errores altos y parecidos son underfitting.

### IA-61
Durante el entrenamiento, la pérdida sube y baja con saltos grandes y nunca baja de forma estable. ¿Qué pasa con los pasos del gradiente?

- A) La tasa de aprendizaje es muy alta, y los pasos se pasan del mínimo
- B) La tasa de aprendizaje es muy baja
- C) El modelo está en inferencia
- D) Falta MIG

**Respuesta: A.** Pasos muy grandes hacen que el error rebote. Se baja la tasa.

### IA-62
Un banco tiene millones de filas de transacciones (monto, hora, país). Quiere clasificarlas rápido en GPU con un modelo clásico de árboles. ¿Qué usa?

- A) Una CNN con Riva
- B) Un transformer con NeMo
- C) XGBoost o cuML, con cuDF de RAPIDS
- D) Omniverse

**Respuesta: C.** Tablas más árboles en GPU es RAPIDS.

### IA-63
En data parallelism con 8 GPUs, ¿qué se promedia entre todas las GPUs después de cada paso?

- A) Los datos de entrada
- B) Los gradientes
- C) Las imágenes
- D) Las etiquetas

**Respuesta: B.** Así todas las copias del modelo siguen iguales.

### IA-64
Una empresa quiere desplegar hoy mismo un LLM optimizado en Kubernetes, con una API compatible con OpenAI, sin armar el servidor ni convertir el modelo. ¿Qué usa?

- A) TensorRT solo
- B) Un NIM
- C) cuDNN
- D) Slurm

**Respuesta: B.** Un NIM trae el modelo, el motor optimizado y la API en un contenedor.

### IA-65
Un modelo da 97% de exactitud en entrenamiento y 71% en validación. ¿Qué haces?

- A) Agregar dropout o early stopping
- B) Usar un modelo más grande
- C) Subir la tasa de aprendizaje
- D) Quitar el conjunto de validación

**Respuesta: A.** Es overfitting: hay que frenar al modelo.

### IA-66
Una red neuronal entrena, pero la pérdida baja muy despacio, casi nada por época. ¿Qué ajuste del descenso del gradiente probarías?

- A) Bajar aún más la tasa de aprendizaje
- B) Subir la tasa de aprendizaje con cuidado
- C) Quitar los gradientes
- D) Pasar a INT8

**Respuesta: B.** Los pasos son muy chicos. Si la pérdida saltara, habría que bajar la tasa.

### IA-67
Un servicio de Triton recibe muchas peticiones pequeñas y la GPU está al 30%. ¿Qué función de Triton activas primero?

- A) Ensembles
- B) Versiones de modelo
- C) Dynamic batching
- D) Puerto de métricas

**Respuesta: C.** Dynamic batching junta las peticiones en lotes y aprovecha la GPU.

### IA-68
¿Qué afirmación sobre una red neuronal es correcta?

- A) Es el único tipo de modelo de aprendizaje automático
- B) Aprende ajustando sus pesos con backpropagation y descenso del gradiente
- C) No necesita datos
- D) Solo funciona en la CPU

**Respuesta: B.** Hay otros modelos (árboles, regresión, k-means), y las redes corren sobre todo en GPU.

### IA-69
Un equipo compara CPU y GPU para entrenar una red neuronal. ¿Por qué gana la GPU?

- A) Tiene núcleos más potentes, uno por uno
- B) Tiene miles de núcleos que hacen multiplicaciones de matrices en paralelo
- C) Tiene más memoria RAM del sistema
- D) No necesita driver

**Respuesta: B.** Las cuentas de una red neuronal son independientes y se hacen a la vez.

### IA-70
¿Cuál es el orden correcto del flujo de trabajo de IA?

- A) Entrenar, preparar datos, desplegar, optimizar
- B) Optimizar, entrenar, preparar datos, desplegar
- C) Preparar datos, entrenar, optimizar, inferir y desplegar
- D) Desplegar, entrenar, optimizar, preparar datos

**Respuesta: C.** Después se monitorea, y se vuelve al inicio si hay deriva de datos.

### IA-71
¿Cuál es la diferencia entre IA, aprendizaje automático y aprendizaje profundo?

- A) Son lo mismo
- B) El aprendizaje profundo es un tipo de aprendizaje automático, que es un tipo de IA
- C) La IA es un tipo de aprendizaje profundo
- D) El aprendizaje automático no usa datos

**Respuesta: B.** Son círculos uno dentro del otro.

### IA-72
¿Qué factor explica más el avance rápido de la IA en los últimos años?

- A) Menos datos disponibles
- B) Computadoras más lentas
- C) Más datos, GPUs mucho más potentes y mejores algoritmos como los transformers
- D) El fin de las redes neuronales

**Respuesta: C.** Datos, cómputo y algoritmos crecieron juntos.

### IA-73
Un LLM responde con datos viejos sobre los productos de una tienda. La tienda no quiere reentrenar. ¿Qué técnica usa?

- A) RAG
- B) Fine-tuning cada hora
- C) Subir la temperatura
- D) Data parallelism

**Respuesta: A.** "No quiere reentrenar" descarta el fine-tuning. RAG trae los datos al momento.

### IA-74
¿Qué herramienta de NVIDIA hace más pequeño y más rápido un modelo ya entrenado, antes de desplegarlo?

- A) NCCL
- B) TensorRT
- C) DCGM
- D) Slurm

**Respuesta: B.** TensorRT es el paso de optimización (FP8, INT8, unir capas).

### IA-75
Un equipo calcula el costo y la velocidad de su LLM. ¿En qué unidad se suelen medir?

- A) En GPUs por segundo
- B) En switches
- C) En épocas
- D) En tokens

**Respuesta: D.** El texto entra y sale en tokens. El costo y la velocidad se miden en tokens.

### IA-76
Un equipo tiene solo 500 imágenes etiquetadas de piezas defectuosas. Quiere un buen clasificador. ¿Qué técnica le conviene?

- A) Entrenar una red enorme desde cero
- B) Transfer learning: partir de un modelo ya entrenado y ajustarlo
- C) Quitar el conjunto de validación
- D) Usar k-means

**Respuesta: B.** Un modelo preentrenado ya sabe ver formas, así que necesita pocos datos.

### IA-77
¿Qué mecanismo permite a un transformer decidir qué palabras del texto importan para entender cada palabra?

- A) Atención (attention)
- B) Dropout
- C) Convolución
- D) Early stopping

**Respuesta: A.** La atención pesa la importancia de cada palabra frente a las demás.

### IA-78
Un banco quiere que su asistente de IA nunca dé consejos de inversión ni hable de la competencia. ¿Qué usa?

- A) TensorRT
- B) MIG
- C) NeMo Guardrails
- D) DALI

**Respuesta: C.** NeMo Guardrails pone reglas y límites a las respuestas de un LLM.

### IA-79
¿Qué cambia al pasar de entrenar un modelo a usarlo en inferencia?

- A) Se necesitan más gradientes
- B) La red entre nodos se vuelve más importante
- C) Se necesita más memoria que al entrenar
- D) No se calculan gradientes, importa la latencia, y se puede usar menos precisión (INT8, FP8)

**Respuesta: D.** La inferencia solo responde. Pide rapidez y puede usar menos bits.

### IA-80
¿Por qué el aprendizaje profundo suele necesitar GPUs, y el aprendizaje automático clásico no tanto?

- A) Porque el aprendizaje clásico no usa datos
- B) Porque las redes profundas tienen millones de pesos y piden muchos más datos y cálculos
- C) Porque las GPUs no sirven para el aprendizaje clásico
- D) Porque el aprendizaje profundo no usa matrices

**Respuesta: B.** Más pesos y más datos significan muchas más multiplicaciones de matrices. El aprendizaje clásico también puede ir en GPU con RAPIDS.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Preguntas: infraestructura](01-infraestructura.md) · **Siguiente:** [Preguntas: operaciones](03-operaciones.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
