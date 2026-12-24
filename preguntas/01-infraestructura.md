# Infraestructura (73 preguntas)

<!-- nav -->
[Inicio](../README.md) · [Historia](../temas/00-la-historia-completa.md) · [Resumen](../temas/07-resumen-una-pagina.md) · [Infraestructura](../temas/01-infraestructura.md) · [Redes y datos](../temas/02-redes-y-datos.md) · [Software](../temas/03-software-nvidia.md) · [Operaciones](../temas/04-operaciones-y-monitoreo.md) · [IA](../temas/05-fundamentos-de-ia.md) · [Siglas](../temas/06-siglas.md) · **Preguntas: infraestructura** · [Preguntas: IA](02-conocimientos-de-ia.md) · [Preguntas: operaciones](03-operaciones.md) · [Simulacro](../simulacro/simulacro.html)
<!-- /nav -->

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

## Preguntas nuevas

### INF-19
Un servidor no responde por red ni por su sistema operativo y debes verlo y encenderlo a distancia. ¿Qué usas?

- A) Un driver CUDA
- B) Un contenedor de NGC
- C) El BMC, un chip de gestión con su propia red que funciona aunque el sistema operativo esté caído
- D) NCCL

**Respuesta: C.** El BMC (Baseboard Management Controller) permite encender, apagar, ver sensores y la consola, sin depender del sistema operativo.

### INF-20
¿Qué es una red de gestión fuera de banda (out-of-band)?

- A) Una red aparte, solo para administrar servidores y switches, separada del tráfico de datos
- B) La red InfiniBand del entrenamiento
- C) Una red Wi-Fi para usuarios
- D) La red de almacenamiento

**Respuesta: A.** Aunque la red de datos falle o se sature, la red fuera de banda sigue permitiendo administrar los equipos (por ejemplo, el BMC).

### INF-21
Una red InfiniBand nueva no sube y los enlaces no se activan. ¿Qué falta?

- A) Una licencia vGPU
- B) El módulo MIG
- C) Un contenedor
- D) Un Subnet Manager en ejecución

**Respuesta: D.** El Subnet Manager (por ejemplo OpenSM o UFM) asigna direcciones y rutas. Sin él, la red no funciona.

### INF-22
¿Cómo se llama InfiniBand de 400 Gb/s por puerto?

- A) HDR
- B) NDR
- C) EDR
- D) QDR

**Respuesta: B.** EDR es 100 Gb/s, HDR es 200 Gb/s y NDR es 400 Gb/s.

### INF-23
¿Qué chip permite que las 8 GPUs de un DGX hablen todas con todas a máxima velocidad?

- A) NVSwitch
- B) BlueField
- C) ConnectX
- D) Grace

**Respuesta: A.** NVSwitch conecta todas las GPUs con todas por NVLink.

### INF-24
Una H100 se une a otras por NVLink a 900 GB/s. PCIe Gen5 x16 da unos 64 GB/s por sentido. ¿Cómo se comparan?

- A) Son parecidos
- B) NVLink es más lento
- C) NVLink es más de 10 veces más rápido
- D) NVLink solo une CPUs

**Respuesta: C.** 900 dividido entre 64 es cerca de 14. Por eso existe NVLink: PCIe es cuello de botella entre GPUs.

### INF-25
Una GPU PCIe Gen5 está en una ranura x4 y rinde menos de lo esperado. ¿Por qué?

- A) Falta CUDA
- B) El driver es viejo
- C) Falta MIG
- D) Pocos carriles (lanes) limitan el ancho de banda

**Respuesta: D.** Una GPU usa normalmente x16. Con x4 tiene la cuarta parte de los carriles.

### INF-26
¿Qué contiene un rack GB200 NVL72?

- A) 8 GPUs y 2 CPUs
- B) 36 CPUs Grace y 72 GPUs Blackwell en un solo dominio NVLink
- C) 72 CPUs y 8 GPUs
- D) 72 servidores independientes

