# Redes y movimiento de datos

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · **Redes y datos** · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 3 y 4 de `00-la-historia-completa.md`. Un servidor no alcanza, así que se hace un clúster y entonces importa la red (RDMA (Remote Direct Memory Access), InfiniBand (red de alto rendimiento y baja latencia para clústeres), RoCE (RDMA over Converged Ethernet: RDMA sobre una red Ethernet)). Después el problema cambia: las GPUs (Graphics Processing Unit: chip con miles de núcleos que hace muchos cálculos a la vez) deben recibir datos sin esperar (GPUDirect, Magnum IO), y la DPU (Data Processing Unit: chip que se encarga de la red, la seguridad y el almacenamiento) libera a la CPU (Central Processing Unit). Aquí están los detalles.

## RDMA

Un equipo lee o escribe la memoria de otro sin usar la CPU de ninguno. Baja la latencia y libera la CPU.

## InfiniBand

| Pieza | Qué es |
|---|---|
| ConnectX | Tarjeta de red (HCA) |
| Quantum | Switches InfiniBand |
| Subnet Manager (OpenSM, UFM (Unified Fabric Manager: gestiona la red InfiniBand)) | Configura rutas. Sin él la red no sube. |
| UFM | Unified Fabric Manager: vigila y gestiona la red |
| SHARP (Scalable Hierarchical Aggregation and Reduction Protocol: el switch suma los datos dentro de la red) | El switch hace operaciones de reducción dentro de la red |
| Fat-tree | Topología típica |

| Velocidad | Nombre |
|---|---|
| 100 Gb/s | EDR |
| 200 Gb/s | HDR |
| 400 Gb/s | NDR |

InfiniBand es sin pérdida de fábrica (control de flujo por créditos).

## RoCE

RDMA over Converged Ethernet. RDMA sobre Ethernet.

| | RoCE v1 | RoCE v2 |
|---|---|---|
| Base | Capa 2 | UDP/IP, se puede enrutar |

RoCE necesita red **sin pérdida**:

| Pieza | Qué hace |
|---|---|
| PFC (Priority Flow Control: pausa el tráfico de una prioridad cuando se llena) | Pausa el tráfico de una prioridad cuando el buffer se llena. Red de seguridad. |
| ECN (Explicit Congestion Notification: aviso de que hay congestión) | Marca la congestión para que el emisor baje la velocidad. Actúa antes. |
| DCQCN | Control de congestión que usa ECN |

Spectrum-X: Ethernet optimizado para IA (switches Spectrum-4 + BlueField-3 / SuperNIC).

| | InfiniBand | RoCE |
|---|---|---|
| Base | Red propia | Ethernet |
| Sin pérdida | De fábrica | Hay que configurar PFC y ECN |

## GPUDirect

![GPUDirect: el dato salta la CPU](../infografias/gpudirect.png)

| Nombre | Mueve datos entre | Qué hay que activar |
|---|---|---|
| GPUDirect RDMA | GPU y tarjeta de red (otro servidor) | Módulo `nvidia-peermem` |
| GPUDirect Storage (GDS) | Almacenamiento y GPU | Módulo `nvidia-fs`, API cuFile |
| GPUDirect P2P (Peer-to-Peer: de GPU a GPU directo) | GPU y GPU, mismo servidor | Casi solo (NVLink (enlace muy rápido entre GPUs) o PCIe (Peripheral Component Interconnect Express: el camino que une la CPU con la GPU, la red y los discos)) |

Sin GPUDirect: datos → RAM → CPU → GPU. Con GPUDirect: datos → GPU.

## Magnum IO

Conjunto de tecnologías para mover datos rápido: GPUDirect RDMA, GPUDirect Storage, GPUDirect P2P, NCCL (NVIDIA Collective Communications Library), NVSHMEM, UCX, SHARP, DOCA (Data Center Infrastructure on a Chip Architecture).

## DPU

| Dato | Detalle |
|---|---|
| Nombre | Data Processing Unit |
| Producto | BlueField |
| Software | DOCA |
| Hace | Descarga a la CPU red, almacenamiento y seguridad |
| Valor | Separa la infraestructura del código del cliente (confianza cero) |

## Qué se activa y qué se configura

| Se hace solo | Se activa | Se configura |
|---|---|---|
| NCCL, P2P, InfiniBand básico | GPUDirect RDMA, GPUDirect Storage, MIG (Multi-Instance GPU: parte una GPU en instancias aisladas) | RoCE (PFC, ECN), vGPU (virtual GPU), DPU |

## Problemas y soluciones

| Problema | Solución |
|---|---|
| Pérdida de paquetes en RoCE | PFC y ECN |
| CPU saturada copiando datos de red | RDMA, GPUDirect RDMA o DPU |
| GPUs esperando datos del disco | GPUDirect Storage |
| Enlace a menor velocidad | Cable, transceptor, negociación del puerto |
| Entrenamiento no escala entre nodos | Revisar InfiniBand y NCCL |

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA InfiniBand](https://www.nvidia.com/en-us/networking/products/infiniband/)
- [NVIDIA Spectrum-X](https://www.nvidia.com/en-us/networking/spectrumx/)
- [GPUDirect RDMA: documentación](https://docs.nvidia.com/cuda/gpudirect-rdma/index.html)
- [GPUDirect Storage: documentación](https://docs.nvidia.com/gpudirect-storage/)
- [NVIDIA Magnum IO](https://www.nvidia.com/en-us/data-center/magnum-io/)
- [NVIDIA BlueField (DPU)](https://www.nvidia.com/en-us/networking/products/data-processing-unit/)
- [NVIDIA DOCA SDK](https://docs.nvidia.com/doca/sdk/index.html)
- [NCCL: guía de usuario](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/index.html)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Infraestructura](01-infraestructura.md) · **Siguiente:** [Software](03-software-nvidia.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
