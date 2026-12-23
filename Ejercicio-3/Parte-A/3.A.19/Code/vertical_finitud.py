# Diferenciación vertical (SHAKED y SUTTON, 1982 y 1983, versión canónica de TIROLE, 1988): U = phi*u_i - p_i, gustos uniformes
# en [phil, phih] con densidad unitaria, coste unitario c = 0, mercado cubierto.
# Calcula el equilibrio en precios con tres calidades del ejemplo de la figura Img/vertical_finitud.tikz (Anexo II, subapartado de
# la propiedad de finitud) y comprueba, recorriendo los precios de cada empresa, que ninguna gana desviándose; imprime las fronteras
# y las desigualdades de la demostración (cada frontera, más del doble de la anterior).
# Uso, desde la carpeta del tema:  /usr/bin/python3 Code/vertical_finitud.py   (necesita sympy y numpy)
import sympy as sp
import numpy as np

phil, phih = sp.Integer(1), sp.Integer(10)
u = [1, 2, 4]
p = sp.symbols('p1:4')
b12 = (p[1] - p[0]) / (u[1] - u[0])           # indiferente entre las calidades 1 y 2
b23 = (p[2] - p[1]) / (u[2] - u[1])           # indiferente entre las calidades 2 y 3
D = [b12 - phil, b23 - b12, phih - b23]       # demandas con el mercado cubierto
foc = [sp.diff(p[k] * D[k], p[k]) for k in range(3)]
s = sp.solve(foc, p, dict=True)[0]
print('precios', [s[x] for x in p], 'fronteras', b12.subs(s), b23.subs(s), 'demandas', [d.subs(s) for d in D])
print('cobertura phil*u1 - p1 =', phil * u[0] - s[p[0]])
print('desigualdades: phihat2 > 2 phihat1:', b23.subs(s) > 2 * b12.subs(s), '; phih > 2 phihat2:', phih > 2 * b23.subs(s))
print('cota: 2^(n-1) < phih/phil  ->  n como mucho', int(np.floor(1 + np.log2(float(phih / phil)) - 1e-12)))

# Comprobación global de las mejores respuestas
phis = np.linspace(float(phil), float(phih), 9001)
U = np.array(u, float)
P = np.array([float(s[x]) for x in p])
def beneficio(k, pk):
    pp = P.copy(); pp[k] = pk
    V = np.column_stack([np.zeros(len(phis)), np.outer(phis, U) - pp])   # columna 0: no comprar
    elige = V.argmax(1)
    return pk * (elige == k + 1).mean() * float(phih - phil)
for k in range(3):
    rejilla = np.linspace(0.001, 40, 8000)
    v = np.array([beneficio(k, g) for g in rejilla])
    print('empresa', k + 1, 'precio', round(P[k], 4), 'beneficio', round(beneficio(k, P[k]), 4),
          'mejor en la rejilla', round(rejilla[v.argmax()], 3), round(v.max(), 4))
