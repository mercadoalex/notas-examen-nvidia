#!/usr/bin/env python3
"""Agrega el significado de cada sigla o término la primera vez que aparece en cada documento.

No toca: títulos, bloques de código, código en línea, enlaces, imágenes, ni los bloques
de navegación y fuentes. Es repetible: si ya hay una definición cerca, no agrega otra.

Uso: python3 definir_siglas.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [
    "temas/00-la-historia-completa.md", "temas/01-infraestructura.md", "temas/02-redes-y-datos.md",
    "temas/03-software-nvidia.md", "temas/04-operaciones-y-monitoreo.md",
    "temas/05-fundamentos-de-ia.md", "temas/07-resumen-una-pagina.md",
]

GLOSS = {
    "GPU": "Graphics Processing Unit: chip con miles de núcleos que hace muchos cálculos a la vez",
    "CPU": "Central Processing Unit: el procesador general del computador",
    "DPU": "Data Processing Unit: chip que se encarga de la red, la seguridad y el almacenamiento",
    "RDMA": "Remote Direct Memory Access: leer la memoria de otro equipo sin usar la CPU",
    "RoCE": "RDMA over Converged Ethernet: RDMA sobre una red Ethernet",
    "PFC": "Priority Flow Control: pausa el tráfico de una prioridad cuando se llena",
    "ECN": "Explicit Congestion Notification: aviso de que hay congestión",
    "HBM": "High Bandwidth Memory: memoria muy rápida pegada a la GPU",
    "BMC": "Baseboard Management Controller: chip que permite administrar el servidor a distancia",
    "PCIe": "Peripheral Component Interconnect Express: el camino que une la CPU con la GPU, la red y los discos",
    "NCCL": "NVIDIA Collective Communications Library: librería para que las GPUs se pasen datos entre ellas",
    "CUDA": "Compute Unified Device Architecture: la plataforma de NVIDIA para programar GPUs",
    "NIM": "NVIDIA Inference Microservices: un modelo listo para usar dentro de un contenedor",
    "NGC": "NVIDIA GPU Cloud: catálogo de contenedores y modelos de NVIDIA",
    "DCGM": "Data Center GPU Manager: vigila la salud y las métricas de las GPUs",
    "NVML": "NVIDIA Management Library: librería para consultar y gestionar GPUs",
    "XID": "código de error que el driver de NVIDIA escribe cuando la GPU falla",
    "MIG": "Multi-Instance GPU: parte una GPU en instancias aisladas",
    "vGPU": "virtual GPU: reparte una GPU entre máquinas virtuales",
    "HPA": "Horizontal Pod Autoscaler: crea más réplicas cuando sube la carga",
    "FP4": "Floating Point de 4 bits: número con decimales guardado en 4 bits",
    "FP8": "Floating Point de 8 bits: número con decimales guardado en 8 bits",
    "FP16": "Floating Point de 16 bits: número con decimales guardado en 16 bits",
    "FP32": "Floating Point de 32 bits: número con decimales guardado en 32 bits",
    "INT8": "Integer de 8 bits: número entero guardado en 8 bits",
    "LLM": "Large Language Model: modelo de lenguaje grande",
    "RAG": "Retrieval-Augmented Generation: buscar documentos y luego responder con ellos",
    "DALI": "Data Loading Library: carga y prepara los datos en la GPU",
    "DOCA": "Data Center Infrastructure on a Chip Architecture: el software para programar la DPU",
    "UFM": "Unified Fabric Manager: gestiona la red InfiniBand",
    "SHARP": "Scalable Hierarchical Aggregation and Reduction Protocol: el switch suma los datos dentro de la red",
    "TDP": "Thermal Design Power: calor y potencia máximos de un chip",
    "PUE": "Power Usage Effectiveness: energía total del centro de datos entre la que usan los equipos",
    "HPC": "High Performance Computing: cómputo de alto rendimiento",
    "ECC": "Error-Correcting Code: corrige errores de la memoria",
    "VM": "Virtual Machine: máquina virtual",
    "NIC": "Network Interface Card: tarjeta de red",
    "GDS": "GPUDirect Storage: del disco a la GPU sin pasar por la CPU",
    "P2P": "Peer-to-Peer: de GPU a GPU directo",
    "MLOps": "Machine Learning Operations: operar modelos en producción",
    "CNN": "Convolutional Neural Network: red neuronal para imágenes",
    "ML": "Machine Learning: aprendizaje automático",
    "DL": "Deep Learning: aprendizaje profundo, redes neuronales con muchas capas",
    "NVLink": "enlace muy rápido entre GPUs",
    "NVSwitch": "chip que une todas las GPUs de un servidor entre sí",
    "InfiniBand": "red de alto rendimiento y baja latencia para clústeres",
    "Kubernetes": "sistema que organiza y reparte contenedores en muchos servidores",
    "Slurm": "planificador que reparte trabajos por lotes en un clúster",
    "Triton": "Triton Inference Server: servidor que sirve modelos en producción",
    "TensorRT": "herramienta que optimiza modelos para que corran más rápido en la GPU",
    "Grace": "CPU de NVIDIA basada en Arm",
    "DGX": "línea de servidores de IA de NVIDIA, listos para usar",
    "HGX": "placa de 8 GPUs de NVIDIA que usan otras marcas de servidores",
    "SuperPOD": "clúster grande de servidores DGX con diseño probado por NVIDIA",
    "Prometheus": "sistema que guarda métricas",
    "Grafana": "herramienta que dibuja gráficas",
}

SPAN = re.compile(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|https?://\S+|<!--.*?-->")


def mask(line):
    return SPAN.sub(lambda m: "\x00" * len(m.group(0)), line)


def find(masked, sigla):
    pat = re.compile(r"(?<![\w/-])" + re.escape(sigla) + r"(s?)(?![\w-])")
    return pat.search(masked)


def already_defined(line, m):
    before = line[:m.start()].rstrip()
    after = line[m.end():]
    if after.startswith(" (") or after.startswith(" =") or after.startswith(":"):
        return True
    if before.endswith("(") and after.startswith(")"):
        return True
    return False


def process(text):
    seen, out, in_code, skip = set(), [], False, False
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if "<!-- nav -->" in line or "<!-- fuentes -->" in line:
            skip = True
        if skip or in_code or stripped.startswith("#") or stripped.startswith("![") or re.match(r"^\|[-| :]+\|$", stripped):
            out.append(line)
            if "<!-- /nav -->" in line or "<!-- /fuentes -->" in line:
                skip = False
            continue
        masked = mask(line)
        inserts = []
        for sigla in GLOSS:
            if sigla in seen:
                continue
            m = find(masked, sigla)
            if not m:
                continue
            seen.add(sigla)
            if already_defined(line, m):
                continue
            gloss = GLOSS[sigla]
            # Si la frase ya explica la sigla justo después (":" o ","), basta el nombre completo.
            if ":" in gloss and re.match(r"[:,.]", line[m.end():].lstrip("* ")):
                gloss = gloss.split(":")[0]
            inserts.append((m.end(), f" ({gloss})"))
        for pos, extra in sorted(inserts, reverse=True):
            line = line[:pos] + extra + line[pos:]
        out.append(line)
    return "\n".join(out)


def main():
    for f in FILES:
        p = ROOT / f
        old = p.read_text(encoding="utf-8")
        new = process(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
        print(f, "cambiado" if new != old else "sin cambios")


if __name__ == "__main__":
    main()
