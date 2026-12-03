# Finanzas y Machine Learning: lo que funciona y lo que no

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rbarrenago/finanzas-ml/blob/main/notebooks/inversion_y_machine_learning.ipynb)
[![Teoría en la web](https://img.shields.io/badge/teor%C3%ADa-GitHub%20Pages-2a6fdb)](https://rbarrenago.github.io/finanzas-ml/)

Material didáctico para aprender a la vez **educación financiera** y **Machine Learning aplicado**, pensado para Formación Profesional (FP).

Las finanzas son un laboratorio ideal para enseñar las trampas del ML: hay muchos datos gratuitos, mucho ruido y muy poca señal. Con datos reales de mercado, el alumnado comprueba por qué un modelo que parece acertar un 80 % puede no valer nada. Y aprende de paso conceptos que le servirán toda la vida: interés compuesto, costes, riesgo y diversificación.

## Dos itinerarios · Finanzas & ML Lab

- **Education Lab:** formación financiera y ML para alumnado de FP. Conserva las once unidades y el notebook original revisado.
- **[Quantitative Finance Lab](profesional/README.md):** para analistas, gestores e inversores. Tres laboratorios reproducibles de carteras, volatilidad y factores. [Web profesional](https://rbarrenago.github.io/finanzas-ml/profesional.html) (disponible al publicar esta versión).

| Laboratorio profesional | Notebook | Colab |
| --- | --- | --- |
| P01 Carteras y riesgo | [Jupyter](notebooks/profesional/01_carteras_riesgo.ipynb) | [Abrir](https://colab.research.google.com/github/rbarrenago/finanzas-ml/blob/main/notebooks/profesional/01_carteras_riesgo.ipynb) |
| P02 Volatilidad walk-forward | [Jupyter](notebooks/profesional/02_volatilidad_walk_forward.ipynb) | [Abrir](https://colab.research.google.com/github/rbarrenago/finanzas-ml/blob/main/notebooks/profesional/02_volatilidad_walk_forward.ipynb) |
| P03 Factores point-in-time | [Jupyter](notebooks/profesional/03_factores_point_in_time.ipynb) | [Abrir](https://colab.research.google.com/github/rbarrenago/finanzas-ml/blob/main/notebooks/profesional/03_factores_point_in_time.ipynb) |

Los laboratorios profesionales usan datos sintéticos por defecto, permiten CSV locales y no constituyen un sistema de trading. El material del aula usa precios ajustados en USD, sin conversión EUR, o unidades ficticias cuando no hay datos reales.

## Contenido del aula

| Recurso | Qué es |
| --- | --- |
| [Teoría para el aula (web)](https://rbarrenago.github.io/finanzas-ml/) | 11 unidades de teoría financiera, glosario castellano/euskera/inglés y propuesta de 6 sesiones |
| [`teoria/finanzas-para-programadores.md`](teoria/finanzas-para-programadores.md) | La misma teoría en Markdown, legible directamente en GitHub |
| [`notebooks/inversion_y_machine_learning.ipynb`](notebooks/inversion_y_machine_learning.ipynb) | Notebook práctico con datos reales de Yahoo Finance |

### El notebook

| Parte | Contenido |
| --- | --- |
| A | Simulador de aportaciones mensuales, efecto de las comisiones, caídas y tiempo de recuperación, invertir de golpe o en tramos |
| B | Cartera mixta frente a 100 % bolsa, rebalanceo y Monte Carlo con *block bootstrap* |
| C | ¿Puede el ML predecir la bolsa? Fuga de información, validación temporal con embargo, backtest con costes y búsquedas múltiples |
| D | Lo que sí se puede predecir: la volatilidad |
| E | Ejercicios en tres niveles, incluido un proyecto de aprendizaje por refuerzo |

## Cómo usarlo

**Opción 1: Google Colab (recomendada).** Pulsa el botón *Open in Colab* de arriba. No hay que instalar nada.

**Opción 2: en local.**

```bash
git clone https://github.com/rbarrenago/finanzas-ml.git
cd finanzas-ml
pip install -r requirements.txt
jupyter notebook notebooks/inversion_y_machine_learning.ipynb
```

Si no hay conexión a Yahoo Finance, el notebook genera datos sintéticos para que todo funcione y lo avisa claramente en la salida.

## Estructura del repositorio

```
├── notebooks/   notebook del aula y tres laboratorios profesionales
├── profesional/ guía profesional y ficha de investigación
├── teoria/      teoría en Markdown e imágenes
├── docs/        web de GitHub Pages (generada)
└── scripts/     build_site.py: regenera docs/ a partir de teoria/
```

Para actualizar la web después de editar la teoría:

```bash
pip install markdown
python scripts/build_site.py
```

## Financial Literacy Library

Biblioteca viva de formación financiera, fundamentos
matemáticos y aplicaciones de Machine Learning.

[Biblioteca financiera](bibliografia/README.md)

## Aviso

Material educativo. **No es asesoramiento financiero** ni una recomendación de compra de ningún producto. Las cifras históricas de la teoría son aproximadas y las rentabilidades pasadas no garantizan las futuras. La fiscalidad descrita es un resumen orientativo para Gipuzkoa; consulta siempre la normativa vigente.

## Licencia

- Contenido didáctico (teoría, textos e imágenes): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
- Código (notebook y scripts): [MIT](LICENSE).

Autor: Raul ([@rbarrenago](https://github.com/rbarrenago)) · IES Xabier Zubiri-Manteo BHI, Donostia-San Sebastián.