**Respuesta: B.** Las 72 GPUs actúan como una sola GPU grande. El rack se enfría con líquido.

### INF-27
¿Qué arquitectura de GPU sucede a Hopper (H100)?

- A) Ampere
- B) Volta
- C) Blackwell
- D) Turing

**Respuesta: C.** El orden es Ampere (A100), Hopper (H100), Blackwell (B200). Blackwell agrega FP4 y NVLink 5.

### INF-28
¿Qué diferencia a MIG de vGPU?

- A) MIG divide la GPU por hardware. vGPU la reparte entre máquinas virtuales por software en el hipervisor y requiere licencia.
- B) Son lo mismo
- C) MIG necesita un hipervisor y vGPU no
- D) vGPU solo funciona en la nube

**Respuesta: A.** MIG es hardware y sirve para contenedores. vGPU es software y sirve para máquinas virtuales.

### INF-29
Una universidad tiene 40 máquinas virtuales de estudiantes y 5 GPUs. ¿Qué usa para repartir las GPUs entre las VMs?

- A) NVLink
- B) NVSwitch
- C) GPUDirect
- D) NVIDIA vGPU

**Respuesta: D.** vGPU reparte una GPU entre varias máquinas virtuales. Productos: vCS (cálculo e IA), vWS (estación gráfica), vPC (escritorios).

### INF-30
Un equipo necesita el rendimiento total de una GPU dentro de una sola máquina virtual. ¿Qué usa?

- A) Time-slicing
- B) Passthrough
- C) DPU
- D) Un switch

**Respuesta: B.** Passthrough asigna una GPU entera a una VM, sin compartir.

### INF-31
Una cámara en una fábrica detecta defectos al instante y la red es inestable. ¿Dónde conviene correr el modelo?

- A) En el borde (edge), cerca de la cámara
- B) En la nube
- C) En un SuperPOD
- D) En otra región

**Respuesta: A.** El borde da baja latencia y funciona sin internet. Se suele entrenar en la nube y inferir en el borde.

### INF-32
Un robot pequeño necesita inferencia en el borde, con poco consumo de energía. ¿Qué plataforma elige?

- A) DGX B200
- B) SuperPOD
- C) Jetson
- D) HGX

**Respuesta: C.** Jetson es la plataforma de NVIDIA para el borde y la robótica.

### INF-33
Un auto autónomo ya tiene el modelo entrenado y debe correrlo dentro del coche. ¿Qué plataforma de NVIDIA usa?

- A) DGX H100
- B) SuperPOD
- C) BlueField
- D) DRIVE Orin o DRIVE Thor

**Respuesta: D.** Se entrena en DGX y se corre en DRIVE.

### INF-34
Una tienda en línea quiere recomendar productos con GPU, desde preparar datos hasta servir el modelo. ¿Qué framework usa?

- A) Riva
- B) Merlin
- C) Clara
- D) Omniverse

**Respuesta: B.** Merlin es el framework de NVIDIA para sistemas de recomendación (NVTabular, HugeCTR y Triton).

### INF-35
Un hospital quiere detectar tumores en tomografías con IA. ¿Qué plataforma de NVIDIA usa?

- A) Clara
- B) Riva
- C) Merlin
- D) Metropolis

**Respuesta: A.** Clara es la plataforma de salud. Riva es voz, Merlin es recomendación y Metropolis es video.

### INF-36
Una cadena de tiendas quiere analizar el video de sus cámaras para contar clientes y detectar filas. ¿Qué usa?

- A) Riva
- B) Merlin
- C) Metropolis
- D) Clara

**Respuesta: C.** Metropolis es para video inteligente en tiendas, ciudades y fábricas.

### INF-37
¿Qué es Magnum IO?

- A) Una GPU
- B) Un tipo de memoria
- C) Un modelo de lenguaje
- D) Un conjunto de tecnologías de NVIDIA para acelerar el movimiento de datos

