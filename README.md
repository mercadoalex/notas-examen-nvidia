# Notas para NVIDIA-Certified Associate: AI Infrastructure and Operations (NCA-AIIO)

Notas de estudio en español. Creadas con Kiro Crew.

## Estructura

| Carpeta o archivo | Contenido |
|---|---|
| [`temas/07-resumen-una-pagina.md`](temas/07-resumen-una-pagina.md) | Resumen de una página para el repaso final |
| [`temas/00-la-historia-completa.md`](temas/00-la-historia-completa.md) | **Empieza aquí.** El hilo que une todos los temas, en forma de historia |
| [`temas/01-infraestructura.md`](temas/01-infraestructura.md) | GPUs, NVLink, PCIe, Grace, DGX, SuperPOD, energía |
| [`temas/02-redes-y-datos.md`](temas/02-redes-y-datos.md) | InfiniBand, RoCE, PFC/ECN, RDMA, GPUDirect, DPU, Magnum IO |
| [`temas/03-software-nvidia.md`](temas/03-software-nvidia.md) | CUDA, Triton, TensorRT, NGC, productos por industria |
| [`temas/04-operaciones-y-monitoreo.md`](temas/04-operaciones-y-monitoreo.md) | DCGM, NVML, Nsight, Kubernetes, Slurm, MIG, vGPU |
| [`temas/05-fundamentos-de-ia.md`](temas/05-fundamentos-de-ia.md) | Overfitting, datos, ciclo de vida, borde vs nube |
| [`temas/06-siglas.md`](temas/06-siglas.md) | Cuadro de siglas para memorizar |
| [`preguntas/01-infraestructura.md`](preguntas/01-infraestructura.md) | 73 preguntas (INF-01 a INF-73) |
| [`preguntas/02-conocimientos-de-ia.md`](preguntas/02-conocimientos-de-ia.md) | 80 preguntas (IA-01 a IA-80) |
| [`preguntas/03-operaciones.md`](preguntas/03-operaciones.md) | 49 preguntas (OPS-01 a OPS-49) |

Progreso: 202 preguntas (73 infraestructura, 80 conocimientos de IA, 49 operaciones). Incluye las 89 preguntas de los simulacros hechos en el chat.

Simulacro con tiempo: abre `simulacro/simulacro.html` en el navegador. Lo genera `simulacro/generar_simulacro.py` a partir de los archivos de `preguntas/`.

Resultados de los simulacros en el chat y los fallos a repasar: [`simulacro/resultados-chat.md`](simulacro/resultados-chat.md).
| [`infografias/`](infografias/) | Infografías (guardar aquí las imágenes para Medium) |

## Áreas del examen (aproximado, confirmar en la página oficial)

| Área | Peso |
|---|---|
| Infraestructura de IA | ~40% |
| Conocimientos esenciales de IA | ~38% |
| Operaciones de IA | ~22% |

## Imágenes

Los diagramas están en `infografias/` (SVG y PNG). Los genera `infografias/generar_imagenes.py`.

![Entrenamiento e inferencia en Kubernetes](infografias/flujo-entrenamiento-inferencia.png)

![Qué conecta qué](infografias/enlaces.png)

## Temas que salieron en el examen real

Anotados por quien lo presentó el 2026-12-16.

| Tema | Estado de repaso |
|---|---|
| Infraestructura y hardware (coche autónomo, producto por caso de uso) | Mucho. Repasar. |
| InfiniBand | Repasar más |
| GPUDirect (RDMA, Storage, P2P) | Repasar |
| NVLink | Repasar |
| PCIe | Repasar |
| CPU Grace | Repasar |
| NVIDIA Merlin | Repasar |
| RoCE | Repasar |
| CUDA vs Triton | Repasar |
| Borde vs nube | Repasar |
| Monitoreo además de DCGM | Repasar |
| Virtualización (vGPU, MIG) | Repasar |
| Clara (salud) | Repasar |
| Magnum IO | Repasar |
| DPU (para qué sirve) | Repasar |
| Lectura o escritura al entrenar (salió dos veces) | Repasar: es sobre todo lectura |
| Slurm vs Kubernetes | Una sola pregunta |
| Cuántas partes da MIG | Respuesta: hasta 7 |

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)
- [Kubernetes: documentación](https://kubernetes.io/docs/home/)
- [Slurm Workload Manager: visión general](https://slurm.schedmd.com/overview.html)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*
<!-- /fuentes -->
