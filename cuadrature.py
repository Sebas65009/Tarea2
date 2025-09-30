"""
Aproximación de integrales con Cuadratura Gaussiana usando polinomios de Legendre.
"""

import numpy as np

def gaussxw(N):
    """Computa puntos de muestreo y pesos del método Gauss–Legendre en [-1, 1].

    Parameters
    ----------
    N : int
        Número de puntos para la Cuadratura Gaussiana.

    Returns
    -------
    x : numpy.ndarray
        Puntos de muestreo en el intervalo [-1, 1].
    w : numpy.ndarray
        Pesos asociados a los puntos de muestreo.

    Examples
    --------
    >>> x, w = gaussxw(2)
    (array([-0.57735027,  0.57735027]), array([1., 1.]))
    

    """
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w

def gaussxwab(a, b, x, w):
    """Escala los puntos de muestreo y pesos de [-1, 1] a un intervalo arbitrario [a, b].

    El escalado está dado por:
         xEscalado =  $(b-a)/2 * x + (a+b)/2$
         wEscalado = $((b-a)/2) * w$

    Parameters
    ----------
    a : float
        Límite inferior del intervalo de integración.
    b : float
        Límite superior del intervalo de integración.
    x : numpy.ndarray
        Puntos de muestreo sin escalar, en [-1, 1].
    w : numpy.ndarray
        Pesos sin escalar, en [-1, 1].

    Returns
    -------
    xEscalado : numpy.ndarray
        Puntos de muestreo escalados al intervalo de integración.
    wEscalado : numpy.ndarray
        Pesos escalados al intervalo de integración

    Examples
    --------
    >>> x, w = gaussxw(3)
    >>> xEscalado, wEscalado = gaussxwab(1.0, 3.0, x, w)
    [1.22540333 2.         2.77459667] [0.55555556 0.88888889 0.55555556][1.22540333 2.         2.77459667] [0.55555556 0.88888889 0.55555556]
    """
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

def funcionIntegrar(x):
    """Implementa la función a integrar $f(x) = x^6 - x^2 \sin(2x)$

    Parameters
    ----------
    x : np.ndarray or float
        Puntos de evaluación de la función.

    Returns
    -------
    np.ndarray or float
        Valores de f(x) evaluada en un punto.

    Examples
    --------
    >>> funcionIntegrar(1.0)
    0.09070257317431829
    """
    return (x ** 6) - ((x ** 2) * np.sin(2 * x))


def cuadraturaGaussLegendre(N, a, b, pesosyPuntos, pesosPuntosEscalados, funcion):
    r"""Aproxima una integral con el método de Gauss–Legendre en $N$ puntos.


    Parameters
    ----------
    N : int
        Número de puntos para la cuadratura
    a, b : float
        Límites de integración.
    pesosyPuntos : callable
        Devuelve puntos de muestreo y pesos en $[-1,1]$: ``x, w = pesosyPuntos(N)``.
    pesosPuntosEscalados : callable
        Escala pesos y puntos de $[-1,1]$ a $[a,b]$: ``xE, wE = pesosPuntosEscalados(a,b,x,w)``.
    funcion : callable
        Función a integrar.

    Returns
    -------
    float
        Aproximación numérica de la integral de la función dada en $[a,b]$.

    Examples
    --------
    >>> import numpy as np
    >>> cuadraturaGaussLegendre(6, 1.0, 3.0, gaussxw, gaussxwab, funcionIntegrar)
    317.3442468899963
    """
    x, w = pesosyPuntos(N)
    xEscalado, wEscalado = pesosPuntosEscalados(a, b, x, w)
    return np.dot(funcion(xEscalado,), wEscalado)


xconN2, wconN2 = gaussxw(2)
xconN3, wconN3  = gaussxw(3)
xconN4, wconN4  = gaussxw(4)
xconN5, wconN5 = gaussxw(5)
xconN6, wconN6 = gaussxw(6)
xconN10, wconN10 = gaussxw(10)

xescaladoN2, wescaladoN2 = gaussxwab(1, 3, xconN2, wconN2)
xescaladoN3, wescaladoN3 = gaussxwab(1, 3, xconN3, wconN3)
xescaladoN4, wescaladoN4 = gaussxwab(1, 3, xconN4, wconN4)
xescaladoN5, wescaladoN5 = gaussxwab(1, 3, xconN5, wconN5)
xescaladoN6, wescaladoN6 = gaussxwab(1, 3, xconN6, wconN6)
xescaladoN10, wescaladoN10 = gaussxwab(1, 3, xconN10, wconN10)

resultadoN2 = np.dot(funcionIntegrar(xescaladoN2), wescaladoN2)
resultadoN3 = np.dot(funcionIntegrar(xescaladoN3), wescaladoN3)
resultadoN4 = np.dot(funcionIntegrar(xescaladoN4), wescaladoN4)
resultadoN5 = np.dot(funcionIntegrar(xescaladoN5), wescaladoN5)
resultadoN6 = np.dot(funcionIntegrar(xescaladoN6), wescaladoN6)
resultadoN10 = np.dot(funcionIntegrar(xescaladoN10), wescaladoN10)
print (f"Resultado N=2: {resultadoN2}")
print (f"Resultado N=3: {resultadoN3}")
print (f"Resultado N=4: {resultadoN4}")
print (f"Resultado N=5: {resultadoN5}") #Con N=5 se obtienen 7 cifras correctas
print (f"Resultado N=6: {resultadoN6}") #Con N=6 se obtienen 9 cifras correctas
print (f"Resultado N=10: {resultadoN10}")# Con N=10 se obtienen 15 cifras correctas

#No se puede obtener un resultado exacto con ningún N, ya que la cuadratura gaussiana es exacta para polinomios de grado 2N-1, pero la función que se está integrando en este caso contiene un término con sen(2x), que no se puede aproximar exactamente con un N finito.
