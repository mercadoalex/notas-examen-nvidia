# Operaciones (49 preguntas)

<!-- nav -->
[Inicio](../README.md) · [Historia](../temas/00-la-historia-completa.md) · [Resumen](../temas/07-resumen-una-pagina.md) · [Infraestructura](../temas/01-infraestructura.md) · [Redes y datos](../temas/02-redes-y-datos.md) · [Software](../temas/03-software-nvidia.md) · [Operaciones](../temas/04-operaciones-y-monitoreo.md) · [IA](../temas/05-fundamentos-de-ia.md) · [Siglas](../temas/06-siglas.md) · [Preguntas: infraestructura](01-infraestructura.md) · [Preguntas: IA](02-conocimientos-de-ia.md) · **Preguntas: operaciones** · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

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

## Preguntas nuevas

### OPS-23
¿Qué permite el NVIDIA Container Toolkit?

- A) Dividir la GPU en instancias
- B) Cifrar imágenes
- C) Que los contenedores usen las GPUs del servidor
- D) Servir modelos

**Respuesta: C.** El toolkit conecta el contenedor con el driver y las GPUs del nodo. El GPU Operator lo instala en Kubernetes.

### OPS-24
¿Qué es un contenedor?

- A) Una máquina virtual completa con su propio kernel
- B) Un tipo de GPU
- C) Un disco
- D) Un paquete con la aplicación y sus dependencias que comparte el kernel del servidor

**Respuesta: D.** Es más liviano que una máquina virtual y arranca rápido. Docker es la herramienta más conocida.

### OPS-25
Un clúster compartido tiene trabajos largos y cortos esperando. ¿Qué hace un planificador de trabajos (job scheduler) como Slurm?

- A) Asigna recursos y ordena los trabajos según prioridad y disponibilidad
- B) Cifra los datos
- C) Entrena los modelos
- D) Mide la temperatura

**Respuesta: A.** Evita que los trabajos choquen y aprovecha mejor las GPUs.

### OPS-26
En Kubernetes, ¿cómo pide un pod 2 GPUs?

- A) En el nombre del pod
- B) Con `resources.limits: nvidia.com/gpu: 2`
- C) Con `nvidia-smi`
- D) Con un Ingress

**Respuesta: B.** El device plugin anuncia el recurso `nvidia.com/gpu` y el pod lo pide en sus límites.

### OPS-27
Quieres que solo los pods de IA corran en los nodos con GPU y que otros pods no los ocupen. ¿Qué usas?

- A) Ingress
- B) Time-slicing
- C) HPA
- D) Taints en los nodos y tolerations en los pods de IA

**Respuesta: D.** El taint repele a los pods que no lo toleran. Solo los pods con la toleration entran al nodo con GPU.

### OPS-28
¿Cuál es una causa común de baja utilización de GPU?

- A) Demasiada VRAM libre
- B) Usar NVLink
- C) Un pipeline de datos lento o un lote muy pequeño
- D) Usar TensorRT

**Respuesta: C.** La GPU espera datos o recibe trabajo en porciones demasiado pequeñas.

### OPS-29
¿Qué comando muestra las instancias de GPU de MIG?

- A) `nvidia-smi mig -lgi`
- B) `squeue`
- C) `dcgmi diag`
- D) `kubectl logs`

**Respuesta: A.** `-lgi` lista las instancias de GPU (GPU instances).

### OPS-30
¿Qué hace `dcgmi dmon`?

- A) Reinicia la GPU
- B) Muestra métricas de la GPU en vivo, como uso y temperatura
- C) Instala el driver
- D) Divide la GPU

**Respuesta: B.** `dcgmi dmon` es el monitor en vivo. `dcgmi diag` es el diagnóstico de salud.

### OPS-31
¿Qué hace el modo de persistencia (`nvidia-smi -pm 1`)?

- A) Apaga la GPU
- B) Activa MIG
- C) Mantiene el driver cargado y reduce el tiempo de arranque de cada trabajo
- D) Cifra la memoria

