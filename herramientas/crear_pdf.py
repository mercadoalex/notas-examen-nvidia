#!/usr/bin/env python3
"""Une los temas en un solo PDF con índice clicable.

Pasos: junta los .md, pandoc crea un HTML con índice, y html_a_pdf.py lo convierte en PDF.
Uso: python3 crear_pdf.py
Necesita pandoc y el paquete xhtml2pdf (pip install xhtml2pdf).
"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "pdf"
FILES = [
    "temas/00-la-historia-completa.md", "temas/07-resumen-una-pagina.md",
    "temas/01-infraestructura.md", "temas/02-redes-y-datos.md", "temas/03-software-nvidia.md",
    "temas/04-operaciones-y-monitoreo.md", "temas/05-fundamentos-de-ia.md", "temas/06-siglas.md",
]


def clean(text):
    text = re.sub(r"<!-- nav -->.*?<!-- /nav -->\n?", "", text, flags=re.S)
    text = re.sub(r"<!-- fuentes -->.*?<!-- /fuentes -->\n?", "", text, flags=re.S)
    text = text.replace("](../infografias/", "](infografias/")
    # Pandoc necesita una línea en blanco antes de una lista o una tabla.
    text = re.sub(r"(?m)^([^\n|>#-].*\S)\n(- |\d+\. |\|)", r"\1\n\n\2", text)
    text = re.sub(r"\]\((?:\.\./)?(?:temas/)?\d\d-[^)]*\.md\)", "](#)", text)
    return text


def main():
    OUT.mkdir(exist_ok=True)
    body = "\n\n".join(clean((ROOT / f).read_text(encoding="utf-8")) for f in FILES)
    md = OUT / "estudio-completo.md"
    md.write_text(body, encoding="utf-8")
    html = OUT / "estudio-completo.html"
    subprocess.run([
        "pandoc", str(md), "-s", "--toc", "--toc-depth=2", "--embed-resources",
        "--metadata", "title=Notas de estudio NCA-AIIO", "--metadata", "lang=es",
        "--css", str(HERE / "pdf.css"), "--resource-path", str(ROOT), "-o", str(html)], check=True, cwd=ROOT)
    print("ok", html)
    subprocess.run([sys.executable, str(HERE / "html_a_pdf.py")], check=True)


if __name__ == "__main__":
    main()
