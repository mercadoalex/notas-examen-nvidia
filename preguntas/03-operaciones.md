# Operaciones (22 preguntas)

Preguntas originales de práctica. Respuesta y razón debajo de cada una.

### OPS-01
¿Qué herramienta de NVIDIA monitorea la salud y las métricas de la GPU en un centro de datos?

- A) cuDNN
- B) TensorRT
- C) DCGM
- D) NeMo

**Respuesta: C.** DCGM (Data Center GPU Manager) mide salud, temperatura y uso de las GPUs.

### OPS-02
¿Qué hace el NVIDIA GPU Operator en Kubernetes?

- A) Compra GPUs
- B) Cifra los datos
- C) Reemplaza a kubectl
- D) Instala y gestiona drivers, container toolkit y device plugin de GPU

**Respuesta: D.** Automatiza el software de GPU en cada nodo. También instala DCGM Exporter.

### OPS-03
¿Qué gestor de trabajos es típico en clústeres HPC de IA, sin Kubernetes?

- A) Nginx
- B) Slurm
- C) Ansible Vault
- D) Grafana

**Respuesta: B.** Slurm reparte trabajos por lotes en clústeres HPC.

### OPS-04
Un pod pide una GPU pero queda en Pending. ¿Cuál es la causa más probable?

- A) El device plugin no anuncia `nvidia.com/gpu`, o no hay GPUs libres
- B) Falta un logo
- C) La imagen es muy bonita
- D) El DNS es lento

**Respuesta: A.** Sin device plugin, el nodo no muestra GPUs y el pod no se programa.

### OPS-05
¿Qué plataforma de NVIDIA orquesta y gestiona clústeres DGX para entrenamiento?

- A) GeForce Experience
- B) Omniverse Kit
- C) Base Command
- D) RTX Remix

**Respuesta: C.** Base Command gestiona clústeres DGX para entrenar.

### OPS-06
Un equipo de HPC lanza trabajos de entrenamiento por lotes en un clúster dedicado. Otro equipo sirve modelos como servicios que escalan. ¿Qué orquestador suele convenir a cada uno?

- A) Kubernetes para los lotes y Slurm para los servicios
- B) Slurm para los dos, siempre
- C) Ninguno de los dos
- D) Slurm para los lotes y Kubernetes para los servicios

**Respuesta: D.** Slurm planifica trabajos por lotes. Kubernetes orquesta contenedores y servicios. También pueden usarse juntos.

### OPS-07
Una GPU muestra errores XID. ¿Dónde los ves?

- A) En el BIOS solamente
- B) En los logs del kernel (`dmesg`) y en DCGM
- C) En el navegador
- D) En el archivo `/etc/hosts`

**Respuesta: B.** Un error XID es un mensaje del driver de NVIDIA con un número. Cada número indica un problema.

### OPS-08
El clúster tiene GPUs al 20% de uso y los trabajos esperan datos. ¿Cuál es la causa más probable?

- A) Cuello de botella en almacenamiento o carga de datos
- B) Pocas GPUs
- C) Falta de CUDA
- D) Exceso de VRAM

**Respuesta: A.** Los datos llegan lentos (disco o carga). Se mejora con almacenamiento rápido, más workers, DALI o GPUDirect Storage.

### OPS-09
En Kubernetes, un pod con `nvidia.com/gpu: 1` queda en Pending. Los nodos tienen GPUs y el GPU Operator está instalado. El pod del device plugin está en CrashLoopBackOff. ¿Qué haces?

- A) Reinstalar Kubernetes
- B) Subir el límite de memoria del pod de IA
- C) Revisar los logs del device plugin y el estado del driver en ese nodo
- D) Cambiar la imagen del contenedor de IA

**Respuesta: C.** El problema está en el device plugin o el driver, no en la aplicación.

### OPS-10
DCGM reporta XID 79 en una GPU de un nodo. ¿Qué significa y qué haces?

- A) Error de programa. Reinicias el pod.
- B) La GPU se cayó del bus. Drenas el nodo, revisas el hardware y pides reemplazo si sigue.
- C) Falta de memoria del modelo. Bajas el lote.
- D) Temperatura baja. No haces nada.

**Respuesta: B.** XID 79 es "GPU cayó del bus".

