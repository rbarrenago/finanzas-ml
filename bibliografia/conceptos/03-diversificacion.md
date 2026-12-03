# Correlación y diversificación

Inglés: correlation and diversification. Estado: ficha introductoria, pendiente de revisión experta. Referencias sugeridas: B03, Markowitz (1952). Módulo: P04 (planificado).

Para dos activos, la varianza de una cartera con pesos $w_1,w_2$ es $\sigma_p^2=w_1^2\sigma_1^2+w_2^2\sigma_2^2+2w_1w_2\rho\sigma_1\sigma_2$. Para n activos: $\sigma_p^2=w^T\Sigma w$.

**Ejemplo:** dos activos al 50 %, volatilidad anual 20 % cada uno y correlación cero: volatilidad de cartera 14,14 %. Con correlación +1, vuelve al 20 %.

**Límites:** la matriz de covarianza se estima con error; correlación y volatilidad pueden cambiar, en particular durante crisis. No garantiza evitar pérdidas.

**ML:** estimar covarianzas o detectar regímenes; comparar con covarianza histórica, shrinkage y cartera equiponderada. Incluir restricciones, costes y evaluación temporal.

**Pregunta:** ¿Qué restricciones reales hacen inviable una cartera matemáticamente óptima?
