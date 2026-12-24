# Infraestructura

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · **Infraestructura** · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 2, 4 y 5 de `00-la-historia-completa.md`. Una GPU (Graphics Processing Unit: chip con miles de núcleos que hace muchos cálculos a la vez) no alcanza, así que se juntan varias en un servidor (DGX (línea de servidores de IA de NVIDIA, listos para usar), HGX (placa de 8 GPUs de NVIDIA que usan otras marcas de servidores)) y se unen con NVLink (enlace muy rápido entre GPUs). Después llega Grace (CPU de NVIDIA basada en Arm), que une la CPU (Central Processing Unit: el procesador general del computador) con la GPU. Al final está el mundo físico: energía, calor y administración remota. Aquí están los detalles de cada pieza.

## GPUs por generación

| Arquitectura | GPU | Dato |
|---|---|---|
| Ampere | A100 | MIG (Multi-Instance GPU: parte una GPU en instancias aisladas) hasta 7 instancias. NVLink 600 GB/s. |
| Hopper | H100 | NVLink 900 GB/s. FP8 (Floating Point de 8 bits). |
| Blackwell | B200 | NVLink 5 a 1.8 TB/s. FP4 (Floating Point de 4 bits). |

### Familias de GPUs para centros de datos

| GPU | Arquitectura | Memoria | Uso | ¿MIG? | Formato |
|---|---|---|---|---|---|
| T4 | Turing | 16 GB GDDR6 | Inferencia básica, bajo consumo (70 W) | No | PCIe |
| L4 | Ada Lovelace | 24 GB GDDR6 | Inferencia eficiente y video | No | PCIe |
| A10 | Ampere | 24 GB GDDR6 | Inferencia, gráficos, escritorios virtuales | No | PCIe |
| L40S | Ada Lovelace | 48 GB GDDR6 | Gráficos, renderizado e IA a la vez (Omniverse, servidores OVX) | No | PCIe |
| A100 | Ampere | 40 GB HBM2 / 80 GB HBM2e | Entrenamiento y HPC | Sí, hasta 7 | SXM y PCIe |
| H100 | Hopper | 80 GB HBM3 | Entrenamiento e inferencia, FP8 | Sí, hasta 7 | SXM y PCIe |
| H200 | Hopper | 141 GB HBM3e | Modelos muy grandes | Sí | SXM |
| B200 | Blackwell | 192 GB HBM3e | IA a gran escala, FP4 | Sí | SXM |

**Caso de uso: colaboración 3D en tiempo real y renderizado**

Una empresa usa colaboración 3D en tiempo real y renderiza escenas. ¿Qué GPU se recomienda? La **L40S**, o una **RTX profesional** si el trabajo se hace en estaciones de escritorio.

**Por qué:** el renderizado y la colaboración 3D necesitan **RT Cores** (ray tracing: luz y sombras realistas). La plataforma de NVIDIA para eso es **Omniverse**. Las GPUs de entrenamiento, como la H100, no tienen RT Cores y no están hechas para gráficos.

| Dónde trabaja el equipo | GPU recomendada | Por qué |
|---|---|---|
| Servidores en el centro de datos | **L40S** (o L40) | Ada Lovelace, RT Cores y Tensor Cores, 48 GB. Sirve para gráficos e IA a la vez. NVIDIA la usa en sus servidores **OVX** para Omniverse. |
| Estaciones de trabajo en el escritorio | RTX profesional (RTX 6000 Ada, RTX PRO 6000 Blackwell) | Renderizado y diseño 3D en el equipo de cada persona |
| Máquinas virtuales para cada diseñador | L40S, L4 o A10, con **vWS** (RTX Virtual Workstation) | Comparte la GPU entre VMs con aceleración gráfica |

| No se recomienda | Por qué |
|---|---|
| H100, H200, B200 | Son para entrenar e inferir. No tienen RT Cores. |
| T4 | Es vieja (Turing) y chica para renderizar en serio |

**Para el examen:**

| Si la pregunta dice... | Respuesta |
|---|---|
| Colaboración 3D en tiempo real, gemelos digitales | Omniverse + L40S (servidores OVX) |
| Renderizado, ray tracing, visualización | GPUs con RT Cores: L40S o RTX |
| Diseñadores en máquinas virtuales | vWS sobre L40S, L4 o A10 |
| Entrenar modelos grandes | H100, H200, B200 (no L40S) |

**Regla corta:** para gráficos más IA, la respuesta es L40S. Para entrenar, H100 o B200.

**GDDR vs HBM: los dos tipos de memoria de una GPU**

