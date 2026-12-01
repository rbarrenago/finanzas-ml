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

## Unidad 1. Ahorro, inflación e interés compuesto

**Idea clave:** el dinero quieto pierde valor por la inflación, y el dinero invertido crece de forma exponencial gracias al interés compuesto.

**Inflación.** Es la subida general de precios. El Banco Central Europeo intenta mantenerla cerca del 2 % anual. Con un 2 % de inflación, 10.000 € guardados en un cajón compran dentro de 20 años lo que hoy compran unos 6.700 €.

**Interés compuesto.** Cada año ganas rentabilidad sobre el capital y también sobre lo ganado los años anteriores. Es una función exponencial, la misma que aparece en el crecimiento de poblaciones o en la complejidad de algoritmos.

$$
V_n = V_0 \, (1 + r)^n
$$

Con aportaciones periódicas iguales $A$ al final de cada periodo, el valor acumulado es:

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

**Efectivo y depósitos.** Cuentas remuneradas, depósitos a plazo y fondos monetarios. Casi no oscilan y están protegidos hasta 100.000 € por titular y entidad por el Fondo de Garantía de Depósitos. A largo plazo apenas superan la inflación.

**Renta fija (bonos).** Un bono es un préstamo a un Estado o a una empresa a cambio de un interés. Su precio baja cuando suben los tipos de interés y sube cuando bajan. El riesgo principal es que el emisor no pague (riesgo de crédito) y que suban los tipos (riesgo de tipo de interés).

**Renta variable (acciones).** Una acción es una pequeña parte de la propiedad de una empresa. Ganas por dos vías: los dividendos y la subida del precio si la empresa gana más. Es lo que más rinde a largo plazo y lo que más cae en las crisis.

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

Los informes SPIVA de S&P Dow Jones Indices miden cada año este resultado: a 15 años, aproximadamente un 85–90 % de los fondos activos de renta variable rinden menos que su índice de referencia.

**Fondo indexado y ETF.** Los dos copian un índice. El ETF cotiza en bolsa como una acción y se compra a través de un bróker. El fondo indexado se compra a la gestora o a una plataforma. En España la diferencia clave es fiscal: los fondos permiten traspasos sin tributar y los ETFs no (unidad 11).

**En el notebook:** usamos ETFs (SPY, AGG) porque sus precios históricos son gratuitos y largos. Sirven de aproximación a cualquier fondo que siga el mismo índice.

**Para el aula:** si el 90 % de los profesionales no bate al índice, ¿qué nos dice eso sobre un modelo de ML entrenado con los mismos datos públicos?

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

**Idea clave:** el riesgo no es solo una cifra estadística. Es la probabilidad de que el inversor venda en el peor momento.

**Volatilidad.** Es la desviación típica de las rentabilidades, normalmente anualizada. Con datos diarios se multiplica por la raíz de 252, el número aproximado de sesiones bursátiles al año.

$$
\sigma_{anual} = \sigma_{diaria} \cdot \sqrt{252}
$$

Una volatilidad del 16 % significa que, en un año normal, es habitual moverse un 16 % arriba o abajo respecto a la media. Los años malos van más allá: las rentabilidades de bolsa tienen colas más gruesas que una distribución normal.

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

**En el notebook:** la Parte A.2 dibuja el *drawdown*, lista las peores caídas y traduce la peor a euros de la cartera simulada.

**Para el aula:** antes de ejecutar la celda, que cada alumno escriba qué haría si su cartera de 50.000 € bajara a 27.500 €. Después, comparad con lo que habría pasado si hubiera vendido o aguantado.

## Unidad 6. Aportaciones periódicas o invertir de golpe

**Idea clave:** invertir de golpe gana más veces en promedio, pero repartir la entrada en el tiempo reduce el arrepentimiento. Las dos opciones son mejores que no invertir.

**Aportaciones periódicas.** Invertir una cantidad fija cada mes (en inglés *dollar-cost averaging*) es lo natural para quien ahorra de su sueldo. Cuando el mercado baja, la misma cantidad compra más participaciones. Así el precio medio de compra se suaviza.

**Con un capital ya ahorrado.** Hay dos opciones:

- **De golpe:** todo el dinero empieza a trabajar desde el primer día. Como el mercado sube más años de los que baja, suele ganar en torno a dos de cada tres veces.
- **En tramos (6–12 meses):** se pierde algo de rentabilidad esperada a cambio de evitar el peor escenario emocional, que es invertirlo todo justo antes de una caída.

La decisión no es matemática, sino psicológica: la mejor estrategia es la que el inversor es capaz de mantener.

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

**Asignación de activos.** Es la decisión más importante: qué porcentaje en acciones y qué porcentaje en renta fija. Depende del horizonte temporal, de la necesidad de liquidez y, sobre todo, de la tolerancia a las caídas. Un reparto 70/30 (acciones/bonos) cae menos que uno 100/0, pero también rinde algo menos.