**Respuesta: D.** Incluye GPUDirect RDMA, GPUDirect Storage, NCCL, SHARP y UCX. Quita cuellos de botella de entrada y salida.

### INF-38
Una empresa va a instalar un rack GB200 NVL72. ¿Qué debe preparar en el centro de datos?

- A) Solo más puertos Wi-Fi
- B) Mucha potencia por rack y enfriamiento líquido
- C) Cables más cortos
- D) Nada especial

**Respuesta: B.** Una GPU de esa potencia produce mucho calor. Se revisan la energía, el enfriamiento y la red antes de comprar.

### INF-39
Cientos de nodos de entrenamiento deben leer el mismo dataset a la vez con alto rendimiento. ¿Qué tipo de almacenamiento conviene?

- A) El disco local de un nodo
- B) Una memoria USB
- C) Un sistema de archivos paralelo compartido (por ejemplo Lustre o GPFS)
- D) Correo electrónico

**Respuesta: C.** Un sistema de archivos paralelo reparte la lectura entre muchos servidores de almacenamiento.

### INF-40
¿Qué tipo de memoria va pegada a la GPU y da un ancho de banda muy alto, clave para entrenar modelos grandes?

- A) HBM
- B) DDR4 del servidor
- C) Un SSD
- D) Un disco duro

**Respuesta: A.** HBM (High Bandwidth Memory) se apila junto al chip de la GPU. Mientras más HBM y ancho de banda, más grande el modelo que cabe y más rápido corre.

## Preguntas de los simulacros del chat

Preguntas de las rondas hechas en el chat antes del examen (ver `simulacro/resultados-chat.md`).

### INF-41
Entrenas un modelo de 70 mil millones de parámetros repartido entre las 8 GPUs de un nodo. ¿Qué factor pesa más para el rendimiento dentro del nodo?

- A) La velocidad del disco local
- B) La cantidad de núcleos de la CPU
- C) El ancho de banda de NVLink y NVSwitch entre GPUs
- D) La red de gestión fuera de banda

**Respuesta: C.** Con el modelo repartido, las GPUs intercambian datos todo el tiempo. Dentro del nodo, ese tráfico va por NVLink y NVSwitch.

### INF-42
Una sala con enfriamiento por aire limitado recibirá un rack de DGX H100. ¿Qué dato necesitas primero?

- A) El consumo de potencia y el calor (TDP) por servidor
- B) El color del cableado
- C) La versión de Python
- D) El nombre del modelo a entrenar

**Respuesta: A.** La potencia y el calor deciden si la sala puede alimentar y enfriar el rack.

### INF-43
Una empresa ya tiene switches Ethernet de 400G y no quiere comprar InfiniBand, pero quiere RDMA para entrenar. ¿Qué elige y qué debe configurar?

- A) MIG y time-slicing
- B) NVLink entre servidores
- C) vGPU y una licencia
- D) RoCE (o Spectrum-X), con red sin pérdida (PFC y ECN)

**Respuesta: D.** RoCE da RDMA sobre Ethernet, pero necesita una red sin pérdida.

### INF-44
Un hospital procesa imágenes en el quirófano con latencia menor a 20 ms y sin enviar datos fuera. ¿Qué arquitectura conviene?

- A) Inferencia en la nube pública
- B) Inferencia en el borde, con una plataforma como Clara Holoscan
- C) Entrenar el modelo dentro del quirófano
- D) Un SuperPOD en otro país

**Respuesta: B.** El borde da baja latencia y deja los datos en el sitio.

### INF-45
Un servidor nuevo tiene tarjeta y switch InfiniBand NDR (400 Gb/s), pero el enlace marca 200 Gb/s. ¿Qué revisas primero?

- A) El cable, el transceptor y la negociación de velocidad del puerto
- B) La versión de CUDA
- C) El tamaño del lote
- D) La licencia vGPU

**Respuesta: A.** Una velocidad baja en el enlace es un problema físico o de negociación. El lote no toca la red.

