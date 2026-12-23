# Notas para NVIDIA-Certified Associate: AI Infrastructure and Operations (NCA-AIIO)

Notas de estudio en español. Creadas con Kiro Crew.

## Estructura

| Carpeta o archivo | Contenido |
|---|---|
| `temas/00-la-historia-completa.md` | **Empieza aquí.** El hilo que une todos los temas, en forma de historia |
| `temas/01-infraestructura.md` | GPUs, NVLink, PCIe, Grace, DGX, SuperPOD, energía |
| `temas/02-redes-y-datos.md` | InfiniBand, RoCE, PFC/ECN, RDMA, GPUDirect, DPU, Magnum IO |
| `temas/03-software-nvidia.md` | CUDA, Triton, TensorRT, NGC, productos por industria |
| `temas/04-operaciones-y-monitoreo.md` | DCGM, NVML, Nsight, Kubernetes, Slurm, MIG, vGPU |
| `temas/05-fundamentos-de-ia.md` | Overfitting, datos, ciclo de vida, borde vs nube |
| `temas/06-siglas.md` | Cuadro de siglas para memorizar |
| `preguntas/01-infraestructura.md` | 40 preguntas (INF-01 a INF-40) |
| `preguntas/02-conocimientos-de-ia.md` | 39 preguntas (IA-01 a IA-39) |
| `preguntas/03-operaciones.md` | 32 preguntas (OPS-01 a OPS-32) |

Progreso: 111 preguntas (40 infraestructura, 39 conocimientos de IA, 32 operaciones).

Simulacro con tiempo: abre `simulacro/simulacro.html` en el navegador. Lo genera `simulacro/generar_simulacro.py` a partir de los archivos de `preguntas/`.
| `infografias/` | Infografías (guardar aquí las imágenes para Medium) |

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
| Permisos de lectura y escritura en entrenamiento | Repasar |
| Slurm vs Kubernetes | Una sola pregunta |
