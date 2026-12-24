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

### ConnectX: la tarjeta de red

![ConnectX: la tarjeta de red de NVIDIA. Generaciones 6, 7 y 8 con 200, 400 y 800 Gb/s](../infografias/connectX_nvidia.png)

**ConnectX** es la familia de **tarjetas de red** (NIC) de NVIDIA. Viene de Mellanox, empresa que NVIDIA compró. En InfiniBand se le llama **HCA** (Host Channel Adapter). Es la puerta por donde un servidor habla con **otros servidores**.

| Punto | Detalle |
|---|---|
| Redes | InfiniBand y Ethernet. Muchos modelos hacen las dos (se elige por puerto). |
| RDMA | En hardware: RDMA sobre InfiniBand y RoCE sobre Ethernet |
| GPUDirect RDMA | La tarjeta lee y escribe la memoria de la GPU sin pasar por la CPU |
| En un DGX H100 | 8 tarjetas ConnectX-7, una por GPU, para la red de cómputo entre servidores |

| Generación | Velocidad por puerto |
|---|---|
| ConnectX-6 | 200 Gb/s (HDR) |
| ConnectX-7 | 400 Gb/s (NDR) |
| ConnectX-8 SuperNIC | 800 Gb/s (XDR) |

**No la confundas:**

| Pieza | Qué es | Une |
|---|---|---|
| NVLink y NVSwitch | Enlace entre GPUs | GPU con GPU, **dentro** del servidor |
| **ConnectX** | Tarjeta de red | Servidor con servidor, **fuera** del servidor |
| BlueField (DPU) | Una ConnectX más núcleos Arm propios | Lo mismo que ConnectX, y además se encarga de red, seguridad y almacenamiento para liberar a la CPU |
| SuperNIC | Tarjeta ConnectX o BlueField afinada para Spectrum-X | Ethernet para IA |

**Para el examen:** "dentro del servidor, entre GPUs" es NVSwitch. "Entre servidores" es ConnectX con InfiniBand o RoCE. "Liberar a la CPU de red y seguridad" es BlueField.

### OpenSM: el Subnet Manager

**OpenSM** es el **Subnet Manager** gratuito y de código abierto para InfiniBand. Toda red InfiniBand necesita un Subnet Manager funcionando en algún lugar, y OpenSM es el más común.

**Por qué hace falta:** los switches Ethernet aprenden las rutas solos. Los switches InfiniBand no. Un programa central tiene que configurar toda la red, y ese programa es el Subnet Manager.

| Tarea | Qué hace OpenSM |
|---|---|
| Descubrir | Encuentra cada switch, cable y puerto de la red |
| Dar direcciones | Le da a cada puerto un **LID** (Local Identifier), su dirección dentro de la red |
| Calcular rutas | Calcula los caminos entre todos los nodos y los escribe en los switches |
| Particiones y QoS | Divide la red en grupos aislados (como VLANs) y fija prioridades de tráfico |
| Vigilar cambios | Si falla un cable o un switch, vuelve a calcular las rutas |

**Alta disponibilidad:** se corren varios Subnet Managers. Uno es el **maestro** y los demás esperan en **standby**. Si el maestro cae, uno de ellos toma su lugar.

**Qué pasa sin él:** los puertos se quedan en estado `Initializing` y nunca llegan a `Active`. Los nodos no se ven entre sí, aunque los cables estén bien.

| Comando | Muestra |
|---|---|
| `ibstat` | Estado del puerto (`Active` o `Initializing`) y su velocidad |
| `sminfo` | Qué Subnet Manager es el maestro |

**Dónde puede correr el Subnet Manager:**

| Opción | Qué es |
|---|---|
| OpenSM en un servidor | Gratis, de código abierto, viene con los drivers de InfiniBand |
| Dentro de un switch administrable | El switch corre el Subnet Manager |
| UFM (Unified Fabric Manager) | Plataforma de gestión de NVIDIA. Incluye un Subnet Manager, más monitoreo, vista de la topología y alertas. |