### INF-46
Un pipeline lee imágenes de NVMe y las decodifica en la CPU. La GPU está al 30%. ¿Qué combinación ayuda más?

- A) MIG y time-slicing
- B) Más épocas
- C) NVSwitch
- D) DALI (decodificar en GPU) y GPUDirect Storage

**Respuesta: D.** DALI quita la decodificación de la CPU, y GPUDirect Storage lleva los datos del disco a la GPU.

### INF-47
¿Qué ventaja principal tiene GH200 para un modelo que supera la memoria de la GPU?

- A) Usa Wi-Fi
- B) Quita la necesidad de red
- C) La GPU accede a la memoria de la CPU con coherencia por NVLink-C2C
- D) Cifra los datos

**Respuesta: C.** GH200 une la CPU Grace y la GPU con memoria coherente. La red entre nodos sigue haciendo falta.

### INF-48
Instalas una red InfiniBand nueva. Los cables están bien y los puertos activos, pero ningún nodo ve a los demás. ¿Qué falta?

- A) Una licencia vGPU
- B) El módulo MIG
- C) Más cables
- D) Un Subnet Manager en ejecución

**Respuesta: D.** Sin Subnet Manager (como OpenSM) no hay direcciones ni rutas.

### INF-49
Un cable HDR de 200 Gb/s une una tarjeta NDR y un switch NDR. ¿Qué velocidad esperas en el enlace?

- A) 400 Gb/s
- B) 200 Gb/s, limitada por el cable
- C) 100 Gb/s
- D) 800 Gb/s

**Respuesta: B.** El enlace va a la velocidad de la pieza más lenta.

### INF-50
¿Qué une la CPU Grace con la GPU en un superchip, y qué ventaja da frente a PCIe?

- A) PCIe Gen3, porque es más barato
- B) Ethernet, porque es más común
- C) NVLink-C2C, con mucho más ancho de banda y memoria coherente
- D) SATA, porque es más estable

**Respuesta: C.** Ethernet une servidores. Dentro del superchip, el enlace es NVLink-C2C.

### INF-51
Un DGX tiene 8 GPUs y un modelo enorme reparte sus capas entre ellas, con mucho intercambio de datos. ¿Qué evita que PCIe sea el cuello de botella?

- A) Una DPU BlueField
- B) Más RAM del servidor
- C) NVLink y NVSwitch
- D) Un disco NVMe

**Respuesta: C.** NVLink y NVSwitch unen las 8 GPUs todas con todas, mucho más rápido que PCIe.

### INF-52
Un clúster de entrenamiento usa InfiniBand. Para acelerar el all-reduce, quieren que los propios switches hagan parte de la suma. ¿Qué tecnología es?

- A) PFC
- B) ECN
- C) DOCA
- D) SHARP

**Respuesta: D.** SHARP hace la reducción dentro de los switches.

### INF-53
Una startup quiere servir un modelo pequeño de visión en muchos servidores, con poco consumo y bajo costo, sin entrenar. ¿Qué GPU elige?

- A) B200
- B) H200
- C) L4
- D) A100 80 GB

**Respuesta: C.** La L4 es para inferencia eficiente y de bajo consumo.

### INF-54
Un laboratorio quiere partir cada GPU en instancias aisladas por hardware para estudiantes con contenedores. Puede comprar T4, A10 o A100. ¿Cuál elige?

- A) A100
- B) T4
- C) A10
- D) Cualquiera, todas tienen MIG

**Respuesta: A.** De esas tres, solo la A100 tiene MIG.

### INF-55
Un equipo hace inferencia de un LLM enorme. No cabe en una H100 de 80 GB y quieren seguir en Hopper. ¿Qué elige?

- A) A10
- B) H200 de 141 GB
- C) T4
- D) L4

**Respuesta: B.** La H200 es Hopper, con 141 GB de HBM3e.

### INF-56
Una empresa quiere usar FP4 en inferencia para sacar el máximo rendimiento por vatio. ¿Qué arquitectura necesita como mínimo?