**Rebalanceo.** Con el tiempo, lo que más sube pesa más y la cartera se desvía del reparto elegido. Rebalancear es volver a los pesos objetivo, por ejemplo una vez al año. Obliga a vender caro y comprar barato de forma disciplinada.

**En el notebook:** la Parte B.1 compara 100 % bolsa con una cartera mixta rebalanceada cada año: rentabilidad, volatilidad, peor caída y peor año.

**Para el aula:** calculad la matriz de correlaciones entre SPY y AGG por años con `pandas`. ¿En qué crisis funcionó la diversificación y en cuáles no?

## Unidad 8. Incertidumbre y simulación Monte Carlo

**Idea clave:** el futuro no es una cifra, es una distribución. Planificar con «el 7 % anual» oculta que el resultado puede ser la mitad o el doble.

**Monte Carlo.** Consiste en generar miles de futuros posibles y estudiar la distribución de los resultados. Responde a preguntas como ¿con qué probabilidad acabaré con menos de lo aportado? o ¿cuál es un resultado malo pero plausible?

**Dos formas de generar futuros:**

- **Paramétrica:** suponer una distribución (por ejemplo normal, con media y volatilidad dadas) y muestrear de ella. Es sencilla, pero subestima las crisis porque la bolsa tiene colas gruesas.
- **Bootstrap por bloques:** remuestrear trozos reales de la historia, por ejemplo bloques de 12 meses. Conserva las rachas, las colas gruesas y la correlación entre acciones y bonos. Es la que usa el notebook.

**Cómo leer el resultado.** Se miran percentiles, no la media. El percentil 50 es el escenario mediano. El percentil 5 es un escenario malo que ocurre 1 de cada 20 veces. La distancia entre ambos crece con el horizonte en euros, aunque la probabilidad de perder dinero baja.

**Limitaciones.** El bootstrap supone que el futuro se parecerá al pasado observado. No puede generar una crisis peor que la peor de la muestra. Con pocos años de historia, los resultados dependen mucho del periodo elegido.

**En el notebook:** la Parte B.2 genera 3.000 caminos a 25 años, dibuja el abanico de percentiles y calcula la probabilidad de acabar por debajo de lo aportado.

**Para el aula:** comparad el bootstrap por bloques con un Monte Carlo normal de la misma media y volatilidad. ¿Cuál da un percentil 5 más pesimista? ¿Por qué? Es un buen ejemplo de cómo una hipótesis de modelado cambia una decisión real.

## Unidad 9. ¿Se puede predecir el mercado? Las trampas del ML en finanzas

**Idea clave:** los precios ya incorporan casi toda la información pública. Lo que queda por predecir es muy poco, y es facilísimo engañarse con un modelo que parece funcionar.

**Hipótesis de los mercados eficientes.** Eugene Fama (Nobel de Economía en 2013) propuso que los precios reflejan la información disponible. Si una señal predijera las subidas, millones de inversores la explotarían hasta hacerla desaparecer. No es una verdad absoluta, pero explica por qué las anomalías son pequeñas y se esfuman al publicarse.

**Relación señal/ruido.** En imagen o lenguaje, la señal es fuerte y estable. En bolsa, las rentabilidades diarias son casi ruido puro. Un modelo con mucha capacidad aprenderá ese ruido con facilidad.

**Las cinco trampas que enseña el notebook:**

| Trampa | Qué es | Cómo evitarla | Notebook |
| --- | --- | --- | --- |
| Fuga de información (*data leakage*) | El modelo ve, directa o indirectamente, datos del futuro. Con targets solapados y `KFold(shuffle=True)`, los días de test tienen casi gemelos en entrenamiento. | Validación temporal con hueco (*embargo*): `TimeSeriesSplit(gap=H)` | C.2, C.3 |
| Ignorar el baseline | Un 55 % de acierto parece bueno, pero la bolsa sube en más del 55 % de los meses. | Comparar siempre con «siempre sube» y con comprar y mantener | C.3 |
| Confundir acierto con beneficio | Acertar muchos días tranquilos y fallar el día del desplome hace perder dinero. Los costes de operar restan. | Evaluar en euros con costes (*backtest* fuera de muestra) | C.4 |
| Búsquedas múltiples | Probando cientos de estrategias, alguna parece brillante por azar. Es el *p-hacking* de las finanzas. | Separar un periodo de test intacto y contar cuántas pruebas se hicieron | C.5 |
| Sesgo de supervivencia | Hacer un *backtest* con las empresas que existen hoy ignora las que quebraron por el camino. | Usar datos que incluyan las empresas desaparecidas, o índices completos | Ejercicio E.6 |

**No estacionariedad.** Las reglas del mercado cambian: tipos de interés, regulación, tecnología, participantes. Un patrón de 1995 puede no existir en 2027. En ML esto se llama *concept drift*, y hace que la validación aleatoria sobrestime el rendimiento.