### OPS-11
Un ingeniero quiere saber si un entrenamiento pierde tiempo esperando en la CPU o en la red, y no en la GPU. ¿Qué herramienta usa?

- A) Nsight Systems
- B) TensorRT
- C) MIG
- D) NGC

**Respuesta: A.** Nsight Systems muestra la línea de tiempo de CPU, GPU y red de una aplicación. Nsight Compute analiza un kernel de GPU.

### OPS-12
Quieres graficar métricas de GPU (uso, temperatura, memoria) de todo un clúster Kubernetes en Grafana. ¿Qué combinación usas?

- A) TensorRT + Triton
- B) NCCL + Slurm
- C) cuDNN + DALI
- D) DCGM Exporter + Prometheus

**Respuesta: D.** DCGM Exporter publica las métricas y Prometheus las guarda. En Kubernetes corre como DaemonSet, un pod por nodo con GPU.

### OPS-13
El uso de GPU de un trabajo cae a 0% pero el proceso sigue vivo. ¿Qué miras primero?

- A) Los logs de la app y si espera datos o a otros nodos
- B) El color del panel
- C) El precio de la licencia
- D) Solo la versión de Python

**Respuesta: A.** Si el proceso vive pero no calcula, espera datos o red.

### OPS-14
Una GPU llega a 90 °C y baja su reloj sola. ¿Qué fenómeno es?

- A) MIG
- B) Thermal throttling
- C) Time-slicing
- D) Checkpointing

**Respuesta: B.** La GPU baja el reloj para no sobrecalentarse.

### OPS-15
Un nodo muestra errores ECC no corregibles en la memoria de una GPU. ¿Qué haces?

- A) Lo ignoras
- B) Subes el lote
- C) Drenas el nodo, mueves los trabajos y revisas o reemplazas la GPU
- D) Reinstalas CUDA y sigues

**Respuesta: C.** Un ECC no corregible es un fallo de hardware. Se aísla el nodo.

### OPS-16
Necesitas correr un diagnóstico de salud de las GPUs antes de entregar un nodo a usuarios. ¿Qué usas?

- A) `ls`
- B) `ping`
- C) `docker ps`
- D) `dcgmi diag`

**Respuesta: D.** `dcgmi diag` prueba la salud de la GPU.

### OPS-17
En Slurm, ¿qué comando muestra la cola de trabajos?

- A) `squeue`
- B) `kubectl get pods`
- C) `nvidia-smi mig`
- D) `dcgmi dmon`

**Respuesta: A.** `squeue` lista la cola de Slurm.

### OPS-18
Un entrenamiento largo falla a las 30 horas por un fallo de nodo. Pierdes todo. ¿Qué práctica lo evita?

- A) Más GPUs
- B) FP8
- C) Checkpoints periódicos
- D) Menos usuarios

**Respuesta: C.** Un checkpoint guarda el progreso para reanudar desde ahí.

### OPS-19
¿Qué métrica de GPU indica que está ocupada calculando, y no solo con memoria asignada?

- A) Uso de memoria (MiB)
- B) Utilización de GPU / actividad de los Tensor Cores
- C) Nombre del driver
- D) Número de serie

**Respuesta: B.** La memoria asignada no prueba que la GPU calcule.

### OPS-20
Quieres actualizar el driver de GPU en un nodo Kubernetes sin romper trabajos activos. ¿Qué haces?

- A) Actualizas con los pods corriendo
- B) Apagas todo el clúster
- C) Borras el device plugin
- D) Drenas el nodo, actualizas y lo devuelves al clúster

**Respuesta: D.** Drenar mueve los pods antes del cambio.

### OPS-21
Los usuarios dicen que la inferencia se puso lenta a ciertas horas. ¿Qué datos reúnes?

- A) Latencia por petición, uso de GPU y cola de peticiones en el tiempo
- B) Solo el número de usuarios
- C) El nombre del modelo
- D) Nada, es normal

**Respuesta: A.** Tres señales juntas (latencia, GPU, cola) muestran dónde está el cuello.

### OPS-22
Un programa en Python debe leer la temperatura y el uso de las GPUs. ¿Qué API usa?

- A) cuDNN
- B) NVML (con `pynvml`)
- C) TensorRT
- D) NIM

**Respuesta: B.** NVML (NVIDIA Management Library) es la librería base de gestión. `nvidia-smi` y DCGM se apoyan en ella.
