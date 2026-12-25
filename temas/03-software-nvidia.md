# Software de NVIDIA

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · **Software** · [Operaciones](04-operaciones-y-monitoreo.md) · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 1, 6 y 8 de `00-la-historia-completa.md`. CUDA (Compute Unified Device Architecture: la plataforma de NVIDIA para programar GPUs) es la forma de hablarle a la GPU (Graphics Processing Unit). Después se comparte la GPU entre usuarios (MIG (Multi-Instance GPU), vGPU (virtual GPU: reparte una GPU entre máquinas virtuales)) y, cuando el modelo está entrenado, se lleva a producción con TensorRT (herramienta que optimiza modelos para que corran más rápido en la GPU), Triton (Triton Inference Server: servidor que sirve modelos en producción) y NIM (NVIDIA Inference Microservices). Aquí está el catálogo de herramientas y de productos por industria.

## CUDA

Plataforma para programar GPUs. Trae librerías.

| Librería | Para qué |
|---|---|
| cuDNN | Redes neuronales |
| cuBLAS | Matrices |
| NCCL (NVIDIA Collective Communications Library: librería para que las GPUs se pasen datos entre ellas) | Comunicación entre GPUs (all-reduce) |
| TensorRT | Inferencia rápida |
| cuDF, cuML (RAPIDS) | Datos y aprendizaje automático en GPU |
| DALI (Data Loading Library: carga y prepara los datos en la GPU) | Carga y preparación de datos |
| cuFile | API de GPUDirect Storage |

El driver y la versión de CUDA deben combinar.

## CUDA, OpenCL, Mojo y otras opciones

> **Salió en el examen real:** una pregunta sobre OpenCL y qué tiene que ver NVIDIA con él.

**OpenCL** (Open Computing Language) es un **estándar abierto** para programar cálculo en paralelo en GPUs, CPUs y otros chips, de **muchas marcas**. Lo creó **Apple**, que lo pasó al grupo **Khronos** en 2008. NVIDIA es miembro de Khronos, ayudó a definir el estándar y sus GPUs lo soportan. Pero lo que NVIDIA ofrece como plataforma es **CUDA**, que salió antes (2007).

| | CUDA | OpenCL |
|---|---|---|
| Dueño | NVIDIA | Estándar abierto (Khronos) |
| Hardware | **Solo GPUs de NVIDIA** | NVIDIA, AMD, Intel, chips Arm, CPUs |
| Librerías | Muchísimas: cuDNN, cuBLAS, NCCL, TensorRT | Pocas |
| Frameworks de IA | PyTorch y TensorFlow están afinados sobre CUDA | Poco usado en IA |
| Ventaja | Rendimiento y ecosistema | Portabilidad entre marcas |

CUDA ganó en IA porque las librerías, las herramientas y los frameworks se construyeron sobre él.

**Otras opciones que pueden aparecer:**

| Nombre | Qué es |
|---|---|
| SYCL | Estándar abierto de Khronos, sobre C++ |
| HIP / ROCm | La alternativa de AMD, parecida a CUDA |
| OpenACC | Directivas para programar GPUs, con gran apoyo de NVIDIA |
| **Mojo y MAX** | La alternativa nueva, de Modular (ver abajo) |

### Mojo y MAX (Modular, ahora de Qualcomm)

| Pieza | Qué es |
|---|---|
| **Mojo** | Lenguaje con sintaxis parecida a Python, pensado para código rápido. Se compila con MLIR y permite escribir código de GPU con una sintaxis parecida a CUDA. |
| **MAX** | Plataforma de Modular para servir y ejecutar modelos de IA. Trae su propio compilador, runtime y kernels escritos en Mojo. |
| **Idea central** | Escribir el código una vez y correrlo en GPUs de NVIDIA y AMD, y ahora también en aceleradores de Qualcomm, sin depender de CUDA |

Según las noticias, **Qualcomm compró Modular** a mediados de 2026 (cerca de 3 a 4 mil millones de dólares, según la fuente), y Modular publicó Mojo 1.0 y su compilador con licencia abierta Apache 2.0. Modular dice que la misma base de código que corre en NVIDIA y AMD ahora puede apuntar a los chips de Qualcomm. Así que sí: **Mojo entra a la misma arena que CUDA**, pero como una alternativa nueva y todavía lejos del ecosistema de CUDA.

