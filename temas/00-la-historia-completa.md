# La historia completa: de una idea a una IA funcionando

<!-- nav -->
[Inicio](../README.md) · **Historia** · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

Lee esto primero. Los otros documentos son los detalles. Aquí está el hilo que los une.

La idea central cabe en una frase:

> Entrenar una IA necesita muchísimo cálculo. Para dárselo hay que juntar GPUs (Graphics Processing Unit), unirlas con redes rápidas, hacerles llegar los datos sin esperas, compartirlas entre equipos, llevar el modelo a producción y vigilar que todo siga vivo.

Cada concepto del examen es la respuesta a un problema de esa historia. Si entiendes el problema, la respuesta se recuerda sola.

| Área del examen | Qué parte de la historia es |
|---|---|
| Conocimientos de IA (38%) | Capítulos 1, 7 y 8: qué es entrenar, qué es inferir y cómo se aprende |
| Infraestructura (40%) | Capítulos 2 a 6: el hardware, las redes y el centro de datos |
| Operaciones (22%) | Capítulos 6 y 9: compartir el clúster y mantenerlo sano |

---

## El flujo de trabajo de IA en 4 pasos

Todo proyecto de IA pasa por los mismos cuatro pasos. NVIDIA tiene herramientas para cada uno, y el examen pregunta mucho cuál va en qué paso.

| Paso | Qué se hace | Herramientas de NVIDIA |
|---|---|---|
| **1. Preparar los datos** (data processing) | Limpiar, transformar, aumentar y preparar los datos crudos para que sirvan para entrenar | RAPIDS (cuDF para tablas), DALI (imágenes y video), NeMo Curator (texto para LLMs) |
| **2. Entrenar el modelo** (training) | Darle los datos preparados para que aprenda patrones y comportamientos | PyTorch o TensorFlow sobre CUDA, cuDNN y NCCL; NeMo; servidores DGX |
| **3. Optimizar el modelo** (optimization) | Afinar y comprimir el modelo entrenado para que sea más chico y rápido | TensorRT y TensorRT-LLM: cuantización (FP8, INT8, FP4), unir capas, poda (pruning), destilación |
| **4. Inferir y desplegar** (inference / deployment) | Correr el modelo optimizado en producción para predecir sobre datos nuevos | Triton Inference Server, NIM, Kubernetes |

Después del paso 4 viene un paso que no se debe olvidar: **monitorear** (con DCGM para el sistema, y con pruebas de calidad para el modelo). Si los datos reales cambian (deriva de datos), se vuelve al paso 1 y se reentrena. Por eso se habla de un **ciclo**, no de una línea.

| Paso | Qué hardware pesa más |
|---|---|
| Preparar los datos | Almacenamiento rápido, CPU y GPU |
| Entrenar | Muchas GPUs, NVLink, InfiniBand |
| Optimizar | Una GPU |
| Inferir | GPUs en el centro de datos, la nube o el borde (Jetson, DRIVE) |

Los capítulos que siguen recorren estos pasos: el hardware que hace falta (capítulos 1 a 6), cómo entrenar bien (capítulo 7), cómo optimizar y desplegar (capítulo 8) y cómo vigilar (capítulo 9).

---

## El ejemplo que vamos a seguir

Una tienda en línea quiere un **asistente de IA**. Debe responder preguntas de clientes con información de la tienda. Veamos qué necesita, paso a paso.

---

## Capítulo 1. La IA es mucho cálculo, y para eso sirve la GPU

**El problema.** Una red neuronal aprende haciendo millones de multiplicaciones de matrices. Una CPU (Central Processing Unit: el procesador general del computador) las hace de pocas en pocas. Tardaría meses.

**La solución: la GPU.** Tiene miles de núcleos pequeños que hacen muchas multiplicaciones a la vez. Los **Tensor Cores** están hechos justo para matrices.

**¿Cómo se le habla a la GPU?** Con **CUDA (Compute Unified Device Architecture)**, la plataforma de NVIDIA para programarla. Encima de CUDA hay librerías ya listas: **cuDNN** para redes neuronales, **cuBLAS** para matrices y **NCCL (NVIDIA Collective Communications Library: librería para que las GPUs se pasen datos entre ellas)** para que las GPUs se hablen entre sí.

