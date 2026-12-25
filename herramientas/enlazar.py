#!/usr/bin/env python3
"""Agrega a cada documento una barra de navegación, fuentes y anterior/siguiente.

Verifica cada enlace de fuentes. Los que fallan no se incluyen.
Es repetible: reemplaza los bloques marcados con <!-- nav --> y <!-- fuentes -->.

Uso: python3 enlazar.py
"""
import datetime
import os
import pathlib
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"

PAGES = [
    ("README.md", "Inicio"),
    ("temas/00-la-historia-completa.md", "Historia"),
    ("temas/07-resumen-una-pagina.md", "Resumen"),
    ("temas/01-infraestructura.md", "Infraestructura"),
    ("temas/02-redes-y-datos.md", "Redes y datos"),
    ("temas/03-software-nvidia.md", "Software"),
    ("temas/04-operaciones-y-monitoreo.md", "Operaciones"),
    ("temas/05-fundamentos-de-ia.md", "IA"),
    ("temas/06-siglas.md", "Siglas"),
    ("preguntas/01-infraestructura.md", "Preguntas: infraestructura"),
    ("preguntas/02-conocimientos-de-ia.md", "Preguntas: IA"),
    ("preguntas/03-operaciones.md", "Preguntas: operaciones"),
]
EXTRA = [("simulacro/simulacro.html", "Simulacro")]
TITLES = dict(PAGES)
SEQ = [p for p, _ in PAGES if p != "README.md"]

CERT = ("Página oficial del examen NCA-AIIO",
        "https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/")
K8S = ("Kubernetes: documentación", "https://kubernetes.io/docs/home/")
SLURM = ("Slurm Workload Manager: visión general", "https://slurm.schedmd.com/overview.html")
DCGM = ("NVIDIA DCGM: documentación", "https://docs.nvidia.com/datacenter/dcgm/latest/index.html")
GPUOP = ("NVIDIA GPU Operator: documentación",
         "https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html")
MIG = ("NVIDIA MIG: guía de usuario", "https://docs.nvidia.com/datacenter/tesla/mig-user-guide/index.html")
NCCL = ("NCCL: guía de usuario", "https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/index.html")
TRITON = ("Triton Inference Server: guía de usuario",
          "https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html")
TRT = ("TensorRT: documentación", "https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html")
CUDA = ("CUDA: documentación", "https://docs.nvidia.com/cuda/")
DOCS = ("NVIDIA Docs Hub", "https://docs.nvidia.com/")

SOURCES = {
    "README.md": [CERT, DOCS, K8S, SLURM],
    "temas/00-la-historia-completa.md": [CERT, DOCS, K8S, SLURM, DCGM],
    "temas/07-resumen-una-pagina.md": [CERT, DOCS],
    "temas/01-infraestructura.md": [
        CERT,
        ("NVIDIA DGX SuperPOD: documentación", "https://docs.nvidia.com/dgx-superpod/"),
        ("NVIDIA DGX: documentación", "https://docs.nvidia.com/dgx/"),
        ("NVLink y NVSwitch", "https://www.nvidia.com/en-us/data-center/nvlink/"),
        ("CPU NVIDIA Grace", "https://www.nvidia.com/en-us/data-center/grace-cpu/"),
        ("GB200 NVL72", "https://www.nvidia.com/en-us/data-center/gb200-nvl72/"),
        ("PCI-SIG: especificación PCIe", "https://pcisig.com/"),
        ("NVIDIA Jetson", "https://developer.nvidia.com/embedded/jetson-modules"),
        ("NVIDIA DRIVE", "https://www.nvidia.com/en-us/self-driving-cars/"),
    ],
    "temas/02-redes-y-datos.md": [
        CERT,
        ("NVIDIA InfiniBand", "https://www.nvidia.com/en-us/networking/products/infiniband/"),
        ("OpenSM (GitHub, linux-rdma)", "https://github.com/linux-rdma/opensm"),
        ("NVIDIA Spectrum-X", "https://www.nvidia.com/en-us/networking/spectrumx/"),
        ("GPUDirect RDMA: documentación", "https://docs.nvidia.com/cuda/gpudirect-rdma/index.html"),
        ("GPUDirect Storage: documentación", "https://docs.nvidia.com/gpudirect-storage/"),
        ("NVIDIA Magnum IO", "https://www.nvidia.com/en-us/data-center/magnum-io/"),
        ("NVIDIA BlueField (DPU)", "https://www.nvidia.com/en-us/networking/products/data-processing-unit/"),
        ("NVIDIA DOCA SDK", "https://docs.nvidia.com/doca/sdk/index.html"),
        NCCL,
    ],
    "temas/03-software-nvidia.md": [
        CERT, CUDA, TRITON, TRT,
        ("NVIDIA NIM", "https://developer.nvidia.com/nim"),
        ("NVIDIA NeMo", "https://docs.nvidia.com/nemo-framework/user-guide/latest/overview.html"),
        ("Catálogo NGC", "https://catalog.ngc.nvidia.com/"),
        ("NVIDIA Merlin", "https://developer.nvidia.com/merlin"),
        ("NVIDIA Clara", "https://www.nvidia.com/en-us/clara/"),
        ("NVIDIA Riva", "https://developer.nvidia.com/riva"),
        ("NVIDIA Metropolis", "https://developer.nvidia.com/metropolis"),
        MIG,
        ("NVIDIA vGPU: documentación", "https://docs.nvidia.com/vgpu/"),
        ("NVIDIA Container Toolkit",
         "https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html"),
        ("Docker: qué es un contenedor", "https://www.docker.com/resources/what-container/"),
        ("Khronos: OpenCL", "https://www.khronos.org/opencl/"),
        ("Modular y Qualcomm: Same code, new silicon",
         "https://www.modular.com/blog/modular-and-qualcomm-same-code-new-silicon"),
        ("Modular MAX", "https://max.modular.com/"),
    ],
    "temas/04-operaciones-y-monitoreo.md": [
        CERT, DCGM, GPUOP, MIG, K8S, SLURM,
        ("NVML: librería de gestión", "https://developer.nvidia.com/management-library-nvml"),
        ("nvidia-smi", "https://developer.nvidia.com/system-management-interface"),
        ("DCGM Exporter (GitHub)", "https://github.com/NVIDIA/dcgm-exporter"),
        ("Errores XID de NVIDIA", "https://docs.nvidia.com/deploy/xid-errors/index.html"),
        ("Nsight Systems", "https://developer.nvidia.com/nsight-systems"),
        ("Kubernetes: device plugins",
         "https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/"),
        ("Kubernetes: taints y tolerations",
         "https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/"),
        ("Kubernetes: ResourceQuota", "https://kubernetes.io/docs/concepts/policy/resource-quotas/"),
        ("Kubernetes: HPA", "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/"),
        ("Kueue", "https://kueue.sigs.k8s.io/"),
        ("Prometheus: introducción", "https://prometheus.io/docs/introduction/overview/"),
        ("Grafana: documentación", "https://grafana.com/docs/"),
        ("NVIDIA Base Command Manager", "https://www.nvidia.com/en-us/data-center/base-command/manager/"),
        ("Base Command Manager: documentación", "https://docs.nvidia.com/base-command-manager/"),
    ],
    "temas/05-fundamentos-de-ia.md": [
        CERT,
        ("NVIDIA: qué es RAG",
         "https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/"),
        ("Google: overfitting (curso de ML)",
         "https://developers.google.com/machine-learning/crash-course/overfitting/overfitting"),
        ("NVIDIA NeMo Guardrails (GitHub)", "https://github.com/NVIDIA/NeMo-Guardrails"),
        ("NVIDIA: entrenamiento vs inferencia",
         "https://blogs.nvidia.com/blog/difference-deep-learning-training-inference-ai/"),
    ],
    "temas/06-siglas.md": [CERT, DOCS],
    "preguntas/01-infraestructura.md": [CERT, DOCS],
    "preguntas/02-conocimientos-de-ia.md": [CERT, DOCS],
    "preguntas/03-operaciones.md": [CERT, DCGM, GPUOP, K8S, SLURM],
}