**Respuesta: C.** Sin persistencia, el driver se descarga cuando no hay procesos y cada trabajo paga el costo de cargarlo.

### OPS-32
Un contenedor con una versión nueva de CUDA falla en un nodo con un driver muy viejo. ¿Qué haces?

- A) Instalar más RAM
- B) Cambiar la GPU
- C) Subir el lote
- D) Actualizar el driver del nodo a una versión compatible con esa CUDA

**Respuesta: D.** El driver debe ser igual o más nuevo que lo que pide la versión de CUDA.

## Preguntas de los simulacros del chat

Preguntas de las rondas hechas en el chat antes del examen (ver `simulacro/resultados-chat.md`).

### OPS-33
Un nodo muestra errores XID repetidos y trabajos que fallan. ¿Qué haces antes de devolverlo al clúster?

- A) Reiniciar los pods y seguir
- B) Subir el tamaño del lote
- C) Drenarlo, correr `dcgmi diag`, revisar los logs y reemplazar la GPU si falla
- D) Cambiar la versión de Python

**Respuesta: C.** Primero se aísla el nodo y se diagnostica el hardware.

### OPS-34
Varios equipos comparten un clúster Kubernetes con GPUs y uno acapara todas. ¿Qué usas para limitarlo?

- A) ResourceQuota por namespace sobre `nvidia.com/gpu`, y colas como Kueue
- B) Más RAM
- C) Un Ingress
- D) NVSwitch

**Respuesta: A.** ResourceQuota pone un tope de GPUs por equipo. Kueue ordena los trabajos.

### OPS-35
Un trabajo de Slurm queda en PENDING durante horas, aunque hay GPUs libres en otra partición. ¿Qué revisas?

- A) La temperatura de la sala
- B) El tema de Jupyter
- C) La versión de Python
- D) La razón en `squeue`, la partición, los límites y los recursos que pide el script

**Respuesta: D.** `squeue` muestra por qué espera el trabajo.

### OPS-36
La latencia de inferencia sube en horas pico y las GPUs están al 100%. ¿Qué haces?

- A) Escalar réplicas (HPA) o agregar GPUs, y usar dynamic batching
- B) Bajar el tamaño del modelo a la mitad sin probar
- C) Reiniciar los nodos cada hora
- D) Quitar el monitoreo

**Respuesta: A.** Falta capacidad: más réplicas o más GPUs.

### OPS-37
Una empresa quiere que una sola A100 sirva a 3 equipos con contenedores en Kubernetes. Cada equipo necesita memoria garantizada que nadie le quite. ¿Qué configura?

- A) MIG
- B) Time-slicing
- C) vGPU con licencia
- D) Passthrough

**Respuesta: A.** MIG da memoria y cálculo propios por hardware, para contenedores.

### OPS-38
Tras actualizar el driver en un nodo, los pods con GPU fallan. Los nodos con el driver anterior funcionan. ¿Qué haces primero?

- A) Drenar el nodo, revisar la compatibilidad del driver con CUDA y el GPU Operator, y volver a la versión anterior si hace falta
- B) Reinstalar todo el clúster
- C) Subir la memoria de los pods
- D) Apagar el monitoreo

**Respuesta: A.** El cambio fue el driver, así que se aísla el nodo y se revisa la compatibilidad.

### OPS-39
Quieres alertas cuando la temperatura de una GPU pase de 85 °C en cualquier nodo del clúster. ¿Qué combinación usas?

- A) TensorRT y Triton
- B) NCCL y Slurm
- C) DCGM Exporter, Prometheus con reglas de alerta, y Grafana
- D) cuDNN y DALI

**Respuesta: C.** DCGM Exporter publica la temperatura y Prometheus dispara la alerta.

### OPS-40
Un contenedor nuevo de PyTorch hecho para CUDA 12.4 falla al arrancar con "CUDA driver version is insufficient for CUDA runtime version". Las GPUs se ven sanas en `nvidia-smi`. ¿Qué haces?

- A) Reescribir el modelo en TensorFlow
- B) Bajar el tamaño del lote
- C) Actualizar el driver del nodo a una versión que soporte CUDA 12.4
- D) Activar MIG

