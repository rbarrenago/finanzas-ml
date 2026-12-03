"""Genera docs/index.html (GitHub Pages) a partir de teoria/finanzas-para-programadores.md.

Uso:  pip install markdown
      python scripts/build_site.py
"""
import re
import html
from pathlib import Path

import markdown

USUARIO = "rbarrenago"
REPO = "finanzas-ml"
RAMA = "main"

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "teoria" / "finanzas-para-programadores.md"
DESTINO = RAIZ / "docs" / "index.html"

URL_REPO = f"https://github.com/{USUARIO}/{REPO}"
URL_NOTEBOOK = f"{URL_REPO}/blob/{RAMA}/notebooks/inversion_y_machine_learning.ipynb"
URL_COLAB = f"https://colab.research.google.com/github/{USUARIO}/{REPO}/blob/{RAMA}/notebooks/inversion_y_machine_learning.ipynb"


def slug_github(texto, separador="-"):
    # Imita los anclajes de GitHub: minúsculas, sin puntuación, espacios -> guiones.
    texto = re.sub(r"[^\w\- ]", "", texto.lower())
    return texto.replace(" ", separador)


def proteger_formulas(md):
    formulas = []

    def guardar(m, display):
        formulas.append((m.group(1).strip(), display))
        return f"@@FORMULA{len(formulas) - 1}@@"

    md = re.sub(r"\$\$(.+?)\$\$", lambda m: guardar(m, True), md, flags=re.S)
    md = re.sub(r"(?<![\w$])\$([^$\n]+?)\$(?![\w$])", lambda m: guardar(m, False), md)
    return md, formulas


def restaurar_formulas(htm, formulas):
    for i, (tex, display) in enumerate(formulas):
        tex = html.escape(tex)
        bloque = f'<div class="math">\\[{tex}\\]</div>' if display else f"\\({tex}\\)"
        htm = htm.replace(f"<p>@@FORMULA{i}@@</p>", bloque).replace(f"@@FORMULA{i}@@", bloque)
    return htm


PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Finanzas para programadores: teoría para el aula</title>
<meta name="description" content="Teoría financiera y trampas del Machine Learning en finanzas, con notebook práctico para FP.">
<script>window.MathJax = {{ tex: {{ inlineMath: [['\\\\(', '\\\\)']] }} }};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<style>
  :root {{ --texto:#1f2328; --suave:#59636e; --borde:#d1d9e0; --fondo-alt:#f6f8fa; --acento:#2a6fdb; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --texto:#e6edf3; --suave:#9198a1; --borde:#3d444d; --fondo-alt:#151b23; --acento:#4c8df6; }}
    body {{ background:#0d1117; }}
    img {{ background:#fff; border-radius:6px; }}
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font:17px/1.6 -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; color:var(--texto); }}
  header {{ border-bottom:1px solid var(--borde); background:var(--fondo-alt); }}
  .barra {{ max-width:860px; margin:0 auto; padding:14px 20px; display:flex; gap:12px; flex-wrap:wrap; align-items:center; }}
  .barra strong {{ margin-right:auto; }}
  .boton {{ display:inline-block; padding:6px 12px; border:1px solid var(--borde); border-radius:6px; text-decoration:none; color:var(--texto); font-size:15px; }}
  .boton.principal {{ background:var(--acento); border-color:var(--acento); color:#fff; }}
  main {{ max-width:860px; margin:0 auto; padding:8px 20px 60px; }}
  h1 {{ font-size:2rem; line-height:1.25; }}
  h2 {{ margin-top:2.4em; padding-bottom:.3em; border-bottom:1px solid var(--borde); }}
  a {{ color:var(--acento); }}
  table {{ border-collapse:collapse; width:100%; margin:1em 0; font-size:15px; display:block; overflow-x:auto; }}
  th, td {{ border:1px solid var(--borde); padding:6px 10px; text-align:left; vertical-align:top; }}
  th {{ background:var(--fondo-alt); }}
  code {{ background:var(--fondo-alt); padding:.1em .35em; border-radius:4px; font-size:.9em; }}
  blockquote {{ margin:1em 0; padding:.4em 1em; border-left:4px solid var(--acento); background:var(--fondo-alt); color:var(--suave); }}
  img {{ max-width:100%; height:auto; }}
  .math {{ overflow-x:auto; }}
  footer {{ max-width:860px; margin:0 auto; padding:20px; color:var(--suave); font-size:14px; border-top:1px solid var(--borde); }}
</style>
</head>
<body>
<header><div class="barra">
  <strong>Finanzas y Machine Learning</strong>
  <a class="boton principal" href="{colab}">Abrir el notebook en Colab</a>
  <a class="boton" href="{notebook}">Ver el notebook</a>
  <a class="boton" href="index.html">Aula</a>
  <a class="boton" href="profesional.html">Laboratorio profesional</a>
  <a class="boton" href="{repo}">Repositorio</a>
</div></header>
<main>
{contenido}
</main>
<footer>Material educativo, no asesoramiento financiero. Contenido bajo licencia CC BY 4.0 · <a href="{repo}">{repo}</a></footer>
</body>
</html>
"""


def main():
    md = ORIGEN.read_text(encoding="utf-8")
    md = md.replace("../notebooks/inversion_y_machine_learning.ipynb", URL_NOTEBOOK)
    md, formulas = proteger_formulas(md)
    conv = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"slugify": slug_github}},
    )
    contenido = restaurar_formulas(conv.convert(md), formulas)
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    DESTINO.write_text(
        PLANTILLA.format(contenido=contenido, colab=URL_COLAB, notebook=URL_NOTEBOOK, repo=URL_REPO),
        encoding="utf-8",
    )
    print(f"Generado {DESTINO.relative_to(RAIZ)}")
    pro = (RAIZ / "profesional" / "README.md").read_text(encoding="utf-8")
    pro = pro.replace("../notebooks/profesional/", f"{URL_REPO}/blob/{RAMA}/notebooks/profesional/")
    pro = pro.replace("(ficha-investigacion.md)", f"({URL_REPO}/blob/{RAMA}/profesional/ficha-investigacion.md)")
    pro, formulas = proteger_formulas(pro)
    conv = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"], extension_configs={"toc": {"slugify": slug_github}})
    body = restaurar_formulas(conv.convert(pro), formulas)
    # Añadir enlaces directos a Colab de los tres laboratorios.
    names = ["01_carteras_riesgo", "02_volatilidad_walk_forward", "03_factores_point_in_time"]
    links = " · ".join(f'<a href="https://colab.research.google.com/github/{USUARIO}/{REPO}/blob/{RAMA}/notebooks/profesional/{name}.ipynb">P{i:02d} en Colab</a>' for i,name in enumerate(names,1))
    body = '<p class="barra">' + links + '</p>' + body
    page = PLANTILLA.format(contenido=body, colab=URL_COLAB, notebook=URL_NOTEBOOK, repo=URL_REPO)
    page = page.replace("Finanzas para programadores: teoría para el aula", "Quantitative Finance Lab · Finanzas y ML").replace("Abrir el notebook en Colab", "Notebook del aula en Colab").replace("Ver el notebook", "Notebook del aula")
    page = page.replace("Teoría financiera y trampas del Machine Learning en finanzas, con notebook práctico para FP.", "Laboratorio de finanzas cuantitativas y Machine Learning para profesionales.")
    (DESTINO.parent / "profesional.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
