# Cuadratura gaussiana

## Cuadratura Gaussiana

El propósito del script es aproximar una integral de la siguiente forma:
\begin{equation}
    \int _a^b f(x) \text{d}x \approx \sum _k ^N w_k f(x_k)
\end{equation}

Donde $w_k$ corresponde a los pesos y $x_k$ a los puntos de muestreo. Con este método, se pueden aproximar integrales. Para polinomios, se pueden obtener resultados exactos si estos son de grado $2N-1$. Para funciones continuas, obtenemos mejores aproximaciones según se aumente $N$. Este método funciona para funciones bien comportadas, el error de las aproximaciones decrece por un factor de $N^2$ al aumentar este valor, sin embargo, el cálculo del error para este método de cuadratura es complicado.

## Polinomios de Legendre

Los polinomios de Legendre son útiles para hacer aproximaciones mediante Cuadratura Gaussiana ya que pueden ser definidos mediante diferentes relaciones de recursividad. Estos polinomios se definen, principalmente, mediante la fórmula de Rodrigues:
\begin{equation}
    P_N (x)= \frac{1}{2^N N!} \frac{d^N}{dx^N}[(x^2 - 1)^N]
\end{equation}

Los polinomios de Legendre forman una base del espacio, y son ortogonales en el intervalo $[-1,1]$. Las raíces de estos polinomios y sus pesos están definidos en este mismo intervalo. Para obtener los pesos, se implementa siguiente función de la biblioteca Numpy: `np.polynomial.legendre.leggauss(n)`, que devuelve los pesos y los puntos de muestreo. No obstante, para poder utilizar los pesos y puntos de muestreo para aproximar integrales en intervalos $[a,b]$ se deben escalar. Esto se hace mediante las siguientes funciones:

\begin{align*}
x_i &= \frac{b-a}{2}\,t_i+\frac{b+a}{2} && \text{(Puntos de muestreo)}\\
W_i &= \frac{b-a}{2}\,w_i               && \text{(Pesos)}
\end{align*}

Con los pesos y puntos de muestreo escalado, finalmente se evalúan los pesos y puntos de muestreo escalados según la fórmula de Cuadratura Gaussiana. En el código, esto se implementa mediante un producto punto: `np.dot`.

