# Siglas para memorizar

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · **Siglas** · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** todas las siglas aparecen en `00-la-historia-completa.md`, cada una en el capítulo donde resuelve un problema. Esta tabla es solo para repasar el significado de cada una. Si no recuerdas una, busca el problema que resuelve y la sigla vuelve.

## Hardware y redes

| Sigla | Significa | Qué es |
|---|---|---|
| GPU | Graphics Processing Unit | Cálculo en paralelo (IA) |
| DPU | Data Processing Unit | Red, seguridad y almacenamiento (BlueField) |
| NIC | Network Interface Card | Tarjeta de red |
| HCA | Host Channel Adapter | NIC de InfiniBand (ConnectX) |
| DGX | (marca de NVIDIA) | Servidor de IA listo |
| HGX | (marca de NVIDIA) | Placa de 8 GPUs para otras marcas |
| SXM | (formato de módulo) | GPU con NVLink |
| NVL72 | NVLink de 72 GPUs | Rack GB200 con 72 GPUs |
| HBM | High Bandwidth Memory | Memoria pegada a la GPU |
| C2C | Chip-to-Chip | Enlace CPU Grace a GPU |
| PCIe | Peripheral Component Interconnect Express | Bus de CPU a dispositivos |
| BMC | Baseboard Management Controller | Chip de gestión remota |
| OOB | Out-of-Band | Red solo de administración |
| ECC | Error-Correcting Code | Corrige errores de memoria |
| TDP | Thermal Design Power | Calor y potencia máximos |
| PUE | Power Usage Effectiveness | Energía total entre la de los equipos |
| HPC | High Performance Computing | Cómputo de alto rendimiento |

## Redes y datos

| Sigla | Significa | Qué es |
|---|---|---|
| RDMA | Remote Direct Memory Access | Leer memoria remota sin CPU |
| RoCE | RDMA over Converged Ethernet | RDMA sobre Ethernet |
| PFC | Priority Flow Control | Pausa tráfico por prioridad |
| ECN | Explicit Congestion Notification | Avisa de congestión |
| DCQCN | Data Center Quantized Congestion Notification | Control de congestión de RoCE |
| EDR / HDR / NDR | (InfiniBand) | 100 / 200 / 400 Gb/s |
| SHARP | Scalable Hierarchical Aggregation and Reduction Protocol | Suma datos en el switch |
| UFM | Unified Fabric Manager | Gestiona InfiniBand |
| GDS | GPUDirect Storage | Disco a GPU sin CPU |
| P2P | Peer-to-Peer | GPU a GPU directo |
| DOCA | Data Center Infrastructure on a Chip Architecture | Software de la DPU |
| NCCL | NVIDIA Collective Communications Library | Comunicación entre GPUs |
| NVML | NVIDIA Management Library | API de gestión de GPU |

## Software

| Sigla | Significa | Qué es |
|---|---|---|
| CUDA | Compute Unified Device Architecture | Plataforma para programar GPUs |
| cuDNN | CUDA Deep Neural Network library | Redes neuronales |
| NGC | NVIDIA GPU Cloud | Catálogo de contenedores y modelos |
| NIM | NVIDIA Inference Microservices | Modelo en contenedor |
| NeMo | (marca de NVIDIA) | IA generativa |
| DCGM | Data Center GPU Manager | Salud y métricas de GPU |
| XID | (código del driver) | Error de GPU con número |
| DALI | Data Loading Library | Carga de datos en GPU |
| ONNX | Open Neural Network Exchange | Formato de modelos |
| FP8 / FP4 | Floating Point de 8 / 4 bits | Número con decimales, pocos bits |
| INT8 | Integer de 8 bits | Entero de 8 bits |

## Virtualización y operaciones

| Sigla | Significa | Qué es |
|---|---|---|
| MIG | Multi-Instance GPU | Parte la GPU por hardware (hasta 7) |
| vGPU | Virtual GPU | Reparte la GPU entre VMs |
| vCS / vWS / vPC | Virtual Compute Server / Workstation / PC | Productos vGPU |
| MPS | Multi-Process Service | Comparte GPU entre procesos |
| VM | Virtual Machine | Máquina virtual |
| HPA | Horizontal Pod Autoscaler | Escala los pods |
| K8s | Kubernetes | Orquestador de contenedores |
| Slurm | Simple Linux Utility for Resource Management | Planificador de trabajos |
| MLOps | Machine Learning Operations | Operar modelos en producción |

## Fundamentos de IA

| Sigla | Significa | Qué es |
|---|---|---|
| IA / AI | Inteligencia Artificial | Campo general |
| ML | Machine Learning | Aprende de datos |
| DL | Deep Learning | ML con redes profundas |
| CNN | Convolutional Neural Network | Red para imágenes |
| RNN | Recurrent Neural Network | Red para secuencias |
| LLM | Large Language Model | Modelo de lenguaje grande |
| RAG | Retrieval-Augmented Generation | Busca documentos y luego responde |
| GPT | Generative Pre-trained Transformer | Tipo de LLM |

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [IA](05-fundamentos-de-ia.md) · **Siguiente:** [Preguntas: infraestructura](../preguntas/01-infraestructura.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