**Para el examen:** "red InfiniBand nueva, cables bien, puertos encendidos, pero los nodos no se ven" significa que **no hay un Subnet Manager funcionando**. Se arranca OpenSM, o se activa el Subnet Manager en un switch o en UFM.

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

## Las redes de un clúster de IA: ¿cuándo Ethernet y cuándo InfiniBand?

Un clúster de IA **no tiene una sola red, tiene varias.** InfiniBand casi siempre se usa solo en una de ellas.

| Red | Para qué | Qué se usa |
|---|---|---|
| **Red de cómputo** (GPU con GPU, entre servidores) | El all-reduce del entrenamiento | **InfiniBand**, o **Ethernet con RoCE** (Spectrum-X) |
| **Red de almacenamiento** | Leer los datos y guardar checkpoints | Muchas veces **Ethernet** (también puede ser InfiniBand) |
| **Red de entrada** (front-end) | Usuarios y apps que llegan a la inferencia, acceso a internet | **Ethernet** |
| **Red de gestión** (in-band) | Administrar los servidores: SSH, actualizaciones, monitoreo | **Ethernet** |
| **Red fuera de banda** (out-of-band) | El BMC, para encender y apagar a distancia | **Ethernet** de baja velocidad |

Ethernet **siempre** está. La decisión real es solo para la **red de cómputo**.

**RDMA en cada red:**

| Red | ¿RDMA? | Cómo |
|---|---|---|
| InfiniBand | Sí, de fábrica | Nació con RDMA |
| Ethernet normal | No | Usa TCP/IP, que pasa por la CPU |
| Ethernet con RoCE | Sí | RDMA montado sobre Ethernet. Pide PFC y ECN. |

**Cuándo elegir Ethernet (RoCE o Spectrum-X) para la red de cómputo:**

| Caso | Por qué Ethernet |
|---|---|
| La empresa ya usa Ethernet en todo su centro de datos | Mismo equipo, mismas herramientas, mismo personal |
| Nube con muchos clientes (multi-tenant) | Aísla bien a cada cliente y se integra con el resto de la nube |
| Inferencia a gran escala | Las peticiones llegan por Ethernet, y no pide la latencia extrema del entrenamiento |
| Unir con otras redes | RoCE v2 se puede enrutar y conecta fácil con el resto de la empresa |
| Costo y proveedores | Más marcas para elegir y menos dependencia de un solo proveedor |
| "Fábricas de IA" en Ethernet | Spectrum-X está hecho para entrenar en Ethernet con rendimiento cercano a InfiniBand |

**Cuándo elegir InfiniBand:**

| Caso | Por qué InfiniBand |
|---|---|
| Entrenar modelos muy grandes, con miles de GPUs | La menor latencia y una red sin pérdida, de fábrica |
| Supercómputo (HPC) | Es el estándar ahí |
| DGX SuperPOD de referencia | Es la red de cómputo del diseño de NVIDIA |
| No quieres afinar PFC y ECN | InfiniBand no los necesita |

**Para el examen:**

| Si la pregunta dice... | Respuesta |
|---|---|
| "Ya tienen Ethernet y no quieren comprar InfiniBand, pero necesitan RDMA" | RoCE o Spectrum-X, con PFC y ECN |
| "Proveedor de nube con muchos clientes" | Ethernet, Spectrum-X |
| "Máximo rendimiento para entrenar un modelo enorme" | InfiniBand |
| "Usuarios que acceden al servicio de inferencia" | Ethernet (red de entrada) |
| "Administrar los servidores a distancia, aunque el sistema operativo falle" | Ethernet fuera de banda, con BMC |

**Regla corta:** RDMA es la técnica. InfiniBand la trae de fábrica; RoCE la pone sobre Ethernet. Ethernet está en todas las redes del clúster; para la red de cómputo, InfiniBand da el máximo rendimiento, y Ethernet con RoCE o Spectrum-X se elige cuando ya tienes Ethernet, eres una nube con muchos clientes o quieres más opciones de proveedor.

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
- [OpenSM (GitHub, linux-rdma)](https://github.com/linux-rdma/opensm)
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
