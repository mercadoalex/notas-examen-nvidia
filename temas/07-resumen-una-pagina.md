# Resumen de una página (para repasar antes del examen)

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · **Resumen** · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

Pesos del examen (confirmar en la página oficial): Conocimientos de IA 38%, Infraestructura 40%, Operaciones 22%.

## Flujo de trabajo de IA

| 1. Preparar datos | 2. Entrenar | 3. Optimizar | 4. Inferir y desplegar |
|---|---|---|---|
| RAPIDS, DALI, NeMo Curator | PyTorch, CUDA, NCCL, NeMo, DGX | TensorRT, TensorRT-LLM, cuantización | Triton, NIM, Kubernetes |

Después: monitorear (DCGM) y reentrenar si hay deriva de datos.

## El hilo en una línea

Una IA necesita mucho cálculo (GPU). Se juntan GPUs en un servidor (NVLink), servidores en un clúster (InfiniBand (red de alto rendimiento y baja latencia para clústeres) o RoCE (RDMA over Converged Ethernet: RDMA sobre una red Ethernet)), se les da datos sin esperas (GPUDirect), se comparte el clúster (MIG (Multi-Instance GPU), Slurm (planificador que reparte trabajos por lotes en un clúster), Kubernetes (sistema que organiza y reparte contenedores en muchos servidores)), se entrena bien, se sirve el modelo (TensorRT (herramienta que optimiza modelos para que corran más rápido en la GPU), Triton (Triton Inference Server: servidor que sirve modelos en producción)) y se vigila (DCGM).

## Enlaces: qué conecta qué

| Dónde | Enlace | Velocidad |
|---|---|---|
| Grace (CPU de NVIDIA basada en Arm) con GPU (mismo chip) | NVLink-C2C | 900 GB/s |
| GPU con GPU (mismo servidor) | NVLink + NVSwitch (chip que une todas las GPUs de un servidor entre sí) | 900 GB/s (H100), 1.8 TB/s (B200) |
| CPU (Central Processing Unit: el procesador general del computador) con dispositivos | PCIe (Peripheral Component Interconnect Express: el camino que une la CPU con la GPU, la red y los discos) Gen5 x16 | ~64 GB/s |
| Servidor con servidor | InfiniBand o RoCE | NDR 400 Gb/s |

## Redes

- **RDMA (Remote Direct Memory Access)**: leer la memoria remota sin CPU.
- **InfiniBand**: sin pérdida de fábrica. Necesita **Subnet Manager**. EDR 100, HDR 200, NDR 400 Gb/s.
- **RoCE**: RDMA sobre Ethernet. Necesita **PFC (Priority Flow Control: pausa el tráfico de una prioridad cuando se llena)** (pausa) y **ECN (Explicit Congestion Notification: aviso de que hay congestión)** (aviso de congestión).
- **SuperPOD (clúster grande de servidores DGX con diseño probado por NVIDIA)**: red de cómputo y red de almacenamiento separadas.

## GPUDirect

| Tipo | Va de... a... | Se activa con |
|---|---|---|
| RDMA | red a GPU | `nvidia-peermem` |
| Storage | disco a GPU | `nvidia-fs` y cuFile |
| P2P (Peer-to-Peer: de GPU a GPU directo) | GPU a GPU | casi solo |

## Hardware

- **DGX (línea de servidores de IA de NVIDIA, listos para usar)** (servidor NVIDIA, 8 GPUs). **HGX (placa de 8 GPUs de NVIDIA que usan otras marcas de servidores)** (la placa, para Dell y HPE). **SuperPOD** (clúster de DGX).
- **A100** (Ampere), **H100** (Hopper), **B200** (Blackwell, con FP4 (Floating Point de 4 bits: número con decimales guardado en 4 bits)).
- **Grace**: CPU Arm. **GH200** = Grace + H100. **GB200 NVL72** = 36 Grace + 72 GPUs, enfriado por líquido. Contenedores x86 no corren: usa aarch64.
- **DPU (Data Processing Unit: chip que se encarga de la red, la seguridad y el almacenamiento) BlueField** (programa con **DOCA (Data Center Infrastructure on a Chip Architecture: el software para programar la DPU)**): red, seguridad y almacenamiento fuera de la CPU.
- **HBM (High Bandwidth Memory)**: memoria pegada a la GPU. **BMC (Baseboard Management Controller)**: gestión remota por red fuera de banda.
- Antes de comprar: potencia, enfriamiento y red. **PUE (Power Usage Effectiveness: energía total del centro de datos entre la que usan los equipos)** cerca de 1 es mejor.

## Compartir la GPU

