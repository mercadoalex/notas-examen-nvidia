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

## Base Command Manager (BCM)

**BCM (Base Command Manager)** es el software de NVIDIA para **construir, gestionar y vigilar un clúster completo**, desde los servidores sin sistema operativo hasta los trabajos que corren. Antes se llamaba **Bright Cluster Manager**; NVIDIA compró Bright y le cambió el nombre.

| Tarea | Qué hace BCM |
|---|---|
| Aprovisionar | Instala la imagen del sistema operativo en los nodos, de uno a miles |
| Configurar | Mantiene todos los nodos iguales: drivers, paquetes, red |
| Orquestar | Instala e integra **Slurm** o **Kubernetes**, y trabaja con **Run:ai** |
| Monitorear | Revisiones de salud, métricas en vivo y paneles listos de uso y cuellos de botella |
| Escalar | Enciende y apaga nodos según la demanda. **Cluster on Demand** crea un clúster completo en la nube pública y luego lo borra. |
| Hardware mixto | GPUs de NVIDIA, otros aceleradores, CPUs x86 y Arm, en una sola consola |

**Cómo se usa:**

| Interfaz | Qué es |
|---|---|
| Base View | Interfaz web para el día a día: salud, uso, paneles, asistentes de instalación |
| CLI (`cmsh`) | Línea de comandos completa, para scripts y automatización |
| API | Para integrar con otras herramientas |

**Licencia:**

| Opción | Qué incluye |
|---|---|
| Licencia gratuita | Hasta 8 aceleradores por sistema, en clústeres de cualquier tamaño. Sin soporte. NVIDIA dice que estas condiciones pueden cambiar. |
| NVIDIA AI Enterprise | BCM con soporte empresarial, más el catálogo de software de IA de NVIDIA |
| NVIDIA Mission Control | Todo lo de BCM, más herramientas para validar y operar una "fábrica de IA" completa |

**No confundas los dos "Base Command":**

| | Base Command Manager (BCM) | Base Command Platform |
|---|---|---|
| Qué es | Software que instalas en tu propio clúster | Servicio que NVIDIA aloja por ti |
| Para quién | Administradores del clúster | Equipos que mandan trabajos de entrenamiento, por ejemplo en DGX Cloud |
| Qué hace | Aprovisionar, configurar, monitorear, montar el planificador | Enviar trabajos, gestionar datasets, seguir experimentos |

**Dónde encaja con las demás herramientas:**

| Capa | Herramienta |
|---|---|
| Construir y operar el clúster completo | BCM (o Mission Control) |
| Planificar trabajos | Slurm, Kubernetes, Run:ai |
| Salud y métricas de las GPUs | DCGM |
| Gráficas | Prometheus y Grafana, o los paneles de BCM |

**Para el examen:** BCM no aparece por nombre en la lista oficial de temas, pero encaja en dos temas de Operaciones: "gestión y monitoreo del centro de datos de IA" y "orquestación del clúster y planificación de trabajos". "NVIDIA Base Command" también está en las lecturas sugeridas. Espera una o dos preguntas de alto nivel, del tipo "¿qué herramienta de NVIDIA aprovisiona, gestiona y monitorea un clúster de HPC e IA?". Los comandos de `cmsh` son poco probables en el nivel Associate.

## Errores XID

Mensajes de error del driver, con número. Se ven en `dmesg` y en DCGM.

| XID | Significado común |
|---|---|
| 13 | Error del programa en la GPU |
| 31 | Acceso malo a memoria |
| 48 | Error de memoria sin arreglo (ECC) |
| 79 | La GPU se cayó del bus. Drenar el nodo y revisar hardware. |

## Errores ECC

**ECC** (Error-Correcting Code: código de corrección de errores) es un sistema que **detecta y arregla errores en la memoria** de la GPU.

**Por qué hay errores:** la memoria guarda bits (unos y ceros). A veces un bit cambia solo, por radiación del espacio (rayos cósmicos), por calor o por el desgaste del chip. En un centro de datos con miles de GPUs pasa más de lo que parece, y un bit cambiado puede arruinar un entrenamiento de semanas sin que nadie lo note.

**Cómo funciona:** la memoria guarda bits extra de control junto a los datos. Al leer, compara los datos con esos bits y descubre si algo cambió. Es como anotar junto a un número de teléfono la suma de sus cifras: si una cifra cambia, la suma ya no cuadra.

| Caso | Qué pasa | Nombre |
|---|---|---|
| Cambia 1 bit | ECC lo detecta y lo arregla solo. El trabajo sigue. | Error **corregible** (SBE, single-bit error) |
| Cambian 2 bits | ECC lo detecta, pero no puede arreglarlo. El proceso que usaba esa memoria se detiene. | Error **no corregible** (DBE, double-bit error) |

**Qué haces:**

| Error | Gravedad | Acción |
|---|---|---|
| Corregible, de vez en cuando | Normal | Solo vigilar |
| Corregible, muchos y cada vez más | Aviso | La memoria se degrada. Planear revisar la GPU. |
| **No corregible** | **Grave** | **Drenar el nodo**, mover los trabajos, reiniciar la GPU y, si se repite, reemplazarla |

Desde la A100, la GPU puede apagar la fila de memoria dañada y usar una de repuesto (**row remapping**). Para aplicarlo hay que reiniciar la GPU.

**Dónde se ve:**

