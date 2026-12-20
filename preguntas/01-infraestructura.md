# Infraestructura (18 preguntas)

Preguntas originales de práctica. Respuesta y razón debajo de cada una.

### INF-01
¿Qué tecnología conecta GPUs entre sí dentro de un servidor con alto ancho de banda?

- A) PCIe Gen3
- B) Ethernet 1 GbE
- C) SATA
- D) NVLink

**Respuesta: D.** NVLink une GPUs dentro del servidor, mucho más rápido que PCIe.
*PCIe = Peripheral Component Interconnect Express, el bus que une la CPU con la GPU, la tarjeta de red y el SSD.*

### INF-02
¿Qué red se usa con más frecuencia para entrenar en clústeres de GPU, con baja latencia y RDMA?

- A) Wi-Fi
- B) Token Ring
- C) InfiniBand
- D) Fibre Channel

**Respuesta: C.** InfiniBand da baja latencia y RDMA entre nodos.
*RDMA = Remote Direct Memory Access: un equipo lee la memoria de otro sin usar la CPU.*

### INF-03
¿Para qué sirve una DPU BlueField?

- A) Entrenar modelos
- B) Descargar a la CPU tareas de red, seguridad y almacenamiento
- C) Dibujar gráficos
- D) Enfriar el servidor

**Respuesta: B.** La DPU es un chip con núcleos y red propios, dentro de una tarjeta. La CPU queda libre para las aplicaciones.
*DPU = Data Processing Unit. NVIDIA la llama BlueField y se programa con DOCA.*

### INF-04
¿Qué es MIG (Multi-Instance GPU)?

- A) Dividir una GPU en instancias aisladas con memoria y cómputo propios
- B) Unir varias GPUs en una
- C) Un tipo de cable
- D) Un modo de bajo consumo

**Respuesta: A.** MIG parte una GPU física en varias GPUs pequeñas y aisladas.

### INF-05
Un trabajo de entrenamiento en 8 nodos escala mal. NVLink dentro del nodo funciona bien. ¿Qué revisas primero?

- A) La versión de Python
- B) El ancho de banda y la configuración de InfiniBand entre nodos (NCCL)
- C) El tamaño del disco local
- D) El color del tema de Jupyter

**Respuesta: B.** Si un nodo va bien y varios van mal, falla la red entre nodos.
*NCCL = NVIDIA Collective Communications Library (se dice "nickel"): coordina la comunicación entre GPUs.*

### INF-06
Quieres compartir una A100 entre 7 usuarios con aislamiento de hardware. ¿Qué usas?

- A) Time-slicing
- B) MPS
- C) vGPU sin licencia
- D) MIG

**Respuesta: D.** MIG parte una GPU en partes aisladas. Time-slicing y MPS no aíslan por hardware.
*La A100 es una GPU de NVIDIA para centros de datos (arquitectura Ampere).*

### INF-07
¿Qué ventaja da GPUDirect RDMA?

- A) Cifra la memoria
- B) Sube el reloj de la GPU
- C) La tarjeta de red lee y escribe la memoria de la GPU sin pasar por la CPU
- D) Comprime los datos

**Respuesta: C.** Quita las copias por la CPU y baja la latencia entre servidores.

### INF-08
¿Qué es un DGX SuperPOD?

- A) Un clúster grande de DGX con diseño probado por NVIDIA
- B) Una GPU de juegos
- C) Un solo servidor
- D) Un switch

**Respuesta: A.** NVIDIA da el plano completo: servidores, red, almacenamiento y software.
*DGX = línea de servidores de NVIDIA hechos para IA.*

### INF-09
¿Qué marca de tarjeta es la DPU de NVIDIA?

- A) GeForce
- B) Quadro
- C) Jetson
- D) BlueField

**Respuesta: D.** BlueField es la DPU. GeForce y Quadro son GPUs gráficas. Jetson es para el borde.

### INF-10
Un servidor Dell usa la placa de 8 GPUs de NVIDIA. ¿Cómo se llama esa placa?

- A) DGX
- B) HGX
- C) NIM
- D) NGC

**Respuesta: B.** HGX es la placa que usan otras marcas. DGX es el servidor de NVIDIA.

### INF-11
¿Cuántas partes MIG da una A100 como máximo?

- A) 2
- B) 4
- C) 7
- D) 16

**Respuesta: C.** El chip tiene 7 bloques de cálculo (GPCs) y 8 de memoria. Cada parte usa al menos un bloque de cálculo.

### INF-12
En un SuperPOD, ¿por qué hay una red de almacenamiento separada de la red de cómputo?

- A) Para que el tráfico de datos no estorbe el tráfico entre GPUs
- B) Es más barata
- C) Para usar Wi-Fi
- D) Porque InfiniBand no admite almacenamiento

**Respuesta: A.** Evita que la carga de datos compita con el tráfico entre GPUs.

### INF-13
Un proveedor de nube multiusuario quiere que el plano de red y seguridad quede aislado del código de los clientes. ¿Qué componente NVIDIA lo permite?

- A) Una GPU más grande
- B) cuDNN
- C) NGC
- D) DPU BlueField

**Respuesta: D.** La DPU separa la infraestructura de la carga del cliente.

### INF-14
Un equipo planea instalar servidores DGX en un centro de datos que ya existe. ¿Qué revisa antes de comprar?

- A) El color del rack
- B) Potencia por rack, enfriamiento y red disponibles
- C) Solo el precio de la licencia
- D) El número de usuarios de Wi-Fi

**Respuesta: B.** Un DGX consume mucha energía y calor. Ese es el límite real.

### INF-15
Un centro de datos quiere usar Ethernet (no InfiniBand) para entrenar IA, con buen rendimiento y poca pérdida de paquetes. ¿Qué plataforma de NVIDIA elige?

- A) BlueField solamente
- B) DGX Station
- C) Spectrum-X
- D) cuDNN

**Respuesta: C.** Spectrum-X es Ethernet hecho para IA: switches Spectrum-4 y tarjetas BlueField-3 o SuperNIC. Reduce la pérdida de paquetes y reparte bien el tráfico.

### INF-16
¿Qué es NVIDIA Grace?

- A) Una CPU Arm de NVIDIA para centros de datos, unida a la GPU por NVLink-C2C
- B) Una GPU de juegos
- C) Un tipo de memoria SSD
- D) Un software de monitoreo

**Respuesta: A.** En Grace Hopper (GH200) y Grace Blackwell (GB200), la CPU se une a la GPU por NVLink-C2C, con mucho más ancho de banda que PCIe. Como es Arm, los contenedores deben ser aarch64.

### INF-17
Una red RoCE (RDMA sobre Ethernet) pierde paquetes cuando hay mucha carga y el entrenamiento se vuelve lento. ¿Qué configuras?

- A) MIG
- B) Más GPUs
- C) TensorRT
- D) PFC y ECN

**Respuesta: D.** RDMA necesita una red sin pérdida. PFC pausa el tráfico cuando el buffer se llena. ECN avisa de la congestión antes de que se llene.
*RoCE = RDMA over Converged Ethernet. PFC = Priority Flow Control. ECN = Explicit Congestion Notification.*

### INF-18
Las GPUs esperan datos del almacenamiento NVMe y la CPU está saturada copiándolos. ¿Qué tecnología ayuda?

- A) MIG
- B) GPUDirect Storage
- C) Time-slicing
- D) TensorRT

**Respuesta: B.** GPUDirect Storage lleva los datos del disco a la GPU sin pasar por la CPU (API cuFile, módulo `nvidia-fs`).