- A) Ampere
- B) Turing
- C) Hopper
- D) Blackwell

**Respuesta: D.** FP4 llega con Blackwell. Hopper trajo FP8.

### INF-57
¿Qué significa la "G" en GH200?

- A) Que es una GPU de juegos
- B) Que lleva una CPU Grace junto a la GPU Hopper
- C) Que tiene memoria GDDR
- D) Que es una versión de gama baja

**Respuesta: B.** La G inicial indica que lleva una CPU Grace.

### INF-58
Instalas un clúster InfiniBand nuevo. `ibstat` muestra los puertos en `Initializing` y nunca pasan a `Active`. ¿Qué falta?

- A) Un Subnet Manager, por ejemplo OpenSM o el de UFM
- B) La licencia de vGPU
- C) Activar MIG
- D) Más memoria HBM

**Respuesta: A.** Los puertos se quedan en `Initializing` hasta que un Subnet Manager configura la red.

### INF-59
Un equipo elige GPU para entrenar un modelo de 70 mil millones de parámetros. Duda entre una L4 y una H100. ¿Qué característica de la H100 pesa más?

- A) Tiene RT Cores para ray tracing
- B) Consume menos energía
- C) Usa memoria GDDR6
- D) Tiene memoria HBM con mucho más ancho de banda y capacidad

**Respuesta: D.** Entrenar modelos grandes pide HBM. La L4 usa GDDR6 y es para inferencia.

### INF-60
Una empresa compara nube y servidores propios para IA. Tiene picos de uso cortos e impredecibles, y poco capital para comprar equipo. ¿Qué le conviene más?

- A) La nube, por su escala bajo demanda y pago por uso
- B) Comprar un SuperPOD
- C) Servidores propios sin red
- D) Solo CPUs

**Respuesta: A.** La nube cobra por uso y crece en minutos. Los servidores propios convienen con uso alto y constante.

### INF-61
¿Qué tecnología de NVIDIA une la tarjeta de red con la memoria de la GPU, sin pasar por la CPU?

- A) NVSwitch
- B) MIG
- C) TensorRT
- D) GPUDirect RDMA

**Respuesta: D.** La tarjeta de red lee y escribe la memoria de la GPU directo.

### INF-62
Un centro de datos quiere medir su eficiencia energética. ¿Qué métrica usa, y qué valor es mejor?

- A) TDP, mientras más alto mejor
- B) PUE, mientras más cerca de 1 mejor
- C) FP8, mientras más bajo mejor
- D) NDR, mientras más alto mejor

**Respuesta: B.** PUE es la energía total entre la que usan los equipos. 1 sería perfecto.

### INF-63
¿Qué hace una DPU BlueField en un servidor de IA?

- A) Entrena el modelo
- B) Reemplaza a la GPU
- C) Se encarga de red, seguridad y almacenamiento, y deja libre a la CPU
- D) Optimiza el modelo a INT8

**Respuesta: C.** La DPU descarga esas tareas de la CPU.

### INF-64
Un clúster de IA necesita la red con menor latencia entre servidores para entrenar modelos grandes. ¿Qué opción es la típica?

- A) Wi-Fi 6
- B) Ethernet de 1 GbE
- C) USB
- D) InfiniBand

**Respuesta: D.** InfiniBand da baja latencia, RDMA y una red sin pérdida.

### INF-65
¿Qué componente de un DGX une sus 8 GPUs todas con todas a máxima velocidad?

- A) NVSwitch
- B) BMC
- C) PCIe Gen3
- D) ConnectX

**Respuesta: A.** NVSwitch une las GPUs dentro del servidor. ConnectX es la tarjeta de red que une servidores entre sí.

### INF-66
Un DGX H100 usa tarjetas ConnectX-7 para la red de cómputo. ¿Qué velocidad por puerto dan?