def rel(from_file, to_file):
    return pathlib.PurePosixPath(os.path.relpath(ROOT / to_file, (ROOT / from_file).parent)).as_posix()


def nav_block(file):
    parts = []
    for path, label in PAGES + EXTRA:
        if path == file:
            parts.append(f"**{label}**")
        else:
            parts.append(f"[{label}]({rel(file, path)})")
    return " · ".join(parts)


def footer_block(file, ok):
    lines = ["---", "", "## Fuentes", ""]
    for title, url, status in ok:
        mark = "" if status == "ok" else " (sin verificar)"
        lines.append(f"- [{title}]({url}){mark}")
    lines += ["", f"*Enlaces revisados el {datetime.date.today().isoformat()}. Confirma los datos clave en la documentación oficial.*"]
    if file in SEQ:
        i = SEQ.index(file)
        nav = []
        if i > 0:
            nav.append(f"**Anterior:** [{TITLES[SEQ[i-1]]}]({rel(file, SEQ[i-1])})")
        if i < len(SEQ) - 1:
            nav.append(f"**Siguiente:** [{TITLES[SEQ[i+1]]}]({rel(file, SEQ[i+1])})")
        lines += ["", " · ".join(nav)]
    lines += ["", f"[Volver al inicio]({rel(file, 'README.md')})"] if file != "README.md" else []
    return "\n".join(lines)


def put_block(text, name, block, where):
    start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
    full = f"{start}\n{block}\n{end}"
    if start in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: full, text, flags=re.S)
    if where == "after_h1":
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if line.startswith("# "):
                lines[i + 1:i + 1] = ["", full]
                return "\n".join(lines)
        return full + "\n\n" + text
    return text.rstrip("\n") + "\n\n" + full + "\n"


def check(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20):
                return "ok"
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return "fail"
            if e.code in (403, 429, 999):
                return "blocked"
        except Exception:
            pass
    return "fail"


def main():
    urls = sorted({u for items in SOURCES.values() for _, u in items})
    with ThreadPoolExecutor(8) as ex:
        status = dict(zip(urls, ex.map(check, urls)))
    for u in urls:
        if status[u] != "ok":
            print(status[u].upper(), u)
    for file, items in SOURCES.items():
        path = ROOT / file
        text = path.read_text(encoding="utf-8")
        ok = [(t, u, status[u]) for t, u in items if status[u] != "fail"]
        if file != "README.md":
            text = put_block(text, "nav", nav_block(file), "after_h1")
        text = put_block(text, "fuentes", footer_block(file, ok), "end")
        if file == "README.md":
            def link(m):
                p = m.group(1)
                return f"| [`{p}`]({p}) |" if (ROOT / p).exists() else m.group(0)
            text = re.sub(r"^\| `([^`]+)` \|", link, text, flags=re.M)
        path.write_text(text, encoding="utf-8")
    print("listo:", len(SOURCES), "documentos,", sum(1 for s in status.values() if s == "ok"), "enlaces ok de", len(urls))


if __name__ == "__main__":
    main()