Cuidado con dos cosas:
- MAX **no es un reemplazo directo de CUDA**: es otra pila completa (compilador, runtime, kernels). En GPUs de NVIDIA sigue usando el driver de NVIDIA.
- Es un tema nuevo y cambia rápido. Revisa las fuentes antes de afirmar detalles.

**Para el examen:**

| Si la pregunta dice... | Respuesta |
|---|---|
| Estándar abierto de cálculo paralelo en GPUs de muchas marcas | OpenCL (Khronos) |
| Plataforma de cálculo paralelo de NVIDIA, solo en sus GPUs | CUDA |
| ¿Quién creó OpenCL? | Apple, y lo mantiene Khronos |
| ¿Qué papel tiene NVIDIA en OpenCL? | Es miembro de Khronos y sus GPUs lo soportan, pero su apuesta es CUDA |
| Alternativa de AMD a CUDA | HIP / ROCm |
| Lenguaje parecido a Python para código de GPU en varias marcas | Mojo |

Es poco probable que Mojo salga en el examen Associate. Lo importante es saber que **CUDA es propio de NVIDIA y que OpenCL es el estándar abierto**.

### Consejo profesional: qué aprender primero (no es del examen)

> Esto **no viene en el examen**. Es una orientación de carrera, con un orden aproximado basado en uso y empleo. No es una medición exacta: antes de decidir, cuenta cuántas ofertas reales piden cada tecnología.

| # | Tecnología | Uso en IA | Empleo |
|---|---|---|---|
| 1 | CUDA | Dominante | Muchísimo |
| 2 | PyTorch / TensorFlow (corren sobre CUDA) | Casi todo el trabajo de IA | Muchísimo |
| 3 | HIP / ROCm (AMD) | Segundo lugar, creciendo | Poco, pero crece |
| 4 | Triton (lenguaje de OpenAI) | Nicho: kernels de GPU | Poco, muy especializado |
| 5 | SYCL / oneAPI (Intel) | Nicho: HPC | Muy poco |
| 6 | OpenCL | Cayó en IA | Muy poco |
| 7 | Mojo / MAX | Nuevo, sin cuota todavía | Casi nada |

**Ruta sugerida:** Python y PyTorch, luego CUDA, luego TensorRT, Triton Inference Server y NCCL. Después HIP/ROCm, que se parece mucho a CUDA y suma si quieres diferenciarte. Mojo, SYCL y OpenCL solo si tu trabajo lo pide.

## CUDA vs Triton

![De la petición a la GPU: Triton, TensorRT, CUDA, driver y GPU](../infografias/pila-de-software.png)

| | CUDA | Triton Inference Server |
|---|---|---|
| Capa | Base, cerca de la GPU | Encima, cerca del usuario |
| Hace | Ejecuta cálculos en la GPU | Recibe peticiones y las reparte |
| Ejemplo | cuDNN, PyTorch | Dynamic batching, varios modelos |

Cadena: usuario → Triton → modelo (TensorRT, PyTorch, ONNX) → CUDA → GPU.

## TensorRT

Optimiza un modelo para inferencia (FP8 (Floating Point de 8 bits: número con decimales guardado en 8 bits) / INT8 (Integer de 8 bits: número entero guardado en 8 bits)). No es para entrenar.

## FP8 / INT8

Formas de guardar números con menos bits. Menos memoria y más velocidad. FP = con decimales. INT = entero.

## NGC

Catálogo de NVIDIA: contenedores, modelos, Helm charts. Registro: `nvcr.io`.

## NIM

Microservicio en contenedor con un modelo optimizado, listo para inferencia.

## Productos por industria

| Industria | Producto |
|---|---|
| Salud | Clara (Imaging, Parabricks, Holoscan, Discovery/BioNeMo, MONAI) |
| Voz | Riva |
| Recomendaciones | Merlin (NVTabular, HugeCTR, Triton) |
| Video | Metropolis |
| Robots | Isaac |
| Autos | DRIVE |
| 3D y gemelos digitales | Omniverse |
| Ciberseguridad | Morpheus |
| Lenguaje | NeMo, NeMo Guardrails |
| Gestión de clústeres | Base Command, Mission Control, Run:ai |