**Lección para el inversor particular:** si un modelo bien validado no bate a comprar y mantener, la estrategia razonable es la aburrida: indexarse, pagar poco y no tocar.

**Para el aula:** antes de ejecutar C.2, que el alumnado apueste qué accuracy saldrá. Después, que expliquen con sus palabras por qué la accuracy con barajado es falsa y la de la validación temporal es la real.

## Unidad 10. Volatilidad agrupada y gestión del riesgo

**Idea clave:** no se puede saber si la bolsa subirá el mes que viene, pero sí, en parte, cuánto se va a mover. El riesgo es más predecible que la rentabilidad.

**Volatilidad agrupada (*volatility clustering*).** Los días agitados vienen en rachas: tras un día de grandes movimientos suelen llegar más, y los periodos tranquilos también duran. Se observa en todos los mercados y fue la base del modelo ARCH de Robert Engle, Nobel de Economía en 2003. Su versión generalizada, GARCH(1,1), modela la varianza de mañana como mezcla de una constante, el último shock y la varianza de hoy:

$$
\sigma_{t+1}^2 = \omega + \alpha \, \varepsilon_t^2 + \beta \, \sigma_t^2
$$

**Para qué sirve predecirla.** Los profesionales la usan para dimensionar posiciones, fijar límites de pérdida y valorar opciones. Una medida típica es el *Value at Risk* (VaR): la pérdida que no se supera con un 95 % o 99 % de probabilidad en un periodo dado.

**Para el inversor particular.** No hace falta predecir nada. Basta con elegir de antemano una asignación cuyas caídas pueda soportar (unidad 7). La volatilidad alta de una crisis no es una señal para vender, sino el precio de la rentabilidad a largo plazo.

**En el notebook:** la Parte D predice la volatilidad de los 20 días siguientes con un modelo lineal y Gradient Boosting, y compara su R² fuera de muestra con un modelo ingenuo. A diferencia de la Parte C, aquí el R² sí sale claramente positivo.

**Para el aula:** pregunta clave de cualquier proyecto de ML: ¿tiene señal este problema? Comparad el R² de la Parte D con la accuracy frente al baseline de la Parte C y discutid qué diferencia a un problema predecible de uno que no lo es.

## Unidad 11. Fiscalidad básica para un residente en Gipuzkoa

**Idea clave:** en Gipuzkoa el IRPF es foral, con normas propias distintas de las del resto de España. Para un inversor a largo plazo, lo importante es cuándo se paga y cómo aplazarlo legalmente.

**Base del ahorro.** Las ganancias por vender fondos o acciones, los dividendos y los intereses tributan en la base del ahorro, separada de la del sueldo. Desde 2026, la escala foral del ahorro en Gipuzkoa va del 19 % al 28 %, según el importe ([Cuatrecasas](https://www.cuatrecasas.com/resources/pais-vasco-personas-fisicas-text-682f4962b2782669451928.pdf), [TaxDown](https://taxdown.es/gipuzkoa-declaracion-renta/tramos-irpf-gipuzkoa-2026)). La escala exacta por tramos debe consultarse en la Hacienda Foral de Gipuzkoa.

**Cuándo se paga.**

| Situación | ¿Se tributa? |
| --- | --- |
| El fondo sube pero no vendes | No |
| Vendes con ganancia | Sí, por la ganancia, en la base del ahorro |
| Vendes con pérdida | Se puede compensar con otras ganancias, con límites |
| Cobras un dividendo | Sí, ese año, con retención a cuenta |
| Traspasas de un fondo a otro | No: la ganancia se aplaza hasta el reembolso final |
| Vendes un ETF para comprar otro | Sí: un ETF no admite traspaso |

**Fondos de acumulación y de distribución.** Los de acumulación reinvierten los dividendos dentro del fondo y no generan tributación anual. Los de distribución los reparten y tributan cada año. Para el largo plazo, la acumulación aplaza impuestos y deja trabajar el interés compuesto.

**EPSV.** Las Entidades de Previsión Social Voluntaria son el equivalente vasco de los planes de pensiones. Lo aportado reduce la base general del IRPF, con límites anuales, y se ahorra al tipo marginal del sueldo. A cambio, el dinero queda inmovilizado hasta la jubilación o los supuestos de rescate, y tributa al cobrarlo.

*Resumen orientativo, no asesoramiento fiscal. Límites y tipos cambian cada año: consultad siempre [Gipuzkoako Ogasuna / Hacienda Foral de Gipuzkoa](https://www.gipuzkoa.eus/es/web/ogasuna).*

**Para el aula:** calculad cuánto impuesto se paga al vender un fondo comprado por 10.000 € que vale 25.000 €, usando el tramo mínimo del 19 %. Después, discutid por qué aplazar ese pago 20 años mediante traspasos tiene un valor económico.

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
