# Operaciones y monitoreo

<!-- nav -->
[Inicio](../README.md) · [Historia](00-la-historia-completa.md) · [Resumen](07-resumen-una-pagina.md) · [Infraestructura](01-infraestructura.md) · [Redes y datos](02-redes-y-datos.md) · [Software](03-software-nvidia.md) · **Operaciones** · [IA](05-fundamentos-de-ia.md) · [Siglas](06-siglas.md) · [Preguntas: infraestructura](../preguntas/01-infraestructura.md) · [Preguntas: IA](../preguntas/02-conocimientos-de-ia.md) · [Preguntas: operaciones](../preguntas/03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

> **En la historia:** capítulos 6 y 9 de `00-la-historia-completa.md`. Cuando el clúster ya existe, hay que organizar quién usa qué (Slurm (planificador que reparte trabajos por lotes en un clúster), Kubernetes (sistema que organiza y reparte contenedores en muchos servidores), GPU (Graphics Processing Unit: chip con miles de núcleos que hace muchos cálculos a la vez) Operator) y mantenerlo sano (DCGM (Data Center GPU Manager), Prometheus (sistema que guarda métricas), errores XID (código de error que el driver de NVIDIA escribe cuando la GPU falla)). Esta es el área más chica del examen (22%), pero casi todo son casos de "¿qué haces cuando algo falla?".

## Herramientas

| Herramienta | Qué mira | Nivel |
|---|---|---|
| `nvidia-smi` | Estado rápido de la GPU. Es un comando (System Management Interface). | Un nodo |
| NVML (NVIDIA Management Library: librería para consultar y gestionar GPUs) | Librería base de gestión. `nvidia-smi` y DCGM se apoyan en ella. `pynvml` en Python. | API |
| DCGM | Data Center GPU Manager. Salud, métricas, diagnóstico (`dcgmi diag`). | Clúster |
| DCGM Exporter | Publica métricas para Prometheus (puerto 9400). Lo instala el GPU Operator. | Clúster |
| Prometheus + Grafana (herramienta que dibuja gráficas) | Guardar y graficar | Clúster |
| Nsight Systems | Línea de tiempo de CPU (Central Processing Unit), GPU y red | Aplicación |
| Nsight Compute | Detalle de un kernel de GPU | Aplicación |
| UFM (Unified Fabric Manager: gestiona la red InfiniBand) | Red InfiniBand (red de alto rendimiento y baja latencia para clústeres) | Red |
| NetQ | Switches Ethernet | Red |
| Base Command, Mission Control | Gestión del clúster DGX (línea de servidores de IA de NVIDIA, listos para usar) | Clúster |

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

Hasta 7 partes en A100 y H100 (la A100 tiene 7 bloques de cálculo). Se activa por GPU y luego se crean instancias (`nvidia-smi mig -cgi 1g.5gb -C`). Por Kubernetes: MIG (Multi-Instance GPU: parte una GPU en instancias aisladas) Manager del GPU Operator.

## Kubernetes

![Entrenamiento e inferencia en Kubernetes](../infografias/flujo-entrenamiento-inferencia.png)

| Pieza | Función |
|---|---|
| GPU Operator | Instala driver, container toolkit, device plugin |
| Device plugin | Anuncia `nvidia.com/gpu`. Sin él, el pod queda Pending. |
| DCGM Exporter | Métricas |
| Kueue, Volcano, Run:ai | Colas de trabajos (opcionales) |
| Kubeflow Training Operator | PyTorchJob |
| HPA (Horizontal Pod Autoscaler: crea más réplicas cuando sube la carga) | Escala los pods de inferencia |
| KServe | Servir modelos (opcional) |

Para actualizar un driver: drenar el nodo, actualizar, devolverlo al clúster.

## Slurm vs Kubernetes

| | Slurm | Kubernetes |
|---|---|---|
| Para | Trabajos por lotes de HPC (High Performance Computing: cómputo de alto rendimiento) | Servicios y contenedores |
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

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA DCGM: documentación](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)
- [NVIDIA GPU Operator: documentación](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)
- [NVIDIA MIG: guía de usuario](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/index.html)
- [Kubernetes: documentación](https://kubernetes.io/docs/home/)
- [Slurm Workload Manager: visión general](https://slurm.schedmd.com/overview.html)
- [NVML: librería de gestión](https://developer.nvidia.com/management-library-nvml)
- [nvidia-smi](https://developer.nvidia.com/system-management-interface)
- [DCGM Exporter (GitHub)](https://github.com/NVIDIA/dcgm-exporter)
- [Errores XID de NVIDIA](https://docs.nvidia.com/deploy/xid-errors/index.html)
- [Nsight Systems](https://developer.nvidia.com/nsight-systems)
- [Kubernetes: device plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/)
- [Kubernetes: taints y tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/)
- [Kubernetes: ResourceQuota](https://kubernetes.io/docs/concepts/policy/resource-quotas/)
- [Kubernetes: HPA](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
- [Kueue](https://kueue.sigs.k8s.io/)
- [Prometheus: introducción](https://prometheus.io/docs/introduction/overview/)
- [Grafana: documentación](https://grafana.com/docs/)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Software](03-software-nvidia.md) · **Siguiente:** [IA](05-fundamentos-de-ia.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