## Merlin

Framework de sistemas de recomendación en GPU. Tablas de embeddings muy grandes.

| Componente | Función |
|---|---|
| NVTabular | Preparar datos tabulares |
| HugeCTR | Entrenar |
| Triton | Servir |

## Virtualización

![MIG vs vGPU](../infografias/mig-vs-vgpu.png)

| Tecnología | Cómo | Aislamiento |
|---|---|---|
| vGPU | Software en el hipervisor. Reparte una GPU entre VMs (Virtual Machine). Requiere licencia. | Alto |
| MIG | Hardware. Parte la GPU en hasta 7 instancias. | Muy alto |
| Time-slicing | Turnos | Bajo |
| Passthrough | Una GPU entera a una VM | Total |

Productos vGPU: vCS (cómputo e IA), vWS (estación gráfica), vPC (escritorios), vApps.
**Hipervisores compatibles con vGPU** (los principales):

| Hipervisor | De quién |
|---|---|
| VMware vSphere (ESXi) | Broadcom (VMware) |
| KVM (en Red Hat Enterprise Linux, Ubuntu y OpenShift) | Código abierto, Red Hat |
| Citrix Hypervisor (XenServer) | Citrix |
| Nutanix AHV | Nutanix |
| Azure Local (antes Azure Stack HCI) | Microsoft |

La lista exacta cambia con cada versión de vGPU: antes de comprar se revisa la matriz de soporte de NVIDIA. Para el examen basta con recordar VMware, KVM, Citrix y Nutanix. Lo clave: vGPU **necesita un hipervisor** compatible y una **licencia**. Sin hipervisor no hay vGPU; quedan MIG o time-slicing.

**MIG y vGPU se pueden combinar.** Con **MIG-backed vGPU**, cada máquina virtual recibe su propia pieza MIG. Así se tienen VMs **y** aislamiento por hardware. Solo funciona en GPUs que soportan MIG (A100, H100, H200, B200).

**Cuál elegir:**

| Si la pregunta dice... | Respuesta |
|---|---|
| Contenedores o pods, aislamiento garantizado | MIG |
| Máquinas virtuales, escritorios virtuales, diseñadores | vGPU |
| VMs y aislamiento por hardware | MIG + vGPU |
| La mayor cantidad de usuarios por GPU, sin necesidad de aislamiento | Time-slicing |
| Una VM necesita una GPU completa | Passthrough |
| Una T4 o L4 que se debe compartir | vGPU o time-slicing (no tienen MIG) |

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [CUDA: documentación](https://docs.nvidia.com/cuda/)
- [Triton Inference Server: guía de usuario](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html)
- [TensorRT: documentación](https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html)
- [NVIDIA NIM](https://developer.nvidia.com/nim)
- [NVIDIA NeMo](https://docs.nvidia.com/nemo-framework/user-guide/latest/overview.html)
- [Catálogo NGC](https://catalog.ngc.nvidia.com/)
- [NVIDIA Merlin](https://developer.nvidia.com/merlin)
- [NVIDIA Clara](https://www.nvidia.com/en-us/clara/)
- [NVIDIA Riva](https://developer.nvidia.com/riva)
- [NVIDIA Metropolis](https://developer.nvidia.com/metropolis)
- [NVIDIA MIG: guía de usuario](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/index.html)
- [NVIDIA vGPU: documentación](https://docs.nvidia.com/vgpu/)
- [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html)
- [Docker: qué es un contenedor](https://www.docker.com/resources/what-container/)
- [Khronos: OpenCL](https://www.khronos.org/opencl/)
- [Modular y Qualcomm: Same code, new silicon](https://www.modular.com/blog/modular-and-qualcomm-same-code-new-silicon)
- [Modular MAX](https://max.modular.com/)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Redes y datos](02-redes-y-datos.md) · **Siguiente:** [Operaciones](04-operaciones-y-monitoreo.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
