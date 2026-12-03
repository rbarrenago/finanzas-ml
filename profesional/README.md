# Quantitative Finance Lab · Finanzas & ML

Itinerario para analistas, gestores e inversores con conocimientos financieros. No exige experiencia previa en programación avanzada: cada laboratorio traduce una pregunta financiera a un problema reproducible en Python. El objetivo no es producir señales de compra, sino evaluar si un modelo añade valor medible frente a una alternativa sencilla.

## Laboratorios disponibles

| Laboratorio | Pregunta financiera | Entregable |
| --- | --- | --- |
| [P01 · Carteras y riesgo](../notebooks/profesional/01_carteras_riesgo.ipynb) | ¿Qué riesgo asumo y cómo cambia en un shock? | Comparativa de carteras, VaR/ES, drawdown, stress y costes |
| [P02 · Volatilidad y validación temporal](../notebooks/profesional/02_volatilidad_walk_forward.ipynb) | ¿Aporta ML información sobre el riesgo futuro? | Forecast fuera de muestra, MAE, QLIKE, estrategia ilustrativa y sensibilidad a costes |
| [P03 · Factores y ranking de activos](../notebooks/profesional/03_factores_point_in_time.ipynb) | ¿Añaden los modelos información frente a un score fundamental? | Ranking mensual, IC de Spearman, cartera top-k y comparación neta |

Los tres funcionan sin conexión con datos **sintéticos** de semilla fija. No representan ninguna empresa ni demuestran rentabilidad real. P01 y P02 aceptan CSV local de precios ajustados; P03 acepta un panel *point-in-time* con el contrato descrito en el notebook. Los CSV reales deben obtenerse de una fuente autorizada. No se distribuyen cotizaciones de proveedores.

## Marco de trabajo profesional

1. **Mandato**: horizonte, divisa, universo invertible, liquidez, límites de riesgo, apalancamiento, benchmark y costes antes de investigar.
2. **Datos**: timestamp de disponibilidad (no fecha del balance), revisiones históricas, acciones corporativas, activos desaparecidos, universo histórico, moneda y calendario común. Conservar instantáneas y hashes.
3. **Hipótesis**: mecanismo económico plausible, variable objetivo, frecuencia, métrica y criterio para rechazar el modelo. Registrar también experimentos fallidos.
4. **Validación**: desarrollo, validación temporal y test final intacto; hueco/purga para etiquetas solapadas; transformaciones ajustadas exclusivamente con entrenamiento. No reutilizar el test para modificar el modelo.
5. **Ejecución**: siguiente precio operable, spread, comisiones, slippage, impacto, financiación, turnover, impuestos cuando proceda y límites de capacidad.
6. **Decisión**: comparar rendimiento neto, riesgo, exposición y estabilidad con benchmarks; incertidumbre de las métricas; posibilidad de no desplegar.
7. **Monitorización**: data drift, degradación de señal, calidad de datos, exposición, límites y criterios de suspensión. Mantener revisión humana.

## Métricas que conviene separar

| Métrica | Qué mide | Advertencia |
| --- | --- | --- |
| CAGR | Crecimiento geométrico anualizado | No resume el riesgo |
| Sharpe | Exceso de rentabilidad por unidad de volatilidad | Declarar tipo libre de riesgo y frecuencia; la autocorrelación distorsiona |
| Maximum drawdown | Pérdida máxima desde un pico | Depende de la trayectoria y del periodo |
| VaR / Expected Shortfall | Cuantil de pérdida / media en la cola | Indicar horizonte, confianza y método; no son límites garantizados |
| Tracking error | Volatilidad del retorno activo | Benchmark comparable, misma divisa y fechas |
| Information coefficient (IC) | Asociación entre score y rendimiento futuro | Evitar agrupar observaciones dependientes como si fueran independientes |
| QLIKE | Pérdida para forecasts de varianza | Exige predicciones estrictamente positivas |

## Roadmap (pendiente de implementar)

| Módulo | Técnicas | Criterio de aceptación |
| --- | --- | --- |
| P04 · Asignación robusta | Ledoit-Wolf, mínima varianza, risk parity, restricciones | Comparativa walk-forward con pesos iguales y costes |
| P05 · Regímenes de mercado | Clustering, HMM, detección de cambios | Regímenes estimados solo con información disponible; estabilidad temporal |
| P06 · Valoración y análisis de empresas | DCF, múltiplos, NLP de informes, modelos de escenarios | Trazabilidad de fuentes, sensibilidad y ausencia de fuga por fecha de publicación |
| P07 · Renta fija y macro | Duración, convexidad, curvas, factores y vintages macro | Riesgo por movimientos de curva y escenarios, datos conocidos a la fecha |
| P08 · Validación avanzada | Purged CV, bootstrap de bloques, múltiples hipótesis | Test final no reutilizado, intervalos y registro de todas las pruebas |
| P09 · Reinforcement Learning | MDP, costes, restricciones, comparación con políticas fijas | Evaluación fuera de muestra, robustez y abstención; sin dinero real |

## Plantilla de informe de inversión cuantitativa

Usar [la ficha de investigación](ficha-investigacion.md) antes de cada experimento. Un resultado negativo es una conclusión válida. El éxito de la investigación no depende de batir un índice.

## Fuentes de referencia y datos

- [CNMV](https://www.cnmv.es/) y [Banco de España](https://www.bde.es/): documentación financiera y riesgos.
- [ECB Data Portal](https://data.ecb.europa.eu/), [FRED](https://fred.stlouisfed.org/) y [ALFRED](https://alfred.stlouisfed.org/): macro y series con revisiones; comprobar fecha de publicación y licencia.
- [SEC EDGAR](https://www.sec.gov/edgar/search/): informes empresariales y fechas de publicación.
- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): factores académicos, revisar metodología y condiciones de uso.
- Marcos López de Prado, *Advances in Financial Machine Learning*; Antti Ilmanen, *Expected Returns*; Robert Engle, ARCH/GARCH.

Material de investigación y formación, no asesoramiento financiero, fiscal ni señal de inversión. No se conecta a bróker ni opera con dinero real. Para uso profesional real se requieren datos auditados, revisión independiente y controles adicionales.