**¿Y dónde entran PyTorch y TensorFlow?** Son **frameworks de aprendizaje automático**: un conjunto de herramientas, librerías y código ya escrito que ayuda a construir, entrenar y probar modelos con facilidad. Casi nadie escribe CUDA a mano. Se escribe Python con un framework, y el framework baja por esta pila hasta la GPU:

| Capa | Qué hace |
|---|---|
| Tu código en Python | `model(x)`, `loss.backward()` |
| PyTorch / TensorFlow / JAX | Framework: arma, entrena y prueba el modelo |
| cuDNN, cuBLAS, NCCL | Librerías de CUDA con operaciones rápidas ya hechas |
| CUDA | Plataforma y runtime que mandan el trabajo a la GPU |
| Driver de NVIDIA | Habla con el hardware |
| GPU (Tensor Cores) | Hace las cuentas |

Las tres librerías trabajan lado a lado:

| Librería | Qué hace |
|---|---|
| cuDNN | Operaciones de aprendizaje profundo: convoluciones (CNN), celdas RNN, atención, normalización |
| cuBLAS | Multiplicación de matrices |
| NCCL | Comunicación entre GPUs (all-reduce) |

Ojo: cuDNN **no optimiza tu modelo**. Es una caja de bloques ya listos y muy rápidos. El framework los usa en vez de escribir su propio código para la GPU. Optimizar el modelo entrenado es otro paso, y lo hace TensorRT.

**Por qué esto le da ventaja a NVIDIA:** los frameworks más usados se construyen y afinan primero sobre esta pila. El mismo código en Python corre en cualquier GPU de NVIDIA, y se acelera con cada versión nueva de las librerías, sin cambiar nada. Los contenedores de **NGC** traen el framework, CUDA y las librerías en versiones ya probadas juntas.

**Para el examen:** si preguntan de dónde saca un framework su velocidad en la GPU, la respuesta son las librerías de CUDA (cuDNN, cuBLAS, NCCL). Si preguntan qué debe ser compatible, la respuesta es el driver con la versión de CUDA.

**Un truco para ir más rápido: usar menos bits.** Un número en FP32 (Floating Point de 32 bits: número con decimales guardado en 32 bits) usa 32 bits. En FP16 (Floating Point de 16 bits: número con decimales guardado en 16 bits) usa 16. En FP8 (Floating Point de 8 bits: número con decimales guardado en 8 bits) usa 8, y en FP4 (Floating Point de 4 bits: número con decimales guardado en 4 bits) usa 4. Menos bits significa menos memoria y más velocidad, con poca pérdida de calidad.

Entrenar y inferir son dos momentos distintos:

| | Entrenar | Inferir |
|---|---|---|
| Qué es | Aprender: ajustar los pesos | Trabajar: usar lo aprendido |
| Cuánto dura | Horas o días | Siempre encendido |
| Qué importa | Terminar rápido | Responder rápido |

**Pero entonces surge otro problema:** el modelo de la tienda es grande. No cabe en una sola GPU.

---

## Capítulo 2. Una GPU no alcanza, así que juntamos varias en un servidor

**Antes de seguir: ¿qué es físicamente una GPU?**

Una GPU es un **chip físico**: un pedazo de silicio, más o menos del tamaño de una galleta, con miles de núcleos. Se vende de dos formas:

| Formato | Qué es |
|---|---|
| Tarjeta | Una placa con el chip y su memoria. Se conecta a la ranura PCIe del servidor. |
| Módulo SXM | El chip y su memoria en un módulo que se atornilla a la placa del servidor (DGX y HGX), con NVLink |

Cada GPU lleva **su propia memoria** pegada al chip. Esa memoria no se comparte con otras GPUs. Lo que no cabe ahí, esa GPU no lo puede usar.

Tres preguntas que suelen surgir:

| Pregunta | Respuesta |
|---|---|
| ¿La GPU siempre es física? | El **chip** siempre es físico. Pero puede **presentarse como varias GPUs más chicas**: MIG la parte por hardware y vGPU la reparte entre máquinas virtuales por software. |
| ¿Puede ser virtual? | Sí, pero una "GPU virtual" es solo **una porción de un chip real**. No existe sin chip. |
| ¿Puede estar distribuida? | Un chip no se reparte entre servidores. Lo que se distribuye es el **trabajo**: varias GPUs, en el mismo servidor o en otros, cooperan. En un rack GB200 NVL72, 72 GPUs funcionan *como si* fueran una sola grande, pero siguen siendo 72 chips unidos por NVLink. |

La regla corta: **la GPU es un chip real. Se puede partir en pedazos (MIG, vGPU) y se pueden juntar muchas para que trabajen en equipo.**

**El problema.** El modelo no cabe en la memoria de una GPU, y una sola GPU sería muy lenta.

**La solución: varias GPUs en un servidor.** NVIDIA vende ese servidor ya armado: el **DGX (línea de servidores de IA de NVIDIA, listos para usar)**, con 8 GPUs. Otras marcas (Dell, HPE) usan la placa de 8 GPUs de NVIDIA, que se llama **HGX (placa de 8 GPUs de NVIDIA que usan otras marcas de servidores)**.

**Cada GPU tiene su propia memoria rápida,** llamada **HBM (High Bandwidth Memory)**. Más HBM y más ancho de banda significa que cabe un modelo más grande y corre más rápido.

**Hay dos formas de repartir el trabajo entre GPUs:**

| Forma | Qué hace | Cuándo |
|---|---|---|
| Data parallelism | Cada GPU tiene el modelo entero y recibe una parte de los datos | El modelo cabe en una GPU |
| Model / pipeline parallelism | Cada GPU tiene unas capas del modelo | El modelo no cabe en una GPU |

**Las GPUs deben hablar entre ellas todo el tiempo.** Después de cada paso, se ponen de acuerdo con una operación llamada all-reduce, que hace **NCCL**.

¿Por qué cable? **PCIe (Peripheral Component Interconnect Express: el camino que une la CPU con la GPU, la red y los discos)** es el camino normal entre la CPU y los dispositivos. Para hablar entre GPUs es lento (unos 64 GB/s en PCIe Gen5). Por eso NVIDIA creó **NVLink (enlace muy rápido entre GPUs)**, que da 900 GB/s en una H100. Para que las 8 GPUs hablen todas con todas a esa velocidad hay un chip, el **NVSwitch (chip que une todas las GPUs de un servidor entre sí)**.

**Pero entonces surge otro problema:** con un servidor no basta. Entrenar un modelo enorme necesita decenas o cientos de servidores.

---

## Capítulo 3. Un servidor no alcanza, así que hacemos un clúster. Ahora importa la red

**El problema.** Cuando hay varios servidores, las GPUs de uno tienen que hablar con las de otro. Si esa red es lenta, las GPUs se quedan esperando. Escalar de 1 a 8 nodos y no ganar velocidad casi siempre es culpa de la red entre nodos.

**La solución: RDMA (Remote Direct Memory Access).** Es una forma de que un servidor lea la memoria de otro sin pasar por la CPU de ninguno. Es más rápido y deja libre a la CPU.

**Dos redes que usan RDMA:**

| | InfiniBand (red de alto rendimiento y baja latencia para clústeres) | RoCE (RDMA over Converged Ethernet: RDMA sobre una red Ethernet) |
|---|---|---|
| Qué es | Red propia de alto rendimiento | RDMA sobre Ethernet |
| Pérdida de paquetes | No pierde, de fábrica | Hay que configurar la red para que no pierda |
| Cuándo | Entrenamiento grande | Si ya tienes Ethernet |

**RoCE necesita una red sin pérdida.** Dos mecanismos lo logran:
- **ECN (Explicit Congestion Notification: aviso de que hay congestión)** avisa que hay congestión, antes de que se llene. El emisor baja la velocidad.
- **PFC (Priority Flow Control: pausa el tráfico de una prioridad cuando se llena)** pausa el tráfico de una prioridad cuando el buffer se llena. Es la red de seguridad.

NVIDIA también ofrece **Spectrum-X**, que es Ethernet ya afinado para IA.