**GDDR** (Graphics Double Data Rate) es memoria en chips separados, puestos **alrededor** de la GPU en la placa. **HBM** (High Bandwidth Memory) son chips **apilados** uno sobre otro, pegados a la GPU dentro del mismo paquete.

| | GDDR | HBM |
|---|---|---|
| Dónde está | Chips separados alrededor de la GPU, en la placa | Chips apilados junto a la GPU, en el mismo paquete |
| Conexión | Pocos cables muy rápidos | Miles de cables, uno al lado del otro |
| Ancho de banda | Alto (~0.3 a 1.8 TB/s) | Muy alto (~2 a 8 TB/s) |
| Capacidad | 16 a 48 GB, por lo general | 80 a 192 GB |
| Costo | Más barata | Mucho más cara |
| Se usa en | T4, L4, A10, L40S, RTX, GeForce | A100, H100, H200, B200 |
| Versiones | GDDR6, GDDR6X, GDDR7 | HBM2, HBM2e, HBM3, HBM3e |

| La imagen | La parte real |
|---|---|
| Un cocinero con alacenas repartidas por la cocina, y pocos ayudantes muy rápidos que traen las cosas | GDDR |
| Un cocinero con una alacena enorme pegada a la mesa, con miles de puertas abiertas a la vez | HBM |

**Por qué importa en IA:** entrenar modelos grandes mueve muchísimos datos entre la memoria y los núcleos, todo el tiempo. El ancho de banda y la capacidad de HBM dejan que la GPU no espere. Por eso las GPUs de entrenamiento usan HBM. GDDR alcanza para inferencia de modelos chicos o medianos, gráficos y video, a menor costo.

**Para el examen:** "inferencia barata y de bajo consumo" apunta a GPUs con GDDR (T4, L4). "Entrenar modelos grandes" o "mucha memoria" apunta a GPUs con HBM (H100, H200, B200).

**Cómo leer los nombres:**

| Parte del nombre | Significa |
|---|---|
| T, A, H, B | La arquitectura: Turing, Ampere, Hopper, Blackwell |
| L | Ada Lovelace |
| G al inicio (GH200, GB200) | Lleva una CPU Grace junto a la GPU |
| Número chico (4, 10) | Tarjeta pequeña y de bajo consumo, para inferencia |
| 100 o 200 | GPU principal, con HBM y NVLink |

La H200 es el mismo chip que la H100, con más memoria y más rápida. En Blackwell la regla no aplica igual: la B100 era una versión de menor consumo y la B200 es la principal. Antes existieron la P100 (Pascal) y la V100 (Volta, la primera con Tensor Cores).

**Para el examen:**

| Si la pregunta pide... | Piensa en... |
|---|---|
| Inferencia barata y de bajo consumo | T4 o L4 |
| Entrenar modelos grandes | A100, H100, H200, B200 |
| FP8 | Hopper (H100, H200) o más nueva |
| FP4 | Blackwell (B200) |
| Partir la GPU con MIG | A100, H100, H200, B200. No T4, L4 ni A10. |
| La mayor memoria | B200, después H200 |

## Sistemas

| Sistema | Qué es |
|---|---|
| DGX | Servidor de IA de NVIDIA, 8 GPUs unidas por NVLink |
| HGX | Placa de 8 GPUs que usan otras marcas (Dell, HPE) |
| DGX Station | Equipo de escritorio para desarrollo |
| DGX SuperPOD (clúster grande de servidores DGX con diseño probado por NVIDIA) | Clúster grande de DGX con diseño de referencia |
| GB200 NVL72 | Rack con 36 CPUs Grace y 72 GPUs Blackwell, enfriado por líquido |

SuperPOD: unidades de 32 DGX (256 GPUs). Red de cómputo (InfiniBand) y red de almacenamiento separadas.

## PCIe vs NVLink

![Qué conecta qué: NVLink-C2C, NVLink, PCIe e InfiniBand](../infografias/enlaces.png)

| | PCIe (Peripheral Component Interconnect Express: el camino que une la CPU con la GPU, la red y los discos) | NVLink |
|---|---|---|
| Une | CPU con GPU, NIC (Network Interface Card), SSD | GPU con GPU |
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
| PUE (Power Usage Effectiveness: energía total del centro de datos entre la que usan los equipos) | Energía total / energía de los equipos. Más cerca de 1 es mejor. |
| TDP (Thermal Design Power: calor y potencia máximos de un chip) | Potencia y calor máximos de un chip |
| Enfriamiento | Aire, o líquido directo al chip (B200, NVL72) |
| HBM (High Bandwidth Memory: memoria muy rápida pegada a la GPU) | Memoria muy rápida pegada a la GPU |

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
