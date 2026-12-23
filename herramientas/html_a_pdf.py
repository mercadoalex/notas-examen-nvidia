#!/usr/bin/env python3
"""Convierte pdf/estudio-completo.html en pdf/notas-nca-aiio.pdf sin navegador.

Necesita: pip install xhtml2pdf
Uso: python3 html_a_pdf.py
"""
import pathlib
import re

from xhtml2pdf import pisa

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "pdf" / "estudio-completo.html"
PDF = ROOT / "pdf" / "notas-nca-aiio.pdf"

CSS = """
@page { size: a4; margin: 1.6cm 1.5cm 1.8cm 1.5cm;
        @frame footer { -pdf-frame-content: pie; bottom: 0.6cm; height: 0.8cm; left: 1.5cm; right: 1.5cm; } }
body { font-family: Helvetica; font-size: 10pt; line-height: 1.35; color: #0f172a; }
h1 { font-size: 18pt; color: #1e3a8a; border-bottom: 2px solid #3b82f6; padding-bottom: 3px; -pdf-keep-with-next: true; }
h1.title { font-size: 24pt; border: none; text-align: center; margin-top: 4cm; }
h2 { font-size: 13pt; color: #1d4ed8; margin-top: 12px; -pdf-keep-with-next: true; }
h3 { font-size: 11pt; color: #1e40af; -pdf-keep-with-next: true; }
table { border: 0.5px solid #94a3b8; margin: 6px 0; }
th { background-color: #eff6ff; font-weight: bold; padding: 3px 5px; border: 0.5px solid #94a3b8; }
td { padding: 3px 5px; border: 0.5px solid #cbd5e1; vertical-align: top; }
blockquote { background-color: #fffbeb; border-left: 3px solid #f59e0b; padding: 4px 8px; margin: 6px 0; }
code { font-family: Courier; font-size: 9pt; background-color: #f1f5f9; }
a { color: #1d4ed8; text-decoration: none; }
img { width: 17cm; }
#TOC li { margin: 1px 0; }
.pie { text-align: center; color: #64748b; font-size: 8pt; }
"""


def prepare(html):
    html = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
    html = re.sub(r"<link[^>]*stylesheet[^>]*>", "", html)
    # xhtml2pdf aplasta columnas con encabezado vacío o con anchos fijos.
    html = re.sub(r"<colgroup>.*?</colgroup>", "", html, flags=re.S)
    html = re.sub(r"<th([^>]*)>\s*</th>", r"<th\1>Tema</th>", html)
    # Cada capítulo (h1) empieza en página nueva, menos el título.
    html = re.sub(r'<h1(?![^>]*class="title")', '<pdf:nextpage /><h1', html)
    html = html.replace("</head>", f"<style>{CSS}</style></head>", 1)
    pie = '<div id="pie" class="pie">Notas de estudio NCA-AIIO · página <pdf:pagenumber /></div>'
    html = html.replace("<body>", "<body>" + pie, 1)
    # La tabla de contenido va en su propia página.
    html = html.replace("</nav>", "</nav><pdf:nextpage />", 1)
    return html


def main():
    html = prepare(HTML.read_text(encoding="utf-8"))
    with PDF.open("wb") as f:
        result = pisa.CreatePDF(html, dest=f, encoding="utf-8")
    if result.err:
        raise SystemExit(f"Errores: {result.err}")
    print("ok", PDF, PDF.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