**Ojo: un clúster tiene varias redes, no una.** Está la red de cómputo (entre GPUs de distintos servidores), la de almacenamiento, la de entrada para los usuarios, la de gestión y la fuera de banda para el BMC. Ethernet está en casi todas. La decisión entre InfiniBand y Ethernet con RoCE es sobre todo para la red de cómputo. Detalles en `02-redes-y-datos.md`.

**Piezas de InfiniBand que debes conocer:**
- **ConnectX**: la tarjeta de red del servidor.
- **Quantum**: los switches.
- **Subnet Manager** (y **UFM (Unified Fabric Manager: gestiona la red InfiniBand)** para gestionar): reparte rutas. Sin él, la red no arranca. El más común es **OpenSM**, gratuito y de código abierto. Da una dirección (LID) a cada puerto, calcula las rutas y las escribe en los switches. Sin él, los puertos se quedan en `Initializing`. Detalles en `02-redes-y-datos.md`.
- **SHARP (Scalable Hierarchical Aggregation and Reduction Protocol)**: el switch mismo suma datos, y el all-reduce va más rápido.
- Velocidades: EDR 100 Gb/s, HDR 200 Gb/s, NDR 400 Gb/s.

Un clúster grande y probado, con diseño de NVIDIA, se llama **DGX SuperPOD (clúster grande de servidores DGX con diseño probado por NVIDIA)**. Tiene una red para el cómputo y **otra aparte para el almacenamiento**, para que los datos no estorben el tráfico entre GPUs.

**Pero entonces surge otro problema:** las GPUs ya se hablan rápido, pero ¿cómo les llegan los datos?

---

## Capítulo 4. Las GPUs necesitan datos sin esperar

**El problema.** Si la GPU está al 20% de uso y los trabajos esperan, el cuello de botella son los datos. La GPU espera mientras la CPU copia cosas de un lado a otro.

**La solución: que el dato no pase por la CPU.** Eso es **GPUDirect**:

| Tecnología | El dato va de... a... |
|---|---|
| GPUDirect RDMA | la tarjeta de red a la GPU (de otro servidor) |
| GPUDirect Storage | el disco a la GPU |
| GPUDirect P2P (Peer-to-Peer: de GPU a GPU directo) | una GPU a otra, en el mismo servidor |

Todo eso, junto con NCCL y SHARP, forma **Magnum IO**: las tecnologías de NVIDIA para mover datos rápido.

**Otras piezas que ayudan:**
- **DALI (Data Loading Library: carga y prepara los datos en la GPU)** carga y prepara las imágenes en la GPU, no en la CPU.
- Un **sistema de archivos paralelo** (Lustre, GPFS) deja que cientos de nodos lean el mismo dataset.

**¿Y quién se ocupa de la red, la seguridad y el almacenamiento?** Si lo hace la CPU, le quita tiempo a las aplicaciones. Para eso existe la **DPU (Data Processing Unit)**, un chip con sus propios núcleos que se encarga de esas tareas. La de NVIDIA se llama **BlueField** y se programa con **DOCA (Data Center Infrastructure on a Chip Architecture)**. Además separa la infraestructura del código del cliente, lo que ayuda a la seguridad.

**Una novedad: Grace (CPU de NVIDIA basada en Arm).** Es una CPU de NVIDIA basada en **Arm**. Se une a la GPU con **NVLink-C2C** y comparten memoria coherente. Así la GPU usa la memoria de la CPU casi como la suya. **GH200** es Grace más Hopper. **GB200** es Grace más 2 GPUs Blackwell, y el rack **GB200 NVL72** junta 36 Grace y 72 GPUs como una sola GPU grande.

Un detalle práctico: como Grace es Arm, los contenedores deben estar hechos para Arm (aarch64). Uno hecho para x86 no corre.

**Pero entonces surge otro problema:** todo esto vive en un centro de datos real, con cables, calor y electricidad.

---

## Capítulo 5. El mundo físico: energía, calor y administración remota

**El problema.** Un DGX consume mucha energía y produce mucho calor. Un rack GB200 NVL72 necesita **enfriamiento líquido**. Antes de comprar hay que revisar la potencia por rack, el enfriamiento y la red.

**Palabras útiles:**
- **TDP (Thermal Design Power)**: el calor y la potencia máximos de un chip.
- **PUE (Power Usage Effectiveness)**: energía total del centro de datos dividida entre la que usan los equipos. Mientras más cerca de 1, mejor.

