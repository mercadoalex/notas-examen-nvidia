# Infraestructura

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · **Infraestructura** · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 2, 4 y 5 de `00-la-historia-completa.md`. Una GPU no alcanza, así que se juntan varias en un servidor (DGX, HGX) y se unen con NVLink. Después llega Grace, que une la CPU con la GPU. Al final está el mundo físico: energía, calor y administración remota. Aquí están los detalles de cada pieza.

## GPUs por generación

| Arquitectura | GPU | Dato |
|---|---|---|
| Ampere | A100 | MIG hasta 7 instancias. NVLink 600 GB/s. |
| Hopper | H100 | NVLink 900 GB/s. FP8. |
| Blackwell | B200 | NVLink 5 a 1.8 TB/s. FP4. |

## Sistemas

| Sistema | Qué es |
|---|---|
| DGX | Servidor de IA de NVIDIA, 8 GPUs unidas por NVLink |
| HGX | Placa de 8 GPUs que usan otras marcas (Dell, HPE) |
| DGX Station | Equipo de escritorio para desarrollo |
| DGX SuperPOD | Clúster grande de DGX con diseño de referencia |
| GB200 NVL72 | Rack con 36 CPUs Grace y 72 GPUs Blackwell, enfriado por líquido |

SuperPOD: unidades de 32 DGX (256 GPUs). Red de cómputo (InfiniBand) y red de almacenamiento separadas.

## PCIe vs NVLink

![Qué conecta qué: NVLink-C2C, NVLink, PCIe e InfiniBand](../infografias/enlaces.png)

| | PCIe | NVLink |
|---|---|---|
| Une | CPU con GPU, NIC, SSD | GPU con GPU |
| Velocidad | Gen4 x16 ~32 GB/s, Gen5 x16 ~64 GB/s por sentido | H100 900 GB/s |
| Formato de GPU | Tarjeta PCIe | Módulo SXM (DGX y HGX) |

- Cada generación de PCIe dobla la velocidad.
- Lanes (carriles): x1, x4, x8, x16. Una GPU usa x16.
- NVSwitch: chip que conecta todas las GPUs con todas.
- NVLink-C2C: une CPU Grace con GPU (900 GB/s) con memoria coherente.

## CPU Grace

- CPU de NVIDIA, arquitectura **Arm** (los contenedores x86 no corren; hay que usar imágenes aarch64).
- Memoria LPDDR5X.
- GH200: 1 Grace + 1 H100. GB200: 1 Grace + 2 Blackwell.
- Grace CPU Superchip: 2 CPUs Grace unidas por NVLink-C2C.

## Centro de datos

| Tema | Dato |
|---|---|
| Energía | Mucha potencia por rack. Revisar antes de comprar. |
| PUE | Energía total / energía de los equipos. Más cerca de 1 es mejor. |
| TDP | Potencia y calor máximos de un chip |
| Enfriamiento | Aire, o líquido directo al chip (B200, NVL72) |
| HBM | Memoria muy rápida pegada a la GPU |

## Hardware por caso de uso

| Caso | Producto |
|---|---|
| Entrenar | DGX, HGX, SuperPOD |
| Coche autónomo: entrenar | DGX |
| Coche autónomo: simular | Omniverse, DRIVE Sim |
| Coche autónomo: dentro del auto | DRIVE Orin, DRIVE Thor |
| Robots y borde | Jetson, IGX |

Se entrena en DGX y se corre en DRIVE.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA DGX SuperPOD: documentación](https://docs.nvidia.com/dgx-superpod/)
- [NVIDIA DGX: documentación](https://docs.nvidia.com/dgx/)
- [NVLink y NVSwitch](https://www.nvidia.com/en-us/data-center/nvlink/)
- [CPU NVIDIA Grace](https://www.nvidia.com/en-us/data-center/grace-cpu/)
- [GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/)
- [PCI-SIG: especificación PCIe](https://pcisig.com/) (sin verificar)
- [NVIDIA Jetson](https://developer.nvidia.com/embedded/jetson-modules)
- [NVIDIA DRIVE](https://www.nvidia.com/en-us/self-driving-cars/)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Resumen](07-resumen-una-pagina.md) · **Siguiente:** [Redes y datos](02-redes-y-datos.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