- A) 100 Gb/s (EDR)
- B) 200 Gb/s (HDR)
- C) 400 Gb/s (NDR)
- D) 800 Gb/s (XDR)

**Respuesta: C.** ConnectX-6 da 200, ConnectX-7 da 400 y ConnectX-8 da 800 Gb/s.

### INF-67
Un banco usa sus GPUs casi al 100% todo el año, y la ley le pide que los datos no salgan de su país. ¿Qué opción le conviene más?

- A) Servidores propios (on-premises)
- B) Nube pública en otro país
- C) Laptops con GPU
- D) Solo CPUs en la nube

**Respuesta: A.** Con uso alto y constante, y datos que deben quedarse en el país, conviene tener los servidores propios.

### INF-68
Un rack nuevo con GPUs de mucha potencia supera lo que el aire puede enfriar. ¿Qué solución se usa?

- A) Más ventiladores de oficina
- B) Bajar el reloj de la CPU
- C) Quitar memoria HBM
- D) Enfriamiento líquido directo al chip

**Respuesta: D.** Las GPUs de alta potencia, como las del GB200 NVL72, se enfrían con líquido.

### INF-69
¿Qué es NVIDIA Spectrum-X?

- A) Una GPU para juegos
- B) Una plataforma de Ethernet optimizada para IA, con switches Spectrum y SuperNICs
- C) Un tipo de memoria
- D) Un planificador de trabajos

**Respuesta: B.** Spectrum-X es Ethernet afinado para IA, basado en RoCE.

### INF-70
¿Qué permite RoCE v2 que RoCE v1 no permite?

- A) Usar GPUs
- B) Funcionar sin tarjeta de red
- C) Enrutar el tráfico entre redes, porque viaja sobre UDP/IP
- D) Funcionar solo con InfiniBand

**Respuesta: C.** RoCE v1 se queda en una sola red (capa 2). RoCE v2 cruza routers.

### INF-71
El sistema operativo de un servidor se colgó y no responde por la red de datos. Debes reiniciarlo a distancia. ¿Qué usas?

- A) El BMC, por la red de gestión fuera de banda
- B) NCCL
- C) Triton
- D) Un contenedor de NGC

**Respuesta: A.** El BMC funciona aunque el sistema operativo esté caído, y usa su propia red.

### INF-72
Un equipo diseña el almacenamiento para entrenar una red neuronal durante 100 épocas en un clúster de GPUs. ¿Qué patrón de acceso domina?

- A) Escritura constante de muchos archivos pequeños
- B) Lectura intensiva y repetida del dataset, con escrituras ocasionales en ráfagas para los checkpoints
- C) Ningún acceso al disco después de la primera época
- D) Solo escritura, porque el modelo cambia en cada paso

**Respuesta: B.** En cada época se vuelve a leer todo el dataset. Lo único que se escribe en volumen son los checkpoints, de vez en cuando. Salió dos veces en el examen real.

### INF-73
Las GPUs de un entrenamiento esperan datos y el almacenamiento está al límite de lectura. Cientos de nodos leen el mismo dataset. ¿Qué mejora ayuda más?

- A) Un disco más rápido para los logs
- B) Más memoria RAM en un solo nodo
- C) Un sistema de archivos paralelo compartido (Lustre, GPFS) y GPUDirect Storage
- D) Escribir checkpoints con más frecuencia

**Respuesta: C.** El cuello es la lectura. Un sistema de archivos paralelo reparte la lectura entre muchos servidores, y GPUDirect Storage la lleva directo a la GPU.

<!-- fuentes -->
---

## Fuentes

- [Página oficial del examen NCA-AIIO](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/)
- [NVIDIA Docs Hub](https://docs.nvidia.com/)

*Enlaces revisados el 2026-12-23. Confirma los datos clave en la documentación oficial.*

**Anterior:** [Siglas](../temas/06-siglas.md) · **Siguiente:** [Preguntas: IA](02-conocimientos-de-ia.md)

[Volver al inicio](../README.md)
<!-- /fuentes -->