**¿Cómo administras servidores lejanos que no responden?** Con el **BMC (Baseboard Management Controller)**, un chip de gestión con su propia conexión que funciona aunque el sistema operativo esté caído. Se conecta a una **red fuera de banda**, una red aparte, solo para administrar. Así puedes encender, apagar y ver sensores aunque la red de datos falle.

**Pero entonces surge otro problema:** el clúster es caro. Muchos equipos querrán usarlo.

---

## Capítulo 6. Compartir el clúster: partir las GPUs y organizar los trabajos

**Primero, ¿cómo se reparte una GPU entre varios usuarios?**

| Opción | Cómo | Aislamiento |
|---|---|---|
| **MIG (Multi-Instance GPU: parte una GPU en instancias aisladas)** | La GPU se parte por hardware, hasta en 7 partes (A100) | Muy alto |
| **vGPU (virtual GPU: reparte una GPU entre máquinas virtuales)** | Software en el hipervisor reparte la GPU entre máquinas virtuales. Pide licencia. | Alto |
| **Time-slicing** | Turnos de uso | Bajo |
| **Passthrough** | Una GPU entera para una sola VM (Virtual Machine: máquina virtual) | Total, sin compartir |

Regla fácil: **MIG es hardware y contenedores. vGPU es software y máquinas virtuales.**

**Segundo, ¿cómo se empaqueta el software?** En **contenedores**: un paquete con la aplicación y sus dependencias. **NGC (NVIDIA GPU Cloud: catálogo de contenedores y modelos de NVIDIA)** es el catálogo de NVIDIA con contenedores y modelos listos. El **Container Toolkit** permite que un contenedor use las GPUs del servidor.

**Tercero, ¿quién decide qué trabajo corre dónde?** Un **planificador**. Hay dos grandes:

| | Slurm (planificador que reparte trabajos por lotes en un clúster) | Kubernetes (sistema que organiza y reparte contenedores en muchos servidores) |
|---|---|---|
| Para | Trabajos por lotes de HPC (High Performance Computing: cómputo de alto rendimiento) | Servicios y contenedores |
| Ejemplo | Entrenar un modelo grande en un clúster dedicado | Servir un modelo que escala |

Pueden usarse juntos. Para el examen, Slurm y Kubernetes salieron en una sola pregunta.

**En Kubernetes con GPU hace falta:**
- El **GPU Operator**: instala driver, container toolkit y device plugin en cada nodo.
- El **device plugin**: anuncia el recurso `nvidia.com/gpu`. Sin él, el pod queda en Pending.
- Para pedir GPUs: `resources.limits: nvidia.com/gpu: 2`.
- **Taints y tolerations**: dejan los nodos con GPU solo para los pods de IA.
- **ResourceQuota** o colas como **Kueue**: evitan que un equipo se quede con todas las GPUs.

**¿Y quién arma y cuida todo el clúster?** **Base Command Manager (BCM)**, antes Bright Cluster Manager. Instala el sistema operativo en cada nodo, los mantiene iguales, monta Slurm o Kubernetes, y vigila la salud y el uso. Se maneja con una interfaz web (Base View) o con la línea de comandos (`cmsh`). Tiene una licencia gratuita de hasta 8 aceleradores por sistema; el soporte viene con NVIDIA AI Enterprise. No lo confundas con **Base Command Platform**, un servicio alojado por NVIDIA para mandar trabajos de entrenamiento. Los detalles están en `04-operaciones-y-monitoreo.md`.

**Pero entonces surge otro problema:** ya tenemos dónde entrenar. ¿Cómo se entrena bien?

---

## Capítulo 7. Entrenar bien: que el modelo aprenda, no que memorice

**El ciclo de vida de un proyecto de IA:**

recolectar y preparar datos → entrenar → evaluar → desplegar → monitorear → reentrenar

**Los datos se dividen en tres partes:**

| Conjunto | Para qué |
|---|---|
| Entrenamiento (~70%) | El modelo aprende |
| Validación (~15%) | Vigilas mientras entrena y ajustas decisiones |
| Prueba (~15%) | La nota final, una sola vez |

