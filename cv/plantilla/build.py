"""Genera HTML y PDF (o LaTeX + PDF opcional) a partir de cv.md o carta.md.

Solo usa la librería estándar de Python. No requiere instalar paquetes.

Uso:
    python cv/plantilla/build.py postulaciones/<carpeta>
    python cv/plantilla/build.py postulaciones/<carpeta> --carta
    python cv/plantilla/build.py postulaciones/<carpeta> --carta --en
    python cv/plantilla/build.py postulaciones/<carpeta> --solo-html
    python cv/plantilla/build.py postulaciones/<carpeta> --latex
    python cv/plantilla/build.py postulaciones/<carpeta> --latex --solo-tex
    python cv/plantilla/build.py postulaciones/<carpeta> --nombre Nombre_Apellido

Formato esperado del archivo .md:
    # Nombre Apellido
    **Título profesional**
    línea de contacto con [links](url)
    ## Sección
    **Puesto** | Empresa | Fechas
    - bullet
    **Etiqueta:** lista de habilidades
"""

import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

PLANTILLA_HTML = Path(__file__).with_name("cv_ats.html")
PLANTILLA_TEX = Path(__file__).with_name("cv_ats.tex")

LATEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "·": r"\textperiodcentered{}",
}

INLINE_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*")


def normalizar_nombre_archivo(nombre: str) -> str:
    """Convierte 'María José Gómez' en 'Maria_Jose_Gomez'."""
    sin_tildes = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode("ascii")
    limpio = re.sub(r"[^A-Za-z0-9]+", "_", sin_tildes).strip("_")
    return limpio or "Candidato"


def parsear_md(md: str):
    """Separa encabezado (nombre, líneas de subtítulo/contacto) y cuerpo."""
    lineas = [l.rstrip() for l in md.splitlines()]
    i = 0
    while i < len(lineas) and not lineas[i].startswith("# "):
        i += 1
    if i >= len(lineas):
        sys.exit("Error: el archivo .md debe empezar con '# Nombre Apellido'.")

    nombre = lineas[i][2:].strip()
    encabezado = []
    i += 1
    while i < len(lineas) and not lineas[i].startswith("## "):
        if lineas[i].strip():
            l = lineas[i].strip()
            es_titulo = l.startswith("**") and l.endswith("**")
            if es_titulo:
                l = l[2:-2]
            encabezado.append((l, es_titulo))
        i += 1

    return nombre, encabezado, lineas[i:]


def detectar_ingles(md: str, forzar_en: bool) -> bool:
    if forzar_en:
        return True
    muestra = md[:800].lower()
    senales_en = ("cover letter", "dear ", "professional summary", "work experience", "skills", "education")
    senales_es = ("carta de presentación", "carta de presentacion", "estimad", "perfil profesional", "experiencia", "educación", "habilidades")
    score_en = sum(1 for s in senales_en if s in muestra)
    score_es = sum(1 for s in senales_es if s in muestra)
    return score_en > score_es


# -------------------- HTML --------------------

def inline_html(texto: str) -> str:
    partes = []
    pos = 0
    for m in INLINE_RE.finditer(texto):
        partes.append(html.escape(texto[pos:m.start()]))
        if m.group(1) is not None:
            url = html.escape(m.group(2), quote=True)
            etiqueta = html.escape(m.group(1))
            partes.append(f'<a href="{url}">{etiqueta}</a>')
        else:
            partes.append(f"<strong>{inline_html(m.group(3))}</strong>")
        pos = m.end()
    partes.append(html.escape(texto[pos:]))
    return "".join(partes)


