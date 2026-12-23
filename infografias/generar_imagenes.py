#!/usr/bin/env python3
"""Crea 6 diagramas (SVG y PNG) para los documentos de estudio.

Uso: python3 generar_imagenes.py
Necesita rsvg-convert para los PNG (brew install librsvg).
"""
import pathlib
import subprocess
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).parent
FONT = "Helvetica, Arial, sans-serif"
INK, MUTED = "#0f172a", "#475569"


def t(x, y, s, size=14, fill=INK, weight="normal", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def rect(x, y, w, h, fill, stroke=None, sw=1.5, rx=10, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s}{d}/>'


def box(x, y, w, h, fill, stroke, label, sub=None, tc=INK):
    out = rect(x, y, w, h, fill, stroke)
    if sub:
        out += t(x + w / 2, y + h / 2 - 3, label, 14, tc, "bold", "middle")
        out += t(x + w / 2, y + h / 2 + 15, sub, 11, MUTED, "normal", "middle")
    else:
        out += t(x + w / 2, y + h / 2 + 5, label, 14, tc, "bold", "middle")
    return out


def arrow(x1, y1, x2, y2, color=MUTED):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5" '
            f'marker-end="url(#a)"/>')


def svg(w, h, body, title):
    defs = ('<defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">'
            f'<polygon points="0,0 10,4 0,8" fill="{MUTED}"/></marker></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs}'
            f'{rect(0, 0, w, h, "#f8fafc", rx=0, sw=0)}{t(w / 2, 36, title, 22, INK, "bold", "middle")}{body}</svg>')


# 1. Enlaces
def enlaces():
    rows = [("NVLink-C2C", "CPU Grace con GPU, dentro del superchip", "#7c3aed", 900),
            ("NVLink + NVSwitch", "GPU con GPU, mismo servidor", "#2563eb", 900),
            ("PCIe Gen5 x16", "CPU con GPU, tarjeta de red y SSD", "#d97706", 64),
            ("InfiniBand NDR / RoCE", "Servidor con servidor (400 Gb/s)", "#059669", 50)]
    b = ""
    for i, (name, sub, color, val) in enumerate(rows):
        y = 70 + i * 85
        b += rect(20, y, 330, 70, "#ffffff", color, 3)
        b += rect(20, y, 10, 70, color, rx=4)
        b += t(45, y + 30, name, 17, color, "bold") + t(45, y + 53, sub, 12, MUTED)
        w = max(8, val / 900 * 300)
        b += rect(370, y + 20, w, 30, color, rx=6)
        b += t(370 + w + 10, y + 41, f"{val} GB/s", 15, INK, "bold")
    b += t(400, 430, "Ancho de banda aproximado por GPU (H100). Barras a la misma escala.", 12, MUTED, "normal", "middle")
    return svg(800, 450, b, "Qué conecta qué")


# 2. Flujo
def flujo():
    b = t(25, 78, "ENTRENAMIENTO", 15, "#2563eb", "bold")
    tr = [("Datos", "disco rápido"), ("Cola", "Slurm, Kueue"), ("Trabajo", "PyTorchJob"),
          ("Pods con GPU", "NCCL, InfiniBand"), ("Checkpoint", "sale el modelo")]
    for i, (a, s) in enumerate(tr):
        x = 25 + i * 170
        b += box(x, 90, 150, 70, "#eff6ff", "#3b82f6", a, s, "#1e3a8a")
        if i < 4:
            b += arrow(x + 150, 125, x + 170, 125)
    b += (f'<path d="M780,160 L780,205 L100,205 L100,248" fill="none" stroke="{MUTED}" stroke-width="2.5" '
          f'marker-end="url(#a)"/>')
    b += t(440, 198, "El modelo pasa a producción", 13, "#4f46e5", "bold", "middle")
    b += t(875, 240, "INFERENCIA", 15, "#059669", "bold", "end")
    inf = [("Optimizar", "TensorRT, FP8"), ("Servidor", "Triton, NIM"), ("Despliegue", "HPA, réplicas"),
           ("Entrada", "Service, Ingress"), ("Usuarios", "apps y APIs")]
    for i, (a, s) in enumerate(inf):
        x = 25 + i * 170
        b += box(x, 250, 150, 70, "#ecfdf5", "#10b981", a, s, "#064e3b")
        if i < 4:
            b += arrow(x + 150, 285, x + 170, 285)
    b += rect(25, 350, 850, 80, "#fffbeb", "#f59e0b", 3)
    b += t(450, 378, "BASE (la usan los dos)", 15, "#d97706", "bold", "middle")
    b += t(450, 405, "GPU Operator  ·  Nodos DGX  ·  MIG  ·  DCGM + Prometheus + Grafana", 14, "#78350f", "normal", "middle")
    return svg(900, 450, b, "Entrenamiento e inferencia en Kubernetes")