**¿Cómo aprende el modelo, por dentro?** Con el **gradiente**. Es la pendiente del error: le dice a cada peso hacia dónde moverse, y cuánto, para que el error baje. Entrenar es dar millones de pasitos cuesta abajo (descenso del gradiente). El largo de cada paso es la **tasa de aprendizaje**: si es muy grande, el error rebota sin bajar; si es muy chica, aprende lentísimo. En data parallelism, el all-reduce promedia los gradientes de todas las GPUs. La explicación completa, con un ejemplo con números, está en `05-fundamentos-de-ia.md`.

**El gran peligro es memorizar (overfitting).** Se ve así:

| Caso | Error en entrenamiento | Error en validación |
|---|---|---|
| Overfitting | Bajo | Alto |
| Underfitting | Alto | Alto |
| Bien ajustado | Bajo | Bajo |

La solución es **regularizar**: dropout, parar a tiempo (early stopping), más datos. Si la validación empieza a subir, es hora de parar.

**Un entrenamiento largo puede fallar a las 30 horas.** Para no perderlo todo se guardan **checkpoints**.

**¿Y si no quieres entrenar desde cero?** Hay atajos:

| Técnica | Qué hace |
|---|---|
| Transfer learning | Parte de un modelo ya entrenado |
| Fine-tuning (ajuste fino) | Sigue entrenando ese modelo con tus datos |
| RAG (Retrieval-Augmented Generation: buscar documentos y luego responder con ellos) | No reentrena. Busca documentos en el momento y se los da al modelo. Usa **embeddings** y una base vectorial. |

Para nuestra tienda, RAG es ideal: los productos cambian cada día y el asistente debe usar datos al día. RAG también reduce las **alucinaciones** (respuestas inventadas).

**Tipos de aprendizaje:** supervisado (con etiquetas), no supervisado (sin etiquetas) y por refuerzo (con premios).

**Pero entonces surge otro problema:** el modelo ya está entrenado, hay que llevarlo a los clientes.

---

## Capítulo 8. Llevar el modelo a producción: inferencia

**La cadena de la inferencia:**

| Paso | Qué hace | Herramienta |
|---|---|---|
| 1. Optimizar | Hace el modelo más rápido y chico | **TensorRT (herramienta que optimiza modelos para que corran más rápido en la GPU)**, con FP8 o INT8 (Integer de 8 bits: número entero guardado en 8 bits) |
| 2. Servir | Recibe peticiones y las reparte | **Triton (Triton Inference Server: servidor que sirve modelos en producción) Inference Server** o **NIM (NVIDIA Inference Microservices: un modelo listo para usar dentro de un contenedor)** |
| 3. Desplegar y escalar | Crea réplicas cuando hay más usuarios | Deployment y **HPA (Horizontal Pod Autoscaler: crea más réplicas cuando sube la carga)** |
| 4. Abrir la puerta | Recibe a los usuarios | Service, Ingress y balanceador |

**Triton** sirve varios modelos de distintos formatos. Con **dynamic batching** junta peticiones pequeñas en un lote y sube el rendimiento sin pasar el límite de latencia. **NIM** es un modelo ya optimizado dentro de un contenedor.

**CUDA y Triton no compiten.** CUDA está abajo, cerca de la GPU. Triton está arriba, cerca de los usuarios. La cadena es: usuario, Triton, modelo, CUDA, GPU.

**¿Nube o borde?** Si la decisión debe tomarse en milisegundos, o no hay internet, o los datos no pueden salir del sitio, se corre **en el borde**, cerca de donde nacen los datos. Se suele entrenar en la nube y inferir en el borde.

| Dónde | Producto |
|---|---|
| Robots y borde | Jetson, IGX |
| Dentro del coche | DRIVE Orin y Thor |
| Entrenar el modelo del coche | DGX |
| Simular | Omniverse y DRIVE Sim |

**NVIDIA tiene productos por industria.** Aprende el par industria y producto:

| Industria | Producto |
|---|---|
| Salud | Clara |
| Voz | Riva |
| Recomendaciones | Merlin |
| Video | Metropolis |
| Robots | Isaac |
| 3D y gemelos digitales | Omniverse |
| Ciberseguridad | Morpheus |
| IA generativa | NeMo (y NeMo Guardrails para poner reglas) |

