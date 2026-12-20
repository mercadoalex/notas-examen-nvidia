# Banco de preguntas (estilo examen)

Respuestas al final de cada bloque. Las preguntas son de práctica, no del examen real.

## Infraestructura

1. Un clúster de 4 DGX H100 entrena un LLM. Al pasar de 1 a 4 nodos casi no baja el tiempo por paso. `nvidia-smi` muestra GPUs sanas. ¿Qué revisas primero?
   - A) Python  B) Red entre nodos (InfiniBand y NCCL)  C) Tamaño del lote  D) BIOS
2. ¿Qué chip permite que 8 GPUs de un DGX hablen todas con todas a máxima velocidad?
   - A) NVSwitch  B) BlueField  C) ConnectX  D) Grace
3. ¿Qué lleva un rack GB200 NVL72?
   - A) 8 GPUs y 2 CPUs  B) 36 CPUs Grace y 72 GPUs Blackwell en un dominio NVLink  C) 72 CPUs y 8 GPUs  D) 72 servidores sueltos
4. Un equipo migra contenedores a servidores con Grace y uno x86 falla al arrancar. ¿Por qué?
   - A) Grace es Arm y necesita imágenes aarch64  B) Falta MIG  C) Falta InfiniBand  D) Disco lento
5. Una empresa de autos autónomos entrena con petabytes de datos de manejo. ¿Qué infraestructura elige?
   - A) Jetson  B) DGX SuperPOD con InfiniBand  C) Laptop RTX  D) DRIVE Orin

Respuestas: 1-B, 2-A, 3-B, 4-A, 5-B

## Redes y datos

1. Una red RoCE pierde paquetes con carga alta. ¿Qué configuras?
   - A) MIG  B) PFC y ECN  C) Más GPUs  D) TensorRT
2. El entrenamiento multinodo es lento y la CPU se ocupa copiando datos de red a la GPU. ¿Qué activas?
   - A) GPUDirect RDMA  B) MIG  C) Time-slicing  D) TensorRT
3. Las GPUs esperan datos del almacenamiento NVMe y la CPU está saturada. ¿Qué ayuda?
   - A) GPUDirect Storage  B) MIG  C) Time-slicing  D) TensorRT
4. Una red InfiniBand nueva no sube. ¿Qué falta?
   - A) Subnet Manager en ejecución  B) Módulo MIG  C) Licencia vGPU  D) Contenedor
5. ¿Qué módulo se carga para GPUDirect RDMA?
   - A) nvidia-peermem  B) nvidia-fs  C) nvidia-uvm  D) nvme
6. Un proveedor de nube quiere aislar red y seguridad del código de sus clientes. ¿Qué usa?
   - A) DPU BlueField  B) GPU más grande  C) NVLink  D) TensorRT

Respuestas: 1-B, 2-A, 3-A, 4-A, 5-A, 6-A

## Software y productos

1. Quieres servir 3 modelos (PyTorch, ONNX, TensorRT) en un solo servicio con agrupación de peticiones. ¿Qué usas?
   - A) CUDA  B) Triton Inference Server  C) NCCL  D) DCGM
2. Una tienda quiere recomendar productos con GPU, de datos a servicio. ¿Qué framework?
   - A) Merlin  B) Riva  C) Clara  D) Omniverse
3. Un hospital quiere detectar tumores en tomografías. ¿Qué plataforma?
   - A) Clara  B) Riva  C) Merlin  D) Metropolis
4. Un centro de llamadas quiere transcribir en tiempo real. ¿Qué usa?
   - A) Riva  B) Metropolis  C) Merlin  D) Clara
5. Un fabricante quiere un gemelo digital 3D de su planta. ¿Qué usa?
   - A) Omniverse  B) Riva  C) Clara  D) Merlin

Respuestas: 1-B, 2-A, 3-A, 4-A, 5-A

## Operaciones y monitoreo

1. Quieres graficar métricas de GPU de un clúster Kubernetes en Grafana. ¿Qué combinación?
   - A) DCGM Exporter + Prometheus  B) TensorRT + Triton  C) NCCL + Slurm  D) cuDNN + DALI
2. Un pod con `nvidia.com/gpu: 1` queda en Pending y el device plugin está en CrashLoopBackOff. ¿Qué haces?
   - A) Reinstalar Kubernetes  B) Revisar logs del device plugin y el driver del nodo  C) Subir memoria del pod  D) Cambiar imagen
3. Un entrenamiento pasa tiempo esperando en CPU y red, no en GPU. ¿Qué herramienta usas?
   - A) Nsight Systems  B) TensorRT  C) MIG  D) NGC
4. DCGM reporta XID 79 en una GPU. ¿Qué haces?
   - A) Reinicias el pod  B) Drenas el nodo y revisas el hardware  C) Bajas el lote  D) Nada
5. Veinte usuarios comparten pocas A100 y uno saturó la GPU. Necesitas aislamiento garantizado. ¿Qué configuras?
   - A) Time-slicing  B) MIG  C) Más CPUs  D) Límite de disco
6. Un servicio de inferencia recibe muchas peticiones pequeñas. ¿Qué función de Triton sube el rendimiento?
   - A) Dynamic batching  B) Entrenamiento distribuido  C) MIG  D) Checkpointing

Respuestas: 1-A, 2-B, 3-A, 4-B, 5-B, 6-A

## Fundamentos de IA

1. Un modelo tiene 99% de exactitud en entrenamiento y 70% con datos nuevos. ¿Qué pasa?
   - A) Underfitting  B) Overfitting. Usar más datos, regularización o early stopping.  C) Deriva de datos  D) Cuantización
2. Un chatbot debe usar datos internos que cambian cada día, sin reentrenar. ¿Qué técnica?
   - A) RAG  B) Reentrenar cada noche  C) Subir la temperatura  D) MIG
3. Un equipo ajusta el modelo mirando el conjunto de prueba muchas veces. En producción rinde peor. ¿Qué falló?
   - A) Poca GPU  B) El conjunto de prueba se filtró al ajuste  C) INT8  D) Faltó RAG
4. Un modelo en producción empeora porque los datos reales cambiaron. ¿Qué es y qué haces?
   - A) Overfitting  B) Deriva de datos. Monitorear y reentrenar.  C) Cuantización  D) Latencia
5. Una cámara en una fábrica detecta defectos al instante y la red es inestable. ¿Dónde corre el modelo?
   - A) Nube  B) Borde  C) SuperPOD  D) Otra región

Respuestas: 1-B, 2-A, 3-B, 4-B, 5-B

## Virtualización

1. 40 VMs de estudiantes comparten 5 GPUs. ¿Qué usa?
   - A) NVIDIA vGPU  B) NVLink  C) NVSwitch  D) GPUDirect
2. ¿Qué diferencia a MIG de vGPU?
   - A) MIG divide por hardware. vGPU divide por software en el hipervisor.  B) Son lo mismo  C) MIG necesita licencia  D) vGPU solo en la nube
3. Un equipo necesita el rendimiento total de una GPU dentro de una VM. ¿Qué elige?
   - A) Passthrough  B) Time-slicing  C) DPU  D) Switch

Respuestas: 1-A, 2-A, 3-A
