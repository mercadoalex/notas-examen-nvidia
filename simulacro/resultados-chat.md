# Resultados de los simulacros en el chat

Rondas hechas en el chat antes del examen. Las preguntas están en los archivos de `preguntas/`, en la sección "Preguntas de los simulacros del chat", y también entran en `simulacro.html`.

## Notas por ronda

| Ronda | Nota | Preguntas en el banco |
|---|---|---|
| 1 | 9/10 | INF-41 a INF-44, IA-40 a IA-43, OPS-33 y OPS-34 |
| 2 | 7/10 | IA-44 a IA-48, INF-45 a INF-47, OPS-35 y OPS-36 |
| Corta (temas débiles) | 4/5 | IA-49, IA-50, INF-48 a INF-50 |
| 3 | 7/10 | IA-51 a IA-55, INF-51, INF-52, OPS-37 a OPS-39 |
| Frameworks y CUDA | 4/5 | IA-56 a IA-59, OPS-40 |
| GPUs + IA | 10/10 | INF-53 a INF-57, IA-60 a IA-63 |
| 4 | 8/10 | IA-64 a IA-68, INF-58, INF-59, OPS-41 a OPS-43 |
| Final (general, 15) | 13/15 | INF-60 a INF-65, IA-69 a IA-74, OPS-44 a OPS-46 |
| Último (general, 15) | 13/15 | INF-66 a INF-71, IA-75 a IA-80, OPS-47 a OPS-49 |
| **Total** | **75/90 (83%)** | |

## Fallos y la regla para no repetirlos

| Pregunta | Tema | Regla |
|---|---|---|
| IA-43 y IA-55 | Underfitting | Los dos errores altos: empujar al modelo (más capacidad, ajustar la tasa). Dropout es para overfitting. |
| IA-45 | Tipos de aprendizaje | Con etiquetas es supervisado. Con premios es refuerzo. |
| INF-45 | Velocidad baja de InfiniBand | Cable, transceptor y negociación del puerto |
| INF-47 | GH200 | Memoria coherente por NVLink-C2C. No quita la red. |
| INF-50 | Enlace Grace y GPU | NVLink-C2C, no Ethernet |
| IA-52 | Modelo para imágenes | CNN. k-means agrupa, no clasifica imágenes. |
| IA-54 | Datos en tablas | RAPIDS (cuDF, cuML). Riva es voz. |
| IA-58 | Comunicación entre GPUs | NCCL. cuBLAS y cuDNN trabajan dentro de una GPU. |
| IA-66 | Tasa de aprendizaje | Pérdida que salta: bajar la tasa. Pérdida muy lenta: subirla. |
| OPS-43 | ECC no corregible | Falla de hardware: drenar el nodo y revisar o cambiar la GPU |
| INF-65 | NVSwitch vs ConnectX | Dentro del servidor entre GPUs: NVSwitch. Entre servidores: ConnectX. |
| IA-73 | RAG vs fine-tuning | "Sin reentrenar" es RAG. Fine-tuning es reentrenar. |
| OPS-47 | Device plugin vs HPA | El device plugin anuncia las GPUs. HPA escala réplicas. |
| OPS-49 | vGPU | Software en el hipervisor, con licencia. Por hardware es MIG. |

## Por área

| Área | Fortaleza |
|---|---|
| Infraestructura | Firme |
| Operaciones | Firme. Repasar errores de hardware. |
| Conocimientos de IA | La más débil al inicio; mejoró en las últimas rondas |
