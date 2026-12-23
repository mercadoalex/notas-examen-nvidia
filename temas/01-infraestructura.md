# Infraestructura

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