# 3. GPUDirect
def gpudirect():
    b = t(20, 112, "Sin GPUDirect", 16, "#b91c1c", "bold")
    for i, a in enumerate(["GPU", "RAM", "CPU", "Tarjeta de red"]):
        x = 200 + i * 170
        b += box(x, 85, 130, 50, "#fef2f2", "#ef4444", a)
        if i < 3:
            b += arrow(x + 130, 110, x + 170, 110)
    b += t(430, 160, "Copias extra y la CPU ocupada", 12, MUTED, "normal", "middle")
    b += t(20, 212, "GPUDirect RDMA", 16, "#047857", "bold")
    b += box(200, 185, 130, 50, "#ecfdf5", "#10b981", "GPU") + arrow(330, 210, 370, 210)
    b += box(370, 185, 130, 50, "#ecfdf5", "#10b981", "Tarjeta de red") + arrow(500, 210, 540, 210)
    b += box(540, 185, 130, 50, "#ecfdf5", "#10b981", "Otro servidor")
    b += t(430, 260, "Sin CPU y sin RAM en el camino", 12, MUTED, "normal", "middle")
    b += t(20, 332, "GPUDirect Storage", 16, "#047857", "bold")
    b += box(200, 305, 130, 50, "#ecfdf5", "#10b981", "Disco NVMe") + arrow(330, 330, 370, 330)
    b += box(370, 305, 130, 50, "#ecfdf5", "#10b981", "GPU")
    b += t(430, 380, "El dato va del disco a la GPU", 12, MUTED, "normal", "middle")
    return svg(860, 400, b, "GPUDirect: el dato salta la CPU")


# 4. MIG vs vGPU
def mig_vgpu():
    b = rect(20, 60, 400, 330, "#ffffff", "#2563eb", 3)
    b += t(220, 92, "MIG (hardware)", 18, "#2563eb", "bold", "middle")
    b += rect(40, 110, 360, 190, "#dbeafe", "#3b82f6", 2)
    cells = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)]
    for n, (cx, cy) in enumerate(cells, 1):
        x, y = 55 + cx * 115, 122 + cy * 58
        b += box(x, y, 100, 48, "#ffffff", "#2563eb", f"Parte {n}")
    b += t(220, 325, "Hasta 7 partes aisladas por hardware", 13, INK, "normal", "middle")
    b += t(220, 347, "Sirve para contenedores. Sin licencia.", 13, MUTED, "normal", "middle")
    b += rect(440, 60, 400, 330, "#ffffff", "#7c3aed", 3)
    b += t(640, 92, "vGPU (software)", 18, "#7c3aed", "bold", "middle")
    for i in range(3):
        b += box(455 + i * 125, 110, 110, 50, "#f5f3ff", "#8b5cf6", f"VM {i + 1}")
    b += box(455, 180, 370, 50, "#ede9fe", "#8b5cf6", "Hipervisor + driver vGPU")
    b += box(455, 250, 370, 50, "#dbeafe", "#3b82f6", "GPU física")
    b += t(640, 325, "Reparte una GPU entre máquinas virtuales", 13, INK, "normal", "middle")
    b += t(640, 347, "Requiere licencia de NVIDIA.", 13, MUTED, "normal", "middle")
    return svg(860, 410, b, "MIG vs vGPU")


