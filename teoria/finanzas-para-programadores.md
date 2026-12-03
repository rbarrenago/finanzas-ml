# Finanzas para programadores: teoría para el aula

Material de apoyo para el notebook [`inversion_y_machine_learning.ipynb`](../notebooks/inversion_y_machine_learning.ipynb).

## Índice

- [Introducción](#introducción)
- [Unidad 1. Ahorro, inflación e interés compuesto](#unidad-1-ahorro-inflación-e-interés-compuesto)
- [Unidad 2. Los activos básicos: efectivo, bonos y acciones](#unidad-2-los-activos-básicos-efectivo-bonos-y-acciones)
- [Unidad 3. Índices, fondos de inversión, fondos indexados y ETFs](#unidad-3-índices-fondos-de-inversión-fondos-indexados-y-etfs)
- [Unidad 4. Los costes y su efecto compuesto](#unidad-4-los-costes-y-su-efecto-compuesto)
- [Unidad 5. Medir el riesgo: volatilidad, caídas y comportamiento](#unidad-5-medir-el-riesgo-volatilidad-caídas-y-comportamiento)
- [Unidad 6. Aportaciones periódicas o invertir de golpe](#unidad-6-aportaciones-periódicas-o-invertir-de-golpe)
- [Unidad 7. Diversificación, asignación de activos y rebalanceo](#unidad-7-diversificación-asignación-de-activos-y-rebalanceo)
- [Unidad 8. Incertidumbre y simulación Monte Carlo](#unidad-8-incertidumbre-y-simulación-monte-carlo)
- [Unidad 9. ¿Se puede predecir el mercado? Las trampas del ML en finanzas](#unidad-9-se-puede-predecir-el-mercado-las-trampas-del-ml-en-finanzas)
- [Unidad 10. Volatilidad agrupada y gestión del riesgo](#unidad-10-volatilidad-agrupada-y-gestión-del-riesgo)
- [Unidad 11. Fiscalidad básica para un residente en Gipuzkoa](#unidad-11-fiscalidad-básica-para-un-residente-en-gipuzkoa)
- [Glosario trilingüe](#glosario-trilingüe)
- [Propuesta de sesiones y fuentes](#propuesta-de-sesiones-y-fuentes)

## Introducción

Este documento da la teoría financiera mínima para que el alumnado entienda el contexto del notebook `inversion_y_machine_learning.ipynb`. Cada unidad explica un concepto, lo ilustra con un ejemplo numérico y señala la parte del notebook donde se ve con datos reales.

**Por qué en una asignatura de Machine Learning.** Las finanzas son un dominio con datos abundantes y gratuitos, mucho ruido y poca señal. Eso las convierte en el mejor laboratorio para enseñar las trampas del ML: fuga de información, validación temporal, sobreajuste y comparación honesta con un baseline. De paso, el alumnado adquiere educación financiera que le servirá toda la vida.

**Cómo usarlo.** Las unidades 1 a 8 son finanzas puras y se pueden explicar sin programar. Las unidades 9 y 10 conectan con el ML. La unidad 11 adapta la fiscalidad a Gipuzkoa. Al final hay un glosario trilingüe y una propuesta de sesiones.

| Unidad | Concepto | Notebook |
| --- | --- | --- |
| 1 | Ahorro, inflación e interés compuesto | Parte A |
| 2 | Efectivo, bonos y acciones | Parte B.1 |
| 3 | Índices, fondos y ETFs | Parte 0.2 |
| 4 | Los costes | Parte A.1 |
| 5 | Medir el riesgo | Parte A.2 |
| 6 | Aportaciones periódicas o de golpe | Parte A.3 |
| 7 | Diversificación y rebalanceo | Parte B.1 |
| 8 | Incertidumbre y Monte Carlo | Parte B.2 |
| 9 | ¿Se puede predecir el mercado? | Parte C |
| 10 | Volatilidad y gestión del riesgo | Parte D |
| 11 | Fiscalidad en Gipuzkoa | — |

> Material educativo. No es asesoramiento financiero ni una recomendación de compra de ningún producto. Las cifras históricas son aproximadas y las rentabilidades pasadas no garantizan las futuras.

### Antes de empezar: protocolo de investigación

- Anota el objetivo y el benchmark antes de ver los resultados. Distingue hipótesis de resultados.
- Distingue retorno nominal/real y divisa base. En el notebook la base predeterminada es USD y los importes son unidades monetarias; no representan una inversión en EUR. Los datos sintéticos no son cotizaciones.
- Separa entrenamiento, validación cronológica y test final. Un test consultado para cambiar decisiones deja de ser independiente.
- El precio ajustado del ETF ya incorpora sus gastos de gestión: los costes simulados son adicionales. Se distingue la caída de un índice sin aportaciones de la evolución de un saldo con flujos.
- En el backtest la señal se calcula al cierre y se supone ejecución al cierre siguiente. Faltan impuestos, slippage y capacidad; los resultados son experimentales.

## Unidad 1. Ahorro, inflación e interés compuesto

**Idea clave:** si hay inflación positiva, el efectivo no remunerado pierde poder adquisitivo; una inversión con rentabilidad positiva constante crece de forma compuesta. Las inversiones también pueden perder valor.

**Inflación.** Es la subida general de precios. El Banco Central Europeo intenta mantenerla cerca del 2 % anual. Con un 2 % de inflación, 10.000 € guardados en un cajón compran dentro de 20 años lo que hoy compran unos 6.700 €.

**Interés compuesto.** Las ganancias o pérdidas se aplican sobre el capital acumulado. Con una tasa constante, la evolución es exponencial.

$$
V_n = V_0 \, (1 + r)^n
$$

Con aportaciones periódicas iguales $A$ al final de cada periodo, sin capital inicial, el valor acumulado es (para r=0, V=A·n). Si hay capital inicial, se suma su valor compuesto:

$$
V_n = A \, \frac{(1 + r)^n - 1}{r}
$$

**Ejemplo.** 10.000 € al 6 % anual se convierten en unos 17.900 € en 10 años y en unos 42.900 € en 25 años. Los últimos 15 años aportan mucho más que los primeros 10: el tiempo es la variable más importante.

**Regla del 72.** Dividiendo 72 entre la rentabilidad anual en % obtienes los años que tarda en duplicarse el capital. Al 6 %, unos 12 años; al 2 %, unos 36.

**Rentabilidad nominal y real.** La nominal es la que ves en el extracto. La real descuenta la inflación: un 6 % nominal con un 2 % de inflación es aproximadamente un 4 % real.

**En el notebook:** la función `simular_aportaciones` de la Parte A aplica exactamente estas fórmulas, mes a mes.

**Para el aula:** programad la fórmula del valor con aportaciones en una línea de Python y comprobad el resultado contra un bucle que sume mes a mes. ¿Coinciden? ¿Por qué podría haber pequeñas diferencias?

## Unidad 2. Los activos básicos: efectivo, bonos y acciones

**Idea clave:** a más rentabilidad esperada, más riesgo. No existe la rentabilidad alta sin riesgo; quien la promete está engañando o no la entiende.

**Efectivo, depósitos y monetarios.** Los depósitos dinerarios elegibles de entidades adheridas están cubiertos generalmente hasta 100.000 € por depositante y entidad. Los fondos monetarios son fondos de inversión: pueden perder valor y el FGD no cubre pérdidas de mercado. La cobertura de custodia por no restitución es distinta. Véase [Banco de España](https://clientebancario.bde.es/pcb/es/blog/que-tipos-de-productos-estan-garantizados-por-el-fgd-.html).

**Renta fija (bonos).** Un bono es un préstamo a un Estado o a una empresa a cambio de un interés. Su precio baja cuando suben los tipos de interés y sube cuando bajan. El riesgo principal es que el emisor no pague (riesgo de crédito) y que suban los tipos (riesgo de tipo de interés).

**Renta variable (acciones).** Una acción representa una parte del capital de una empresa. El retorno combina dividendos y variación del precio, que depende también de las expectativas y valoración. Puede sufrir pérdidas severas y no garantiza superar a otros activos.

| Activo | Rentabilidad real a largo plazo (aprox.) | Volatilidad anual (aprox.) | Peor caída histórica (aprox.) |
| --- | --- | --- | --- |
| Efectivo | 0–1 % | < 1 % | La inflación lo erosiona |
| Bonos de calidad | 1–3 % | 4–7 % | −10 a −20 % (2022) |
| Acciones globales | 4–7 % | 15–20 % | −50 % o más (2008) |

*Cifras orientativas, no datos medidos. El notebook calcula las reales.*

**En el notebook:** la Parte B.1 compara una cartera 100 % acciones con una mixta de acciones y bonos.

**Para el aula:** ¿por qué tiene sentido económico que las acciones rindan más que los bonos? Pista: piensa en quién cobra primero si la empresa quiebra.

## Unidad 3. Índices, fondos de inversión, fondos indexados y ETFs

**Idea clave:** en lugar de elegir empresas, puedes comprar «todo el mercado» de una vez y a muy bajo coste.

**Índice bursátil.** Es una lista ponderada de empresas que resume un mercado, como un promedio. Ejemplos: el IBEX 35 (35 grandes empresas españolas), el S&P 500 (500 grandes de EE. UU.) y el MSCI World (unas 1.400 empresas de países desarrollados). Para un informático: un índice es una media ponderada por capitalización que se recalcula cada pocos segundos.

**Fondo de inversión.** Reúne el dinero de muchos partícipes y lo invierte una gestora profesional. Compras participaciones, cuyo precio (valor liquidativo) se calcula una vez al día.

**Gestión activa y pasiva.**

| | Gestión activa | Gestión pasiva (indexada) |
| --- | --- | --- |
| Objetivo | Batir al índice eligiendo empresas | Copiar al índice |
| Coste anual típico | 1,5–2,5 % | 0,05–0,4 % |
| Resultado a 15 años | La gran mayoría queda por detrás de su índice | El índice menos su pequeño coste |

Los informes SPIVA comparan fondos activos con benchmarks; la tasa de infrarendimiento depende de región, categoría, moneda, periodo y metodología. Consultad una edición fechada y su universo antes de citar un porcentaje.

**Fondo indexado y ETF.** Un fondo indexado busca replicar un índice. Un ETF cotiza en bolsa y puede ser indexado o activo. En España, el diferimiento por traspaso entre fondos exige cumplir requisitos legales; en general no se aplica a ETF (unidad 11).

**En el notebook:** usamos ETFs (SPY, AGG) porque sus precios históricos son gratuitos y largos. Sirven de aproximación a cualquier fondo que siga el mismo índice.

**Para el aula:** si una proporción elevada de fondos no bate a su índice, ¿qué nos dice eso sobre un modelo de ML entrenado con los mismos datos públicos?

## Unidad 4. Los costes y su efecto compuesto

**Idea clave:** la rentabilidad del mercado no la controlas; los costes, sí. Y los costes también se componen, pero en tu contra.

**TER (gastos corrientes).** Es el porcentaje anual que el fondo descuenta de tu dinero por gestionarlo: comisión de gestión, de depósito y otros gastos. No aparece como un cargo en tu cuenta. Se descuenta cada día del valor liquidativo, por eso pasa desapercibido. Se consulta en el documento de datos fundamentales (KID) de cada fondo.

**Por qué importa tanto.** Un 2 % parece poco frente a un 6 % de rentabilidad, pero es un tercio de ella cada año. Compuesto durante décadas, la diferencia se agranda.

![Evolución de 10.000 € a 25 años con costes del 0,2 % y del 2 %](img/coste-ter.png)

Con el mismo mercado y el mismo riesgo, el fondo caro deja unos 14.300 € menos a 25 años sobre una inversión de 10.000 €. Con aportaciones mensuales, la proporción perdida es parecida.

**Otros costes que hay que mirar:** comisiones de compra y venta, custodia, cambio de divisa y la diferencia entre el precio de compra y de venta (*spread*) en los ETFs.

**En el notebook:** la Parte A.1 repite este cálculo con datos históricos reales y aportaciones mensuales. Cambiad `TER_CARO` y observad el resultado.

**Para el aula:** buscad el KID de dos fondos reales, uno de un banco y otro indexado, y comparad sus gastos corrientes. ¿Qué diferencia en euros supondría a 30 años para 200 € al mes?

## Unidad 5. Medir el riesgo: volatilidad, caídas y comportamiento

**Idea clave:** el riesgo abarca pérdidas de capital, liquidez, inflación, crédito, divisa y la capacidad del inversor para soportarlos. La volatilidad y el drawdown son medidas parciales.

**Volatilidad.** Es la desviación típica de las rentabilidades, normalmente anualizada. Con datos diarios se multiplica por la raíz de 252, el número aproximado de sesiones bursátiles al año.

$$
\sigma_{anual} = \sigma_{diaria} \cdot \sqrt{252}
$$

Una volatilidad anualizada del 16 % mide dispersión histórica o estimada, no un rango garantizado de retornos. La regla de aproximadamente dos tercios dentro de una desviación típica requiere normalidad y supuestos que suelen fallar en mercados financieros.

**Caída máxima (*drawdown*).** Mide cuánto está la cartera por debajo de su máximo anterior. Es la cifra que el inversor siente, mucho más que la volatilidad.

$$
DD_t = \frac{P_t}{\max_{s \le t} P_s} - 1
$$

**Tiempo de recuperación.** Es lo que tarda en volver al máximo anterior. Ejemplos aproximados del S&P 500:

| Crisis | Caída (aprox.) | Duración de la caída | Recuperación del máximo (aprox.) |
| --- | --- | --- | --- |
| Covid (2020) | −34 % | Algo más de un mes | Unos 5 meses |
| Crisis financiera (2007–2009) | −55 % | 17 meses | Unos 4–5 años con dividendos |
| Burbuja punto com (2000–2002) | −49 % | 2 años y medio | Unos 5–7 años |

*Cifras redondeadas; el notebook calcula las exactas.*

**Finanzas conductuales.** Los humanos sentimos una pérdida aproximadamente el doble que una ganancia del mismo tamaño (aversión a la pérdida, Kahneman y Tversky). Por eso muchos inversores venden tras una caída y se pierden la recuperación. Otros sesgos frecuentes son el exceso de confianza, el efecto rebaño y mirar la cartera demasiado a menudo.

**En el notebook:** la Parte A.2 dibuja el *drawdown*, lista las peores caídas y traduce la peor pérdida en unidades monetarias de una cartera sin aportaciones.

**Para el aula:** discutid una cartera ficticia de 50.000 € que cae a 27.500 €. No es necesario compartir datos personales; comparad escenarios de liquidez, horizonte y recuperación.

## Unidad 6. Aportaciones periódicas o invertir de golpe

**Idea clave:** invertir de golpe suele superar a repartir una entrada cuando existe prima de riesgo positiva, pero el resultado depende del periodo y de los costes de oportunidad. Mantener liquidez también puede ser adecuado para ciertas necesidades.

**Aportaciones periódicas.** Invertir una cantidad fija cada mes (en inglés *dollar-cost averaging*) es lo natural para quien ahorra de su sueldo. Cuando el mercado baja, la misma cantidad compra más participaciones. Así el precio medio de compra se suaviza.

**Con un capital ya ahorrado.** Hay dos opciones:

- **De golpe:** todo el dinero empieza a trabajar desde el primer día. Como el mercado sube más años de los que baja, suele ganar en torno a dos de cada tres veces.
- **En tramos (6–12 meses):** se pierde algo de rentabilidad esperada a cambio de evitar el peor escenario emocional, que es invertirlo todo justo antes de una caída.

La decisión combina horizonte, necesidades de liquidez, capacidad de asumir pérdidas, riesgo y preferencias; no es solo psicológica.

**En el notebook:** la Parte A.3 prueba las dos opciones para cada mes de la historia y cuenta cuántas veces gana cada una a 10 años.

**Para el aula:** este experimento es un ejemplo de *backtest* con todas las ventanas posibles. ¿Por qué las ventanas solapadas no son observaciones independientes? ¿Cómo afecta eso a la confianza en el resultado?

## Unidad 7. Diversificación, asignación de activos y rebalanceo

**Idea clave:** diversificar reduce el riesgo sin reducir tanto la rentabilidad esperada. Se suele decir que es lo más parecido a una comida gratis que existe en finanzas.

**Diversificación.** Repartir el dinero entre muchos activos que no se mueven igual. Un fondo indexado global ya diversifica entre miles de empresas, sectores y países. El riesgo de una sola empresa desaparece casi por completo; queda el riesgo del mercado en su conjunto.

**Correlación.** Mide si dos activos suben y bajan a la vez. Va de −1 a +1. Combinar activos con correlación baja o negativa, como acciones y bonos de calidad en muchas crisis, suaviza las caídas de la cartera. La varianza de una cartera de dos activos es:

$$
\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 \, w_1 w_2 \, \rho \, \sigma_1 \sigma_2
$$

Cuanto menor es la correlación $\rho$, menor es la volatilidad de la cartera. La correlación no es fija: en 2022 acciones y bonos cayeron a la vez.

**Asignación de activos.** El reparto entre activos debe analizarse según horizonte, liquidez y capacidad de pérdida. Una cartera mixta puede reducir el riesgo, pero no necesariamente en todos los periodos: depende de volatilidades y correlaciones.

**Rebalanceo.** Restablecer los pesos objetivo ayuda a controlar la exposición. Puede requerir comprar o vender y genera costes o efectos fiscales; no garantiza una rentabilidad superior.

**En el notebook:** la Parte B.1 compara 100 % bolsa con una cartera mixta rebalanceada cada año: rentabilidad, volatilidad, peor caída y peor año.

**Para el aula:** calculad la matriz de correlaciones entre SPY y AGG por años con `pandas`. ¿En qué crisis funcionó la diversificación y en cuáles no?

## Unidad 8. Incertidumbre y simulación Monte Carlo

**Idea clave:** el futuro no es una cifra, es una distribución. Planificar con «el 7 % anual» oculta que el resultado puede ser la mitad o el doble.

**Monte Carlo.** Consiste en generar miles de futuros posibles y estudiar la distribución de los resultados. Responde a preguntas como ¿con qué probabilidad acabaré con menos de lo aportado? o ¿cuál es un resultado malo pero plausible?

**Dos formas de generar futuros:**

- **Paramétrica:** suponer una distribución (por ejemplo normal, con media y volatilidad dadas) y muestrear de ella. Es sencilla, pero subestima las crisis porque la bolsa tiene colas gruesas.
- **Bootstrap por bloques:** remuestrear trozos reales de la historia, por ejemplo bloques de 12 meses. Conserva las rachas, las colas gruesas y la correlación entre acciones y bonos. Es la que usa el notebook.

**Cómo leer el resultado.** P50 es la mediana y P5 deja aproximadamente un 5 % de los caminos simulados por debajo. Son percentiles condicionales al modelo, no probabilidades garantizadas del futuro. Comparar también en poder adquisitivo real.

**Limitaciones.** El bootstrap depende de la muestra observada. Puede concatenar bloques adversos y producir caídas acumuladas inéditas, pero no introduce shocks individuales ausentes de los datos. Comparar con escenarios de estrés y otras longitudes de bloque.

**En el notebook:** la Parte B.2 genera 3.000 caminos a 25 años, dibuja el abanico de percentiles y calcula la probabilidad de acabar por debajo de lo aportado.

**Para el aula:** comparad el bootstrap por bloques con un Monte Carlo normal de la misma media y volatilidad. ¿Cuál da un percentil 5 más pesimista? ¿Por qué? Es un buen ejemplo de cómo una hipótesis de modelado cambia una decisión real.

## Unidad 9. ¿Se puede predecir el mercado? Las trampas del ML en finanzas

**Idea clave:** los precios ya incorporan casi toda la información pública. Lo que queda por predecir es muy poco, y es facilísimo engañarse con un modelo que parece funcionar.

**Hipótesis de los mercados eficientes.** Eugene Fama (Nobel de Economía en 2013) propuso que los precios reflejan la información disponible. Si una señal predijera las subidas, millones de inversores la explotarían hasta hacerla desaparecer. No es una verdad absoluta, pero explica por qué las anomalías son pequeñas y se esfuman al publicarse.

**Relación señal/ruido.** En imagen o lenguaje, la señal es fuerte y estable. En bolsa, las rentabilidades diarias son casi ruido puro. Un modelo con mucha capacidad aprenderá ese ruido con facilidad.

**Las cinco trampas que enseña el notebook:**

| Trampa | Qué es | Cómo evitarla | Notebook |
| --- | --- | --- | --- |
| Fuga de información (*data leakage*) | El modelo ve, directa o indirectamente, datos del futuro. Con targets solapados y `KFold(shuffle=True)`, los días de test tienen casi gemelos en entrenamiento. | Validación temporal con hueco (*gap* o purga de etiquetas): `TimeSeriesSplit(gap=H)` | C.2, C.3 |
| Ignorar el baseline | Un 55 % de acierto parece bueno, pero la bolsa sube en más del 55 % de los meses. | Comparar siempre con «siempre sube» y con comprar y mantener | C.3 |
| Confundir acierto con beneficio | Acertar muchos días tranquilos y fallar el día del desplome hace perder dinero. Los costes de operar restan. | Evaluar rentabilidad neta en la divisa del análisis con costes (*backtest* fuera de muestra) | C.4 |
| Búsquedas múltiples | Probando cientos de estrategias, alguna parece brillante por azar. Es el *p-hacking* de las finanzas. | Separar un periodo de test intacto y contar cuántas pruebas se hicieron | C.5 |
| Sesgo de supervivencia | Hacer un *backtest* con las empresas que existen hoy ignora las que quebraron por el camino. | Usar datos que incluyan las empresas desaparecidas, o índices completos | Ejercicio E.6 |

**No estacionariedad.** Las reglas del mercado cambian: tipos de interés, regulación, tecnología, participantes. Un patrón de 1995 puede no existir en 2027. En ML esto se llama *concept drift*, y hace que la validación aleatoria sobrestime el rendimiento.

**Lección metodológica:** no batir al benchmark fuera de muestra es evidencia contra el modelo probado, no contra todo el ML ni una recomendación universal. También importan riesgo, costes, mandato y estabilidad.

**Para el aula:** antes de ejecutar C.2, que el alumnado apueste qué accuracy saldrá. Después, que expliquen con sus palabras por qué la accuracy con barajado es falsa y la de la validación temporal es la real.

## Unidad 10. Volatilidad agrupada y gestión del riesgo

**Idea clave:** la dirección del mercado es difícil de predecir de forma estable. La volatilidad presenta a menudo persistencia, pero la ventaja de un modelo frente a un baseline debe medirse y no darse por supuesta.

**Volatilidad agrupada (*volatility clustering*).** Los días agitados vienen en rachas: tras un día de grandes movimientos suelen llegar más, y los periodos tranquilos también duran. Se observa en todos los mercados y fue la base del modelo ARCH de Robert Engle, Nobel de Economía en 2003. Su versión generalizada, GARCH(1,1), modela la varianza de mañana como mezcla de una constante, el último shock y la varianza de hoy:

$$
\sigma_{t+1}^2 = \omega + \alpha \, \varepsilon_t^2 + \beta \, \sigma_t^2
$$

**Para qué sirve predecirla.** Los profesionales la usan para dimensionar posiciones, fijar límites de pérdida y valorar opciones. Una medida típica es el *Value at Risk* (VaR): la pérdida que no se supera con un 95 % o 99 % de probabilidad en un periodo dado.

**Para el análisis de riesgo.** Una previsión de volatilidad no indica dirección ni determina por sí sola una decisión; puede servir para diseñar y evaluar límites de exposición, con costes y restricciones explícitos.

**En el notebook:** la Parte D evalúa modelos de volatilidad frente a persistencia histórica. Interpretad los resultados del test reservado: un R² positivo no garantiza superar al baseline ni obtener utilidad financiera.

**Para el aula:** pregunta clave de cualquier proyecto de ML: ¿tiene señal este problema? Comparad el R² de la Parte D con la accuracy frente al baseline de la Parte C y discutid qué diferencia a un problema predecible de uno que no lo es.

## Unidad 11. Fiscalidad básica para un residente en Gipuzkoa

**Idea clave:** en Gipuzkoa el IRPF es foral, con normas propias distintas de las del resto de España. Para un inversor a largo plazo, lo importante es cuándo se paga y cómo aplazarlo legalmente.

**Base del ahorro.** Las ganancias patrimoniales, dividendos e intereses pueden integrarse en la base del ahorro según la normativa aplicable. Consultad los tramos vigentes, compensaciones y excepciones en [Hacienda Foral de Gipuzkoa](https://www.gipuzkoa.eus/es/web/ogasuna). No extrapolar un tipo a toda la base.

**Cuándo se paga.**

| Situación | ¿Se tributa? |
| --- | --- |
| El fondo sube pero no vendes | No |
| Vendes con ganancia | Sí, por la ganancia, en la base del ahorro |
| Vendes con pérdida | Se puede compensar con otras ganancias, con límites |
| Cobras un dividendo | Sí, ese año, con retención a cuenta |
| Traspasas entre fondos elegibles | Diferimiento si se cumplen los requisitos legales y no se dispone del dinero |
| Vendes un ETF para comprar otro | En general, se computa la ganancia o pérdida realizada; comprobar normativa |

**Fondos de acumulación y de distribución.** Los de acumulación reinvierten los dividendos; en general no generan una distribución anual al partícipe, aunque existen impuestos y reglas específicas. Los de distribución los reparten y tributan cada año. Para el largo plazo, la acumulación aplaza impuestos y deja trabajar el interés compuesto.

**EPSV.** Las Entidades de Previsión Social Voluntaria son instrumentos de previsión social del País Vasco. Las aportaciones y prestaciones pueden tener tratamiento fiscal específico según requisitos, límites, contingencias y modalidad; consultad la normativa foral y el reglamento del producto.

*Resumen orientativo, no asesoramiento fiscal. Límites y tipos cambian cada año: consultad siempre [Gipuzkoako Ogasuna / Hacienda Foral de Gipuzkoa](https://www.gipuzkoa.eus/es/web/ogasuna).*

**Para el aula:** un fondo se compró por 10.000 € y se reembolsa por 25.000 €. Calculad la ganancia antes de gastos y el impuesto en un ejemplo ficticio con tipo único del 19 % (no es la liquidación real). Después calculad por tramos utilizando la norma oficial del ejercicio y discutid el diferimiento condicionado.

## Glosario trilingüe

Los términos en euskera son una propuesta y conviene revisarlos con [Euskalterm](https://www.euskadi.eus/euskalterm), sobre todo los marcados con \*.

| Castellano | Euskera | English |
| --- | --- | --- |
| Ahorro | Aurrezkia | Savings |
| Inflación | Inflazioa | Inflation |
| Interés compuesto | Interes konposatua | Compound interest |
| Rentabilidad | Errentagarritasuna | Return |
| Riesgo | Arriskua | Risk |
| Bolsa | Burtsa | Stock market |
| Acción | Akzioa | Share, stock |
| Bono | Bonua, obligazioa | Bond |
| Renta fija | Errenta finkoa | Fixed income |
| Renta variable | Errenta aldakorra | Equities |
| Dividendo | Dibidendua | Dividend |
| Índice bursátil | Burtsa-indizea | Stock index |
| Fondo de inversión | Inbertsio-funtsa | Investment fund, mutual fund |
| Fondo indexado | Funts indexatua | Index fund |
| Cartera | Inbertsio-zorroa | Portfolio |
| Comisión, gastos corrientes | Komisioa, gastu arruntak\* | Fee, ongoing charges (TER) |
| Diversificación | Dibertsifikazioa | Diversification |
| Asignación de activos | Aktiboen esleipena\* | Asset allocation |
| Rebalanceo | Birorekatzea\* | Rebalancing |
| Volatilidad | Hegazkortasuna | Volatility |
| Caída máxima | Beherakada maximoa\* | Maximum drawdown |
| Ganancia patrimonial | Ondare-irabazia | Capital gain |
| Impuesto | Zerga | Tax |
| Fuga de información | Informazio-ihesa\* | Data leakage |
| Sobreajuste | Gainegokitzea\* | Overfitting |

## Propuesta de sesiones y fuentes

Seis sesiones de unas dos horas cubren el material. Cada una combina 30–40 minutos de teoría con trabajo en el notebook. Como el profesor también está aprendiendo, funciona bien un formato de investigación compartida: el alumnado formula hipótesis antes de ejecutar cada celda y el grupo las contrasta con los datos.

| Sesión | Unidades | Notebook | Actividad principal |
| --- | --- | --- | --- |
| 1 | 1, 2, 3 | Parte 0 | Descargar datos, explorar precios ajustados y calcular rentabilidades |
| 2 | 4, 5 | A.1, A.2 | Comparar KIDs reales y vivir una caída: ¿qué harías? |
| 3 | 6, 7 | A.3, B.1 | Golpe frente a tramos; correlaciones por años |
| 4 | 8 | B.2 | Bootstrap por bloques frente a Monte Carlo normal |
| 5 | 9 | C.1–C.5 | Apuesta de accuracy, fuga de información y validación temporal |
| 6 | 10, 11 | D, E | Predecir volatilidad y elegir un proyecto del nivel 3 |

**Fuentes para profesor y alumnado**

- [Finanzas para Todos](https://www.finanzasparatodos.es), del Banco de España y la CNMV: conceptos básicos sin intereses comerciales.
- [CNMV](https://www.cnmv.es): guías del inversor, buscador de fondos y sus KID, y alertas sobre entidades no autorizadas.
- [Informes SPIVA](https://www.spglobal.com/spdji/en/research-insights/spiva/) de S&P Dow Jones Indices: gestión activa frente a índices.
- [Hacienda Foral de Gipuzkoa](https://www.gipuzkoa.eus/es/web/ogasuna): normativa del IRPF y de las EPSV.
- John Bogle, *El pequeño libro para invertir con sentido común*: costes e indexación.
- Morgan Housel, *La psicología del dinero*: comportamiento del inversor.
- Burton Malkiel, *Un paseo aleatorio por Wall Street*: mercados eficientes e historia de las burbujas.
- Marcos López de Prado, *Advances in Financial Machine Learning*: validación purgada, embargo y sobreajuste en *backtests*, para el nivel avanzado.