def md_a_html(md: str, es_carta: bool, es_en: bool) -> tuple[str, str]:
    nombre, encabezado, cuerpo = parsear_md(md)

    salida = ["<header>", f"  <h1>{html.escape(nombre)}</h1>"]
    for idx, (linea, es_titulo) in enumerate(encabezado):
        clase = "subtitle" if (es_titulo or idx == 0) else "contact"
        salida.append(f'  <p class="{clase}">{inline_html(linea)}</p>')
    salida.append("</header>")

    en_lista = False
    pendiente_vacia = False
    en_entrada = False
    ultimo_es_p = False

    for l in cuerpo:
        if l.startswith("- "):
            if not en_lista:
                salida.append("<ul>")
                en_lista = True
            salida.append(f"  <li>{inline_html(l[2:].strip())}</li>")
            pendiente_vacia = False
            ultimo_es_p = False
            continue
        if en_lista:
            salida.append("</ul>")
            en_lista = False
            pendiente_vacia = False
        if not l.strip():
            pendiente_vacia = True
            continue
        if l.startswith("## "):
            salida.append(f"<h2>{html.escape(l[3:].strip())}</h2>")
            pendiente_vacia = False
            en_entrada = False
            ultimo_es_p = False
            continue
        if not pendiente_vacia and en_entrada and ultimo_es_p and not l.startswith("**"):
            salida[-1] = salida[-1][:-4] + f"<br>{inline_html(l.strip())}</p>"
            continue

        es_entry = (not es_carta) and l.startswith("**") and ("|" in l)
        clase_p = ' class="entry"' if es_entry else ""
        salida.append(f"<p{clase_p}>{inline_html(l.strip())}</p>")
        en_entrada = l.startswith("**")
        ultimo_es_p = True
        pendiente_vacia = False

    if en_lista:
        salida.append("</ul>")

    contenido = "\n".join(salida)
    lang = "en" if es_en else "es"
    body_class = "carta" if es_carta else "cv"
    plantilla = PLANTILLA_HTML.read_text(encoding="utf-8")
    documento = (
        plantilla.replace("%%LANG%%", lang)
        .replace("%%TITULO%%", html.escape(nombre))
        .replace("%%BODY_CLASS%%", body_class)
        .replace("%%CONTENIDO%%", contenido)
    )
    return nombre, documento


def buscar_navegador() -> str | None:
    """Busca Chrome, Edge o Chromium instalado para imprimir PDF sin dependencias."""
    candidatos = [
        # PATH
        "chrome",
        "google-chrome",
        "chromium",
        "chromium-browser",
        "msedge",
        "microsoft-edge",
    ]
    for cmd in candidatos:
        encontrado = shutil.which(cmd)
        if encontrado:
            return encontrado

    rutas_fijas = []
    if sys.platform == "win32":
        bases = [
            os.environ.get("PROGRAMFILES", r"C:\Program Files"),
            os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"),
            os.environ.get("LOCALAPPDATA", ""),
        ]
        relativas = [
            r"Google\Chrome\Application\chrome.exe",
            r"Microsoft\Edge\Application\msedge.exe",
            r"BraveSoftware\Brave-Browser\Application\brave.exe",
        ]
        for base in bases:
            if base:
                for rel in relativas:
                    rutas_fijas.append(Path(base) / rel)
    elif sys.platform == "darwin":
        rutas_fijas = [
            Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
            Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
            Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
        ]

    for ruta in rutas_fijas:
        if ruta.exists():
            return str(ruta)
    return None


def compilar_pdf_con_navegador(archivo_html: Path, destino_pdf: Path) -> bool:
    navegador = buscar_navegador()
    if not navegador:
        return False

    uri = archivo_html.resolve().as_uri()
    for flag_headless in ("--headless=new", "--headless"):
        cmd = [
            navegador,
            flag_headless,
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={destino_pdf.resolve()}",
            uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
        if res.returncode == 0 and destino_pdf.exists() and destino_pdf.stat().st_size > 0:
            return True
    return False


# -------------------- LaTeX (opcional) --------------------

def escapar_tex(texto: str) -> str:
    return "".join(LATEX_ESCAPES.get(c, c) for c in texto)


def inline_tex(texto: str) -> str:
    partes = []
    pos = 0
    for m in INLINE_RE.finditer(texto):
        partes.append(escapar_tex(texto[pos:m.start()]))
        if m.group(1) is not None:
            url = m.group(2).replace("%", r"\%").replace("#", r"\#")
            partes.append(rf"\href{{{url}}}{{{escapar_tex(m.group(1))}}}")
        else:
            partes.append(rf"\textbf{{{inline_tex(m.group(3))}}}")
        pos = m.end()
    partes.append(escapar_tex(texto[pos:]))
    return "".join(partes)


def md_a_tex(md: str) -> tuple[str, str]:
    nombre, encabezado, cuerpo = parsear_md(md)
    salida = [r"\begin{center}", rf"{{\LARGE \textbf{{{escapar_tex(nombre)}}}}}\\"]
    salida.append("\\\\\n".join(inline_tex(linea) for linea, _ in encabezado))
    salida.append(r"\end{center}")

    en_lista = False
    pendiente_vacia = False
    en_entrada = False
    for l in cuerpo:
        if l.startswith("- "):
            if not en_lista:
                salida.append(r"\begin{itemize}")
                en_lista = True
            salida.append(rf"  \item {inline_tex(l[2:].strip())}")
            pendiente_vacia = False
            continue
        if en_lista:
            salida.append(r"\end{itemize}")
            en_lista = False
            pendiente_vacia = False
        if not l.strip():
            pendiente_vacia = True
            continue
        if l.startswith("## "):
            salida.append("")
            salida.append(rf"\section*{{{escapar_tex(l[3:].strip())}}}")
            pendiente_vacia = False
            en_entrada = False
            continue
        if not pendiente_vacia and en_entrada and not l.startswith("**"):
            salida[-1] += r"\\"
            salida.append(inline_tex(l.strip()))
            continue
        if pendiente_vacia and not salida[-1].startswith((r"\section", r"\end{itemize}")):
            salida.append("")
        salida.append(inline_tex(l.strip()))
        en_entrada = l.startswith("**")
        pendiente_vacia = False
    if en_lista:
        salida.append(r"\end{itemize}")

    contenido = "\n".join(salida).strip()
    documento = PLANTILLA_TEX.read_text(encoding="utf-8").replace("%%CONTENIDO%%", contenido)
    return nombre, documento


def compilar_latex(tex: str, destino_pdf: Path):
    if not shutil.which("pdflatex"):
        sys.exit("Error: pdflatex no está en el PATH. Usá el modo HTML por defecto (sin --latex).")
    with tempfile.TemporaryDirectory() as tmp:
        fuente = Path(tmp) / f"{destino_pdf.stem}.tex"
        fuente.write_text(tex, encoding="utf-8")
        resultado = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", fuente.name],
            cwd=tmp,
            capture_output=True,
            text=True,
            errors="replace",
        )
        pdf = Path(tmp) / destino_pdf.name
        if resultado.returncode != 0 or not pdf.exists():
            print(resultado.stdout[-3000:])
            sys.exit("Error compilando el PDF con pdflatex.")
        shutil.copy(pdf, destino_pdf)
        paginas = re.search(r"\((\d+) pages?", resultado.stdout)
        print(f"PDF (LaTeX): {destino_pdf} ({paginas.group(1) if paginas else '?'} paginas)")