# 5. Overfitting
def overfit():
    def ex(e):
        return 70 + e / 30 * 650

    def ey(v):
        return 360 - v / 0.9 * 300
    train = [(0, .8), (5, .40), (10, .25), (15, .15), (20, .09), (25, .05), (30, .02)]
    val = [(0, .8), (5, .42), (10, .33), (15, .30), (20, .34), (25, .39), (30, .45)]
    b = f'<line x1="70" y1="360" x2="720" y2="360" stroke="{MUTED}" stroke-width="2"/>'
    b += f'<line x1="70" y1="60" x2="70" y2="360" stroke="{MUTED}" stroke-width="2"/>'
    b += t(395, 395, "Épocas", 13, MUTED, "normal", "middle") + t(30, 210, "Error", 13, MUTED, "normal", "middle")
    for e in (0, 5, 10, 15, 20, 25, 30):
        b += t(ex(e), 378, str(e), 11, MUTED, "normal", "middle")
    b += (f'<polyline points="{" ".join(f"{ex(e)},{ey(v)}" for e, v in train)}" fill="none" stroke="#2563eb" stroke-width="4"/>')
    b += (f'<polyline points="{" ".join(f"{ex(e)},{ey(v)}" for e, v in val)}" fill="none" stroke="#dc2626" stroke-width="4"/>')
    b += f'<line x1="{ex(15)}" y1="60" x2="{ex(15)}" y2="360" stroke="#059669" stroke-width="2.5" stroke-dasharray="8 6"/>'
    b += t(ex(15), 54, "Parar aquí (early stopping)", 13, "#047857", "bold", "middle")
    b += t(ex(30) - 6, ey(.02) - 10, "Entrenamiento", 13, "#2563eb", "bold", "end")
    b += t(ex(30) - 6, ey(.45) - 10, "Validación", 13, "#dc2626", "bold", "end")
    b += t(ex(22), 130, "Overfitting: el modelo memoriza", 13, "#b91c1c", "bold", "middle")
    return svg(760, 410, b, "Overfitting: cuándo parar")


# 6. Pila de software
def pila():
    layers = [("Usuarios y aplicaciones", "#f1f5f9", "#94a3b8"),
              ("Triton / NIM  (sirven el modelo)", "#ecfdf5", "#10b981"),
              ("TensorRT / PyTorch  (el modelo)", "#eff6ff", "#3b82f6"),
              ("CUDA + cuDNN + NCCL  (librerías)", "#f5f3ff", "#8b5cf6"),
              ("Driver de NVIDIA", "#fffbeb", "#f59e0b"),
              ("GPU", "#e2e8f0", "#475569")]
    b = ""
    for i, (a, f, s) in enumerate(layers):
        y = 70 + i * 85
        b += box(100, y, 500, 52, f, s, a)
        if i < len(layers) - 1:
            b += arrow(350, y + 54, 350, y + 83)
    return svg(700, 560, b, "De la petición a la GPU")


def main():
    files = {"enlaces": enlaces, "flujo-entrenamiento-inferencia": flujo, "gpudirect": gpudirect,
             "mig-vs-vgpu": mig_vgpu, "overfitting": overfit, "pila-de-software": pila}
    for name, fn in files.items():
        sp = OUT / f"{name}.svg"
        sp.write_text(fn(), encoding="utf-8")
        subprocess.run(["rsvg-convert", "-z", "2", "-o", str(OUT / f"{name}.png"), str(sp)], check=True)
        print("ok", name)


if __name__ == "__main__":
    main()
