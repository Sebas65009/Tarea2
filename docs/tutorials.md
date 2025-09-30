# Tutorial

A continuación se presenta un ejemplo de ejecución del script
`quadrature.py` para aproximar la siguiente integral:
 
\begin{equation}
  I = \int_1^3 \left(x^6 - x^2\,\sin(2x)\right)\,\mathrm{d}x.
\end{equation}

1. **Se define la función a integrar.** También se toman los límites de integración

    ```py
    def funcionIntegrar(x):
        return (x ** 6) - ((x ** 2) * np.sin(2 * x))
    ```

    $$a = 1.0$$

    $$b = 3.0$$
      
2. **Se elije un valor de N.** Este dependerá del integrando y de la exactitud que se desea de la aproximación, en este caso tomamos `N=4`:
    
    ```py
    def gaussxw(N):
      x, w = np.polynomial.legendre.leggauss(N)
      return x, w
    xconN4, wconN4  = gaussxw(4)
    ```

3. **Se escalan los pesos y puntos de muestreo.**  Según los límites de integración $a$ y $b$ se deben escalar los puntos de muestreo y los pesos, en este caso tomamos `a=1.0` y `b=3.0`
 
    ```py
        def gaussxwab(a, b, x, w):
            return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w
        xescaladoN4, wescaladoN4 = gaussxwab(1, 3, xconN4, wconN4)
    ```

4. **Se aplica la Cuadratura Gaussiana.** Se suman los productos de los pesos con la función evaluada en los puntos de muestreo.
    
    ```py
      resultadoN4 = np.dot(funcionIntegrar(xescaladoN4), wescaladoN4)
    ```
5. **Se puede utilizar el código para hacer los pasos automáticamente.** Una alternativa a los pasos 1-4 viene dada por la función `cuadraturaGaussLegendre` implementada en el código, que toma como insumos las otras funciones y realiza el cálculo con los mismos parámetros que se definieron en los pasos anteriores.

    ```py
        def cuadraturaGaussLegendre(N, a, b, pesosyPuntos, pesosPuntosEscalados, funcion):
            x, w = pesosyPuntos(N)
            xEscalado, wEscalado = pesosPuntosEscalados(a, b, x, w)
            return np.dot(funcion(xEscalado,), wEscalado)
    ```