# -------------------- CLI --------------------

def main():
    parser = argparse.ArgumentParser(description="Genera HTML/PDF (o LaTeX/PDF) desde cv.md o carta.md.")
    parser.add_argument("carpeta", help="Carpeta de la postulación (donde vive cv.md o carta.md)")
    parser.add_argument("--carta", action="store_true", help="Compila carta.md en lugar de cv.md")
    parser.add_argument("--en", action="store_true", help="Fuerza idioma inglés (nombra Cover_Letter.pdf)")
    parser.add_argument("--solo-html", action="store_true", help="Genera solo el .html sin invocar navegador")
    parser.add_argument("--latex", action="store_true", help="Compila con LaTeX (requiere pdflatex)")
    parser.add_argument("--solo-tex", action="store_true", help="Con --latex, genera solo el archivo .tex")
    parser.add_argument("--nombre", help="Fuerza el prefijo del PDF (ej. Maria_Gomez)")
    args = parser.parse_args()

    carpeta = Path(args.carpeta)
    archivo_md = carpeta / ("carta.md" if args.carta else "cv.md")
    if not archivo_md.exists():
        sys.exit(f"Error: no existe {archivo_md}")

    md = archivo_md.read_text(encoding="utf-8")
    es_en = detectar_ingles(md, args.en)

    if args.carta:
        sufijo = "Cover_Letter" if es_en else "Carta"
        base_intermedio = "carta"
    else:
        sufijo = "CV"
        base_intermedio = "cv"

    if args.latex:
        nombre, tex = md_a_tex(md)
        prefijo = args.nombre or normalizar_nombre_archivo(nombre)
        archivo_tex = carpeta / f"{base_intermedio}.tex"
        archivo_tex.write_text(tex, encoding="utf-8")
        print(f"TeX: {archivo_tex}")
        if not args.solo_tex:
            compilar_latex(tex, carpeta / f"{prefijo}_{sufijo}.pdf")
        return

    nombre, doc_html = md_a_html(md, es_carta=args.carta, es_en=es_en)
    prefijo = args.nombre or normalizar_nombre_archivo(nombre)
    archivo_html = carpeta / f"{base_intermedio}.html"
    archivo_html.write_text(doc_html, encoding="utf-8")
    print(f"HTML: {archivo_html}")

    if args.solo_html:
        return

    destino_pdf = carpeta / f"{prefijo}_{sufijo}.pdf"
    if compilar_pdf_con_navegador(archivo_html, destino_pdf):
        print(f"PDF: {destino_pdf}")
    else:
        print(
            f"No se encontró Chrome/Edge para generar el PDF automáticamente.\n"
            f"Abrí {archivo_html} en tu navegador, tocá Ctrl+P -> 'Guardar como PDF' "
            f"(sin encabezados ni pies de página) y guardalo como {destino_pdf.name}."
        )


if __name__ == "__main__":
    main()