**Pero entonces surge el último problema:** ya está en producción. Ahora hay que mantenerlo vivo.

---

## Capítulo 9. Mantenerlo vivo: monitorear y arreglar

Hay **dos cosas que vigilar**:

| Lado | Qué vigilas | Herramientas |
|---|---|---|
| El sistema | GPU, red, memoria, errores, latencia | nvidia-smi, DCGM (Data Center GPU Manager), Prometheus (sistema que guarda métricas), Grafana (herramienta que dibuja gráficas), Nsight |
| El modelo | Si sus respuestas siguen siendo buenas (deriva de datos) | Pruebas con datos nuevos |

**Herramientas del sistema, de la más chica a la más grande:**

| Herramienta | Qué hace |
|---|---|
| `nvidia-smi` | Estado rápido de la GPU en un servidor |
| **NVML (NVIDIA Management Library: librería para consultar y gestionar GPUs)** | La librería de gestión en la que se apoyan las otras |
| **DCGM** | Salud y métricas de todo el clúster |
| **DCGM Exporter** | Publica las métricas para Prometheus |
| **Prometheus y Grafana** | Guardan y dibujan las gráficas |
| **Nsight Systems** | Responde "¿por qué va lento mi programa?" |
| **UFM** y **NetQ** | Vigilan la red |

**Problemas típicos y qué pensar:**

| Síntoma | Causa probable | Qué haces |
|---|---|---|
| GPU al 20% | Los datos llegan lento | Almacenamiento rápido, DALI, GPUDirect Storage |
| Error **XID (código de error que el driver de NVIDIA escribe cuando la GPU falla) 79** | La GPU se cayó del bus | Drenas el nodo y revisas el hardware |
| Errores **ECC (Error-Correcting Code: corrige errores de la memoria)** sin corregir | Falla de memoria | Drenas el nodo y cambias la GPU |
| GPU a 90 °C baja el reloj | **Thermal throttling** | Revisas el enfriamiento |
| Pod en Pending | El device plugin no anuncia la GPU | Revisas sus logs y el driver |
| Enlace a menor velocidad | Cable, transceptor o negociación | Revisas lo físico |
| RoCE pierde paquetes | La red no es sin pérdida | Configuras PFC y ECN |
| Escala mal entre nodos | La red entre nodos | Revisas InfiniBand y NCCL |
| Inferencia lenta en horas pico | Poca capacidad | Más réplicas, dynamic batching |
| Contenedor falla con driver viejo | El driver no cumple con la versión de CUDA | Actualizas el driver |

**Actualizar un driver sin romper trabajos:** drenar el nodo, actualizar y devolverlo al clúster.

---

## Cómo pensar una pregunta del examen

Hazte tres preguntas, en este orden:

1. **¿De qué momento habla?** ¿Entrenar o inferir?
2. **¿Dónde está el problema?** ¿Dentro de la GPU, entre GPUs de un servidor, entre servidores, o entre los datos y la GPU?
3. **¿Es hardware, red, software u operación?**

| Si el problema está... | Piensa en... |
|---|---|
| Entre GPUs, mismo servidor | NVLink y NVSwitch |
| Entre servidores | InfiniBand, RoCE, RDMA |
| Entre disco o red y la GPU | GPUDirect, DALI, almacenamiento paralelo |
| En la CPU saturada por la red | DPU BlueField |
| En compartir la GPU | MIG, vGPU, time-slicing, passthrough |
| En quién corre qué | Slurm o Kubernetes, GPU Operator |
| En entrenar bien | Regularización, validación, checkpoints |
| En servir el modelo | TensorRT, Triton, NIM, HPA |
| En vigilar | DCGM, Prometheus, Grafana, Nsight |

Si recuerdas este hilo, no necesitas memorizar cada pieza por separado: sabes por qué existe y dónde cae.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)
- [Kubernetes: documentación](https://kubernetes.io/docs/home/)
- [Slurm Workload Manager: visión general](https://slurm.schedmd.com/overview.html)
- [NVIDIA DCGM: documentación](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Siguiente:** [Resumen](07-resumen-una-pagina.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
