#!/usr/bin/env python3
"""Une los temas en un solo PDF con índice clicable.

Pasos: junta los .md, pandoc crea un HTML con índice, Chrome lo imprime a PDF.
Uso: python3 crear_pdf.py
Necesita pandoc y Google Chrome.
"""
import pathlib
import re
import subprocess
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FILES = [
    "temas/00-la-historia-completa.md", "temas/07-resumen-una-pagina.md",
    "temas/01-infraestructura.md", "temas/02-redes-y-datos.md", "temas/03-software-nvidia.md",
    "temas/04-operaciones-y-monitoreo.md", "temas/05-fundamentos-de-ia.md", "temas/06-siglas.md",
]


def clean(text):
    text = re.sub(r"<!-- nav -->.*?<!-- /nav -->\n?", "", text, flags=re.S)
    text = re.sub(r"<!-- fuentes -->.*?<!-- /fuentes -->\n?", "", text, flags=re.S)
    text = text.replace("](../infografias/", "](infografias/")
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
    pdf = OUT / "notas-nca-aiio.pdf"
    if pdf.exists():
        pdf.unlink()
    args = ["--headless", "--disable-gpu", "--no-pdf-header-footer",
            f"--user-data-dir={OUT / '.chrome-tmp'}", f"--print-to-pdf={pdf}", html.as_uri()]
    try:
        subprocess.run([CHROME] + args, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError):
        # Dentro de un sandbox Chrome no arranca. Lo lanza el sistema con "open".
        subprocess.run(["open", "-n", "-a", "Google Chrome", "--args"] + args, check=True)
        for _ in range(60):
            if pdf.exists() and pdf.stat().st_size > 0:
                break
            time.sleep(1)
    if not pdf.exists():
        raise SystemExit("No se pudo crear el PDF. Abre el HTML y usa Cmd+P, Guardar como PDF.")
    print("ok", pdf)


if __name__ == "__main__":
    main()
