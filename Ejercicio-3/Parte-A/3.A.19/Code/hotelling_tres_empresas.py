# Modelo de HOTELLING con más de dos empresas en el segmento [0,1] (Anexo II, subapartado de las extensiones, párrafo de más
# empresas). Empresas equidistantes en (2k-1)/(2n); coste de desplazamiento lineal o cuadrático; tarifa t = 1, coste c = 0.
# Calcula el candidato con los precios dentro de las bandas (márgenes en forma de U) y comprueba, recorriendo los precios de cada
# empresa, si alguna gana desviándose. Con coste lineal y tres empresas, la del medio gana quedándose con todo el mercado
# (2/9 frente a 16/81); con coste cuadrático, y con coste lineal con cuatro o cinco empresas, el candidato resiste.
# Uso, desde la carpeta del tema:  /usr/bin/python3 Code/hotelling_tres_empresas.py   (necesita sympy y numpy)
import sympy as sp
import numpy as np

zs = np.linspace(0, 1, 20001)
def cuotas(precios, z, cuadratico):
    destino = np.array([precios[k] + ((zs - z[k]) ** 2 if cuadratico else np.abs(zs - z[k])) for k in range(len(z))])
    elige = destino.argmin(0)
    return np.array([(elige == k).mean() for k in range(len(z))])

def candidato(n, cuadratico):
    P = sp.symbols('P1:%d' % (n + 1))
    z = [sp.Rational(2 * k - 1, 2 * n) for k in range(1, n + 1)]
    T = sp.Rational(1, n) if cuadratico else 1          # con coste cuadrático y distancia 1/n entre vecinas, tarifa efectiva t/n
    x = [(z[k] + z[k + 1]) / 2 + (P[k + 1] - P[k]) / (2 * T) for k in range(n - 1)]
    q = [x[0]] + [x[k] - x[k - 1] for k in range(1, n - 1)] + [1 - x[-1]]
    s = sp.solve([sp.diff(P[k] * q[k], P[k]) for k in range(n)], P, dict=True)[0]
    return [s[P[k]] for k in range(n)], [float(v) for v in z]

for cuadratico in (False, True):
    for n in (3, 4, 5):
        m, z = candidato(n, cuadratico)
        mf = [float(v) for v in m]
        base = cuotas(mf, z, cuadratico) * np.array(mf)
        filas = []
        for k in range(n):
            mejor, precio = 0.0, None
            for g in np.linspace(0.0005, 1.2 * max(mf) + 0.5, 3000):
                pp = list(mf); pp[k] = g
                v = g * cuotas(pp, z, cuadratico)[k]
                if v > mejor:
                    mejor, precio = v, g
            filas.append((k + 1, str(m[k]), round(base[k], 4), round(precio, 4), round(mejor, 4)))
        print('cuadrático' if cuadratico else 'lineal', 'n =', n, '(empresa, margen, beneficio, mejor precio, mejor beneficio):', filas)
