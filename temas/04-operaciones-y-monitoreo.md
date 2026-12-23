# Operaciones y monitoreo

## Herramientas

| Herramienta | Qué mira | Nivel |
|---|---|---|
| `nvidia-smi` | Estado rápido de la GPU. Es un comando (System Management Interface). | Un nodo |
| NVML | Librería base de gestión. `nvidia-smi` y DCGM se apoyan en ella. `pynvml` en Python. | API |
| DCGM | Data Center GPU Manager. Salud, métricas, diagnóstico (`dcgmi diag`). | Clúster |
| DCGM Exporter | Publica métricas para Prometheus (puerto 9400). Lo instala el GPU Operator. | Clúster |
| Prometheus + Grafana | Guardar y graficar | Clúster |
| Nsight Systems | Línea de tiempo de CPU, GPU y red | Aplicación |
| Nsight Compute | Detalle de un kernel de GPU | Aplicación |
| UFM | Red InfiniBand | Red |
| NetQ | Switches Ethernet | Red |
| Base Command, Mission Control | Gestión del clúster DGX | Clúster |

| Quiero saber | Uso |
|---|---|
| ¿Está sana la GPU? | DCGM |
| ¿Cómo va en el tiempo? | Prometheus y Grafana |
| ¿Por qué va lento mi programa? | Nsight |
| ¿Cómo está la red? | UFM o NetQ |

Comandos útiles: `nvidia-smi`, `nvidia-smi topo -m`, `nvidia-smi mig -lgi`, `nvidia-smi -pm 1` (modo persistencia).

## Errores XID

Mensajes de error del driver, con número. Se ven en `dmesg` y en DCGM.

| XID | Significado común |
|---|---|
| 13 | Error del programa en la GPU |
| 31 | Acceso malo a memoria |
| 48 | Error de memoria sin arreglo (ECC) |
| 79 | La GPU se cayó del bus. Drenar el nodo y revisar hardware. |

## MIG

Hasta 7 partes en A100 y H100 (la A100 tiene 7 bloques de cálculo). Se activa por GPU y luego se crean instancias (`nvidia-smi mig -cgi 1g.5gb -C`). Por Kubernetes: MIG Manager del GPU Operator.

## Kubernetes

![Entrenamiento e inferencia en Kubernetes](../infografias/flujo-entrenamiento-inferencia.png)

| Pieza | Función |
|---|---|
| GPU Operator | Instala driver, container toolkit, device plugin |
| Device plugin | Anuncia `nvidia.com/gpu`. Sin él, el pod queda Pending. |
| DCGM Exporter | Métricas |
| Kueue, Volcano, Run:ai | Colas de trabajos (opcionales) |
| Kubeflow Training Operator | PyTorchJob |
| HPA | Escala los pods de inferencia |
| KServe | Servir modelos (opcional) |

Para actualizar un driver: drenar el nodo, actualizar, devolverlo al clúster.

## Slurm vs Kubernetes

| | Slurm | Kubernetes |
|---|---|---|
| Para | Trabajos por lotes de HPC | Servicios y contenedores |
| Comando de cola | `squeue` | `kubectl get pods` |

Pueden usarse juntos. Salió solo una pregunta.

## Permisos de lectura y escritura

| Qué | Patrón |
|---|---|
| Datos de entrenamiento | Lectura. Mucha y frecuente. |
| Checkpoints | Escritura en ráfagas |
| Reanudar | Lectura grande del checkpoint |

| Modo en Kubernetes | Significado |
|---|---|
| ReadOnlyMany (ROX) | Muchos nodos leen |
| ReadWriteMany (RWX) | Muchos nodos leen y escriben |
| ReadWriteOnce (RWO) | Un nodo lee y escribe |

## Monitoreo del sistema y del modelo

| Lado | Qué vigila |
|---|---|
| Sistema | GPU, red, memoria, errores, latencia |
| Modelo | Exactitud, deriva de datos (herramientas como MLflow, Evidently) |

## Scheduling y fallos

- Entrenamiento largo: checkpoints periódicos.
- Inferencia: réplicas.
- Thermal throttling: la GPU baja el reloj por calor.
- ECC no corregible: drenar el nodo y revisar o reemplazar la GPU.