| Opción | Dato |
|---|---|
| MIG | Hardware, hasta 7 (A100), contenedores, sin licencia |
| vGPU (virtual GPU: reparte una GPU entre máquinas virtuales) | Software, máquinas virtuales, con licencia |
| Time-slicing | Turnos, sin aislamiento |
| Passthrough | Una GPU entera para una VM (Virtual Machine: máquina virtual) |

## Slurm vs Kubernetes

Slurm: trabajos por lotes (HPC), `squeue`. Kubernetes: servicios. **GPU Operator** instala driver, toolkit y device plugin. Sin device plugin, el pod queda en Pending. Pide GPU con `nvidia.com/gpu`. Taints reservan nodos. ResourceQuota o Kueue limitan equipos.

## Monitoreo

| Herramienta | Para qué |
|---|---|
| `nvidia-smi` | Un nodo, rápido |
| NVML (NVIDIA Management Library: librería para consultar y gestionar GPUs) | API base |
| DCGM, `dcgmi diag`, `dcgmi dmon` | Clúster: salud y métricas |
| DCGM Exporter + Prometheus (sistema que guarda métricas) + Grafana (herramienta que dibuja gráficas) | Gráficas |
| Nsight Systems | Por qué va lento mi programa |
| UFM (Unified Fabric Manager), NetQ | Red |

## Síntoma y respuesta

| Síntoma | Respuesta |
|---|---|
| GPU al 20%, trabajos esperan | Datos lentos: DALI (Data Loading Library), GPUDirect Storage |
| XID (código de error que el driver de NVIDIA escribe cuando la GPU falla) 79 | GPU cayó del bus: drenar y revisar |
| ECC (Error-Correcting Code: corrige errores de la memoria) sin corregir | Drenar y cambiar la GPU |
| 90 °C y baja el reloj | Thermal throttling |
| Enlace a menos velocidad | Cable, transceptor, negociación |
| RoCE pierde paquetes | PFC y ECN |
| Escala mal entre nodos | InfiniBand y NCCL (NVIDIA Collective Communications Library: librería para que las GPUs se pasen datos entre ellas) |
| Inferencia lenta en pico | Más réplicas (HPA), dynamic batching |
| Driver viejo con CUDA (Compute Unified Device Architecture: la plataforma de NVIDIA para programar GPUs) nueva | Actualizar el driver |

## Software

- **CUDA** (base) y librerías: cuDNN, cuBLAS, **NCCL**, DALI. **TensorRT** optimiza (FP8 (Floating Point de 8 bits: número con decimales guardado en 8 bits)/INT8). **Triton** sirve (dynamic batching). **NIM (NVIDIA Inference Microservices: un modelo listo para usar dentro de un contenedor)** es un modelo en contenedor. **NGC (NVIDIA GPU Cloud: catálogo de contenedores y modelos de NVIDIA)** es el catálogo. **NeMo** es IA generativa; **Guardrails** pone reglas.

## Productos por industria

| Salud | Voz | Recomendaciones | Video | Robots | Autos | 3D | Seguridad |
|---|---|---|---|---|---|---|---|
| Clara | Riva | Merlin | Metropolis | Isaac, Jetson | DRIVE | Omniverse | Morpheus |

Borde: Jetson, IGX, DRIVE. Entrenar el modelo del coche: DGX.

## IA

- **Overfitting**: entrenamiento bien, validación mal. Solución: dropout, early stopping, más datos.
- **Underfitting**: los dos mal.
- **Entrenamiento / validación / prueba**: aprender / ajustar / nota final (una sola vez).
- **Deriva de datos**: los datos reales cambian, así que se monitorea y se reentrena.
- **RAG (Retrieval-Augmented Generation)**: busca documentos con embeddings, sin reentrenar. Baja las alucinaciones.
- **Fine-tuning**: sigue entrenando con tus datos. **Transfer learning**: parte de un modelo ya entrenado.
- **Data parallelism**: copia el modelo. **Model parallelism**: reparte las capas.
- Supervisado (con etiquetas), no supervisado (sin etiquetas), refuerzo (premios).
- Tokens, ventana de contexto, transformers (atención), CNN (imágenes), temperatura (variedad).
- Memoria agotada: bajar el lote. Pérdida inestable: bajar la tasa de aprendizaje.

## Las tres preguntas

1. ¿Entrenar o inferir?
2. ¿Dónde está el problema: en la GPU, entre GPUs, entre servidores o entre los datos y la GPU?
3. ¿Es hardware, red, software u operación?

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Historia](00-la-historia-completa.md) · **Siguiente:** [Infraestructura](01-infraestructura.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