**Respuesta: C.** El driver debe ser igual o más nuevo que lo que pide la versión de CUDA.

### OPS-41
Un hospital usa VMware y quiere dar GPU a 30 máquinas virtuales de médicos que ven imágenes 3D. Tiene GPUs L4. ¿Qué tecnología usa?

- A) MIG
- B) NVLink
- C) vGPU
- D) SHARP

**Respuesta: C.** Máquinas virtuales piden vGPU, y la L4 no tiene MIG.

### OPS-42
Un equipo necesita instalar el sistema operativo en 200 servidores nuevos, mantenerlos con la misma configuración, montar Slurm y ver su salud desde una consola web. ¿Qué herramienta de NVIDIA usa?

- A) Base Command Manager (BCM)
- B) TensorRT
- C) NIM
- D) Riva

**Respuesta: A.** BCM aprovisiona, configura, monta el planificador y monitorea. Su consola web es Base View.

### OPS-43
Un nodo con 8 A100 tiene la GPU 3 con errores ECC no corregibles. ¿Qué haces?

- A) Subir el tamaño del lote
- B) Activar MIG en esa GPU
- C) Ignorarlo si los trabajos siguen corriendo
- D) Drenar el nodo, mover los trabajos y revisar o reemplazar esa GPU

**Respuesta: D.** Un ECC no corregible es falla de hardware.

### OPS-44
Un administrador quiere ver el uso, la temperatura y los errores de las GPUs de todo el clúster, con alertas. ¿Qué herramienta es la base?

- A) TensorRT
- B) NIM
- C) cuDNN
- D) DCGM

**Respuesta: D.** DCGM vigila la salud y las métricas de las GPUs en el clúster.

### OPS-45
Un equipo de investigación lanza trabajos de entrenamiento por lotes en un clúster HPC dedicado, y quiere ponerlos en cola. ¿Qué usa?

- A) Slurm
- B) Ingress
- C) Riva
- D) TensorRT

**Respuesta: A.** Slurm planifica trabajos por lotes en HPC.

### OPS-46
Una empresa tiene muchas máquinas virtuales de diseño 3D, y cada una necesita una parte de una GPU. ¿Qué tecnología usa?

- A) NVLink
- B) vGPU
- C) SHARP
- D) InfiniBand

**Respuesta: B.** Máquinas virtuales que comparten una GPU piden vGPU.

### OPS-47
En Kubernetes, ¿qué componente anuncia a cada nodo cuántas GPUs tiene, como el recurso `nvidia.com/gpu`?

- A) El device plugin de NVIDIA
- B) Ingress
- C) HPA
- D) El Service

**Respuesta: A.** El device plugin anuncia las GPUs. HPA crea réplicas cuando sube la carga, no anuncia GPUs.

### OPS-48
¿Para qué sirve NVIDIA Run:ai?

- A) Para optimizar modelos a INT8
- B) Para reconocer voz
- C) Para orquestar y repartir las GPUs entre equipos y trabajos de IA en Kubernetes
- D) Para medir la temperatura de la sala

**Respuesta: C.** Run:ai gestiona colas, cuotas y reparto de GPUs sobre Kubernetes.

### OPS-49
Una empresa quiere usar vGPU para dar GPU a sus máquinas virtuales. ¿Qué debe tener en cuenta?

- A) Que vGPU funciona sin hipervisor
- B) Que vGPU parte la GPU por hardware
- C) Que vGPU no necesita driver
- D) Que necesita un hipervisor compatible y una licencia de NVIDIA

**Respuesta: D.** vGPU es software en el hipervisor y requiere licencia. El que parte la GPU por hardware es MIG.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA DCGM: documentación](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)
- [NVIDIA GPU Operator: documentación](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)
- [Kubernetes: documentación](https://kubernetes.io/docs/home/)
- [Slurm Workload Manager: visión general](https://slurm.schedmd.com/overview.html)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Preguntas: IA](02-conocimientos-de-ia.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
