# Software de NVIDIA

## CUDA

Plataforma para programar GPUs. Trae librerías.

| Librería | Para qué |
|---|---|
| cuDNN | Redes neuronales |
| cuBLAS | Matrices |
| NCCL | Comunicación entre GPUs (all-reduce) |
| TensorRT | Inferencia rápida |
| cuDF, cuML (RAPIDS) | Datos y aprendizaje automático en GPU |
| DALI | Carga y preparación de datos |
| cuFile | API de GPUDirect Storage |

El driver y la versión de CUDA deben combinar.

## CUDA vs Triton

![De la petición a la GPU: Triton, TensorRT, CUDA, driver y GPU](../infografias/pila-de-software.png)

| | CUDA | Triton Inference Server |
|---|---|---|
| Capa | Base, cerca de la GPU | Encima, cerca del usuario |
| Hace | Ejecuta cálculos en la GPU | Recibe peticiones y las reparte |
| Ejemplo | cuDNN, PyTorch | Dynamic batching, varios modelos |

Cadena: usuario → Triton → modelo (TensorRT, PyTorch, ONNX) → CUDA → GPU.

## TensorRT

Optimiza un modelo para inferencia (FP8 / INT8). No es para entrenar.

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
| vGPU | Software en el hipervisor. Reparte una GPU entre VMs. Requiere licencia. | Alto |
| MIG | Hardware. Parte la GPU en hasta 7 instancias. | Muy alto |
| Time-slicing | Turnos | Bajo |
| Passthrough | Una GPU entera a una VM | Total |

Productos vGPU: vCS (cómputo e IA), vWS (estación gráfica), vPC (escritorios), vApps.
Hipervisores: VMware vSphere, KVM, Citrix, Nutanix.