| Herramienta | Cómo |
|---|---|
| `nvidia-smi -q -d ECC` | Contadores de errores corregibles y no corregibles |
| DCGM | Vigila los contadores en todo el clúster y alerta |
| `dmesg` | Los errores no corregibles aparecen como XID 48 |

**Para el examen:** corregible se arregla solo y se vigila. No corregible es falla de hardware: **drenar el nodo y revisar o cambiar la GPU.**

**Regla para todos los errores de hardware:**

| Error | Qué haces |
|---|---|
| ECC no corregible (XID 48) | Drenar el nodo, revisar o cambiar la GPU |
| XID 79 (la GPU se cayó del bus) | Drenar el nodo, revisar el hardware |
| 90 °C y la GPU baja el reloj (thermal throttling) | Revisar el enfriamiento |

## MIG

> **Salió en el examen real:** "¿hasta cuántas veces se puede partir una GPU con MIG?" La respuesta es **7**. Una A100, H100, H200 o B200 se parte en **hasta 7 instancias** aisladas por hardware. Recuérdalo como "MIG = 7".

| Perfil MIG (A100 40 GB) | Cálculo | Memoria | Cuántas caben |
|---|---|---|---|
| 1g.5gb | 1/7 | 5 GB | 7 |
| 2g.10gb | 2/7 | 10 GB | 3 |
| 3g.20gb | 3/7 | 20 GB | 2 |
| 7g.40gb | 7/7 | 40 GB | 1 |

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

### Device plugin vs operador

No son lo mismo: **el operador instala al device plugin.**

| Pieza | Qué es | Qué hace |
|---|---|---|
| **Device plugin** | Un pod pequeño que corre en **cada nodo** con GPU | Le dice a Kubernetes "este nodo tiene 8 GPUs" (`nvidia.com/gpu: 8`) y entrega una GPU a cada contenedor que la pide |
| **Operador** (GPU Operator) | Un programa que **instala y cuida** otros programas en el clúster | Instala en cada nodo el driver, el container toolkit, el device plugin, DCGM Exporter y el MIG Manager, y los mantiene al día |
| **HPA** | Horizontal Pod Autoscaler | Crea más copias de un pod cuando sube la carga. No sabe nada de GPUs. |

| La imagen | La parte real |
|---|---|
| El encargado de un edificio que instala la portería, la luz y el agua | GPU Operator |
| El portero que dice cuántos lugares libres hay y los asigna | Device plugin |
| Un vecino que pide un lugar | Un pod que pide `nvidia.com/gpu: 1` |

**Por qué el pod queda en Pending sin device plugin:** Kubernetes no sabe que el nodo tiene GPUs, así que no tiene dónde ponerlo.

## Slurm vs Kubernetes

| | Slurm | Kubernetes |
|---|---|---|
| Para | Trabajos por lotes de HPC (High Performance Computing: cómputo de alto rendimiento) | Servicios y contenedores |
| Comando de cola | `squeue` | `kubectl get pods` |

Pueden usarse juntos. Salió solo una pregunta.

## Lectura o escritura: el patrón de acceso al entrenar

> **Esta pregunta salió dos veces en el examen real.** La respuesta: entrenar una red neuronal es sobre todo **lectura (read access, read-intensive)**.

**Por qué:** en cada época, el modelo vuelve a leer **todo** el dataset. Con 100 épocas, lee los mismos datos 100 veces. Cada GPU pide datos sin parar y en orden mezclado (acceso aleatorio). La escritura es poca y llega en golpes.

| Qué pasa al entrenar | Tipo de acceso | Cuánto |
|---|---|---|
| Leer el dataset en cada época | **Lectura** | **Muchísimo**, todo el tiempo |
| Guardar checkpoints | Escritura | Archivos grandes, de vez en cuando (en ráfagas) |
| Escribir logs y métricas | Escritura | Muy poco |
| Reanudar tras un fallo | Lectura | Una lectura grande del checkpoint |

**Regla corta:** el entrenamiento **lee mucho y escribe poco**. El almacenamiento debe dar **mucho rendimiento de lectura**, y también aguantar las ráfagas de escritura de los checkpoints.

**Cómo cambia en cada paso del flujo de IA:**

| Paso | Acceso dominante |
|---|---|
| Preparar datos | Lectura y escritura (lee lo crudo, escribe lo limpio) |
| **Entrenar** | **Lectura** |
| Guardar checkpoints | Escritura en ráfagas |
| Inferencia | Lectura del modelo al arrancar; después casi todo es cálculo |

**Si la pregunta dice:**

| Frase | Respuesta |
|---|---|
| "¿Qué patrón de I/O tiene el entrenamiento?" | Mucha lectura (read-intensive) |
| "Las GPUs esperan datos del disco" | Mejorar la lectura: almacenamiento paralelo, GPUDirect Storage, DALI |
| "Muchos nodos leen el mismo dataset" | Sistema de archivos paralelo compartido (Lustre, GPFS) |
| "Hay pausas al guardar el modelo" | Mejorar la escritura de los checkpoints |

**Modos de acceso de los volúmenes en Kubernetes** (otro sentido de "read" y "write"): el dataset suele montarse en ROX o RWX, y los checkpoints compartidos en RWX.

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
- [NVIDIA Base Command Manager](https://www.nvidia.com/en-us/data-center/base-command/manager/)
- [Base Command Manager: documentación](https://docs.nvidia.com/base-command-manager/)

*Enlaces revisados el 2026-12-25. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Software](03-software-nvidia.md) · **Siguiente:** [IA](05-fundamentos-de-ia.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
