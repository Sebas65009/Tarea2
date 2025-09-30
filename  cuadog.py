import numpy as np
def gaussxw(N):
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w

def gaussxwab(a, b, x, w):
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

def funcionIntegrar(x):
    return (x ** 6) - ((x ** 2) * np.sin(2 * x))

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
#No se puede obtener un resultado exacto con ningún N, ya que la cuadratura gaussiana es exacta para polinomios de grado 2N-1, pero la función que se está integrando 
# en este caso contiene un término con sen(2x), que no se puede aproximar exactamente con un N finito.