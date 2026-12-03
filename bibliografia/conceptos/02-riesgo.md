# Riesgo, volatilidad y drawdown

Inglés: risk, volatility, maximum drawdown. Estado: ficha introductoria, pendiente de revisión experta. Referencias sugeridas: B03, B07. Módulos: P01, P02.

La volatilidad mide dispersión de rentabilidades. Con rendimientos diarios no autocorrelacionados, la aproximación anual es $\sigma_a=\sigma_d\sqrt{252}$. El drawdown de una serie de riqueza sin flujos externos es $DD_t=V_t/\max_{s\leq t}V_s-1$; su mínimo es la caída máxima con signo negativo.

**Ejemplo:** riqueza 100, 120, 90, 110: caída máxima −25 % desde 120 hasta 90. Recuperar 120 desde 90 exige +33,33 %.

**Límites:** volatilidad no cubre todos los riesgos (liquidez, crédito, concentración y colas); la anualización es una aproximación. Separar aportaciones y retiradas. VaR no cuantifica la gravedad de las pérdidas que exceden el umbral; ES aborda la cola bajo la distribución estimada.

**ML:** predecir volatilidad realizada en un horizonte explícito; comparar contra persistencia o EWMA. Medir MAE, calibración y efecto económico de una decisión simulada con costes.

**Pregunta:** ¿Qué horizonte de riesgo y qué escenarios de estrés utiliza el experto?
