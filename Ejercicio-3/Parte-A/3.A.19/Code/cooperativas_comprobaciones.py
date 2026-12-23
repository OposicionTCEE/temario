# Comprobaciones del Anexo III (soluciones cooperativas), apartados III.1 (el juego cooperativo) y III.2 (el cártel).
# Ejemplo conductor del tema: demanda inversa p = a - b x, coste marginal constante c (o c_1 < c_2), n empresas.
# Unidades: salvo que se diga otra cosa, beneficios en (a-c)^2/b.
# Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/cooperativas_comprobaciones.py
import sympy as sp
from fractions import Fraction as Fr
from itertools import permutations

a, b, c, c1, c2, A, D = sp.symbols('a b c c_1 c_2 A Delta', positive=True)
q1, q2, x, mu = sp.symbols('q_1 q_2 x mu', positive=True)

print("== III.1.1 Valor de una coalicion con k bloques (Cournot lineal, costes iguales)")
k = sp.symbols('k', positive=True, integer=True)
# k jugadores simetricos de COURNOT: cada uno produce (a-c)/(b(k+1)) y gana (a-c)^2/(b(k+1)^2)
qk = (a - c)/(b*(k + 1))
print("  beneficio de cada bloque:", sp.simplify((a - b*k*qk - c)*qk))

print("== III.1.2 Funciones caracteristicas (unidades (a-c)^2/b)")
def v_gamma(s, n): return Fr(1, (n - s + 2)**2)        # los de fuera, uno a uno
def v_delta(s, n): return Fr(1, 4) if s == n else Fr(1, 9)  # los de fuera, juntos
for n in (2, 3, 4):
    print("  n=%d gamma:" % n, [str(v_gamma(s, n)) for s in range(1, n + 1)],
          " delta:", [str(v_delta(s, n)) for s in range(1, n + 1)])

print("== III.1.3 Nucleo gamma: el reparto igualitario resiste si s (n-s+2)^2 >= 4n")
ok = all(Fr(s, 4*n) >= v_gamma(s, n) for n in range(2, 201) for s in range(1, n + 1))
print("  reparto igualitario en el nucleo gamma para n = 2..200:", ok)
s_, n_ = sp.symbols('s n', positive=True)
f = s_*(n_ - s_ + 2)**2 - 4*n_
print("  f(1) =", sp.factor(f.subs(s_, 1)), "; f(n) =", sp.simplify(f.subs(s_, n_)), "; f'(s) =", sp.factor(sp.diff(f, s_)))
print("  n=2: nucleo gamma, cuotas entre", Fr(1, 9)/Fr(1, 4), "y", (Fr(1, 4) - Fr(1, 9))/Fr(1, 4))
print("== III.1.3 Nucleo delta: vacio si n * 1/9 > 1/4, es decir n >= 3:",
      [(n, n*Fr(1, 9) > Fr(1, 4)) for n in (2, 3, 4)])
print("  tres empresas, gamma normalizado: V' =", Fr(1, 4) - 3*Fr(1, 16), " W' =", Fr(1, 9) - 2*Fr(1, 16))
print("  tres empresas, delta normalizado: V' =", Fr(1, 4) - 3*Fr(1, 9))

print("== III.1.4 SHAPLEY con tres empresas: contribuciones por posicion")
for nombre, v in (("gamma", v_gamma), ("delta", v_delta)):
    contrib = [v(1, 3), v(2, 3) - v(1, 3), v(3, 3) - v(2, 3)]
    print("  %s: primera %s, segunda %s, tercera %s; valor %s" % (nombre, *map(str, contrib), str(sum(contrib)/3)))

print("== III.1.4 Duopolio con costes distintos, c_1 < c_2; A = a - c_1, Delta = c_2 - c_1")
vN = A**2/(4*b)
v1 = (A + D)**2/(9*b); v2 = (A - 2*D)**2/(9*b)
G = sp.factor(sp.simplify(vN - v1 - v2))
print("  excedente de la gran coalicion G =", G, "; raices en Delta:", sp.solve(sp.numer(sp.together(vN - v1 - v2)), D))
x2 = sp.simplify(v2 + (vN - v1 - v2)/2); x1 = sp.simplify(v1 + (vN - v1 - v2)/2)
print("  SHAPLEY = NASH (UT): x_1 =", sp.factor(x1), "; x_2 =", sp.factor(x2), "; suma =", sp.simplify(x1 + x2 - vN))
print("  v(1)-v(2) =", sp.factor(v1 - v2))
# Juego de amenazas (NASH 1953) con utilidad transferible: cada una maximiza d_i - d_j
P = a - b*(q1 + q2)
d1 = (P - c1)*q1; d2 = (P - c2)*q2
sol = sp.solve([sp.diff(d1 - d2, q1), sp.diff(d2 - d1, q2)], [q1, q2], dict=True)[0]
print("  amenazas: q_1 =", sp.factor(sol[q1]), "; q_2 =", sp.factor(sol[q2]), "; precio =", sp.factor(P.subs(sol)))
print("  concavidad: d2(d1-d2)/dq1^2 =", sp.diff(d1 - d2, q1, 2), "; d2(d2-d1)/dq2^2 =", sp.diff(d2 - d1, q2, 2))
dd = sp.factor(sp.simplify((d1 - d2).subs(sol)).subs(a, A + c1).subs(c2, c1 + D))
print("  d_1 - d_2 con amenazas =", dd, "; d_1 =", sp.factor(sp.simplify(d1.subs(sol)).subs({a: A + c1, c2: c1 + D})),
      "; d_2 =", sp.factor(sp.simplify(d2.subs(sol)).subs({a: A + c1, c2: c1 + D})))
print("  cociente (amenazas)/(COURNOT):", sp.simplify(dd/(v1 - v2)))

print("== III.2.1 Monopolista con varias plantas: p = 10 - x, C_1' = 1 + q_1, C_2' = 1 + 2 q_2")
m = sp.symbols('m')
xs = sp.solve(sp.Eq(10 - 2*x, 1 + x/sp.Rational(3, 2)), x)[0]
mK = 10 - 2*xs
print("  x^K =", xs, "; IMg(x^K) =", mK, "; q_1 =", mK - 1, "; q_2 =", (mK - 1)/2, "; p^K =", 10 - xs)
# general: C_i' = c + kappa_i q_i
kap1, kap2 = sp.symbols('kappa_1 kappa_2', positive=True)
Kk = 1/kap1 + 1/kap2
xg = sp.solve(sp.Eq(x, (a - 2*b*x - c)*Kk), x)[0]
print("  general: x^K =", sp.simplify(xg))

print("== III.2.2 Frontera sin pagos laterales (a = 1, b = 1, c_1 = 0, c_2 = 0.2); figura cartel_frontera")
# OJO: el conjunto de beneficios alcanzables sin pagos no es convexo, de modo que maximizar Pi_1 + w Pi_2 solo da
# las esquinas. La frontera se traza maximizando Pi_1 para cada Pi_2 dado, y la solucion de NASH, maximizando el
# producto de NASH directamente sobre las cuotas.
import numpy as np
from scipy.optimize import minimize
aa, bb, cc1, cc2 = 1.0, 1.0, 0.0, 0.2
def prof(q):
    qa, qb = q; p = aa - bb*(qa + qb)
    return (p - cc1)*qa, (p - cc2)*qb
qC = ((aa - 2*cc1 + cc2)/(3*bb), (aa - 2*cc2 + cc1)/(3*bb)); dC = prof(qC)
print("  COURNOT: q =", [round(v, 4) for v in qC], " Pi =", [round(v, 4) for v in dC])
def frontera(u2):
    mejor = None
    for qb in np.linspace(1e-5, 0.4, 20001):
        qa = (aa - cc2 - u2/qb)/bb - qb
        if qa < 0: continue
        P1 = (aa - bb*(qa + qb) - cc1)*qa
        if mejor is None or P1 > mejor[0]: mejor = (P1, qa, qb)
    return mejor
for u2 in (0.005, 0.01, 0.02, 0.03, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.15):
    P1, qa, qb = frontera(u2); print("  frontera: Pi_2 = %.4f  Pi_1 = %.4f" % (u2, P1))
f = lambda q: -np.log(max(prof(q)[0] - dC[0], 1e-12)) - np.log(max(prof(q)[1] - dC[1], 1e-12))
r = minimize(f, x0=[0.3, 0.15], method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 20000})
q = r.x; P = prof(q)
print("  NASH sin pagos K': q = (%.4f, %.4f), precio %.4f, Pi = (%.4f, %.4f), suma %.4f, perdida %.2f%%, parte de la 2 en la cantidad %.3f"
      % (q[0], q[1], aa - sum(q), P[0], P[1], sum(P), 100*(0.25 - sum(P))/0.25, q[1]/sum(q)))
vNn = (aa - cc1)**2/(4*bb); G0 = vNn - dC[0] - dC[1]
print("  NASH con pagos K (= SHAPLEY):", round(dC[0] + G0/2, 4), round(dC[1] + G0/2, 4), "; nucleo: de", (round(vNn - dC[1], 4), dC[1]), "a", (dC[0], round(vNn - dC[0], 4)))

print("== III.2.3 Incentivo a enganar (unidades (a-c)^2/b; x^C = (a-c)/b normalizado a 1)")
qK = sp.Rational(1, 4); qD = (1 - qK)/2
PiK = (1 - 2*qK)*qK; PiD = (1 - qD - qK)*qD; PiV = (1 - qD - qK)*qK
print("  q^K =", qK, "; q^D =", qD, "; Pi^K =", PiK, "; Pi^D =", PiD, "; victima =", PiV, "; COURNOT =", sp.Rational(1, 9))
print("  pendientes de las isobeneficio en la curva de contrato: dq2/dq1 =",
      sp.simplify(-(sp.diff((1 - q1 - q2)*q1, q1))/(sp.diff((1 - q1 - q2)*q1, q2)).subs(q2, sp.Rational(1, 2) - q1)),
      "y", sp.simplify(-(sp.diff((1 - q1 - q2)*q2, q1))/(sp.diff((1 - q1 - q2)*q2, q2)).subs(q2, sp.Rational(1, 2) - q1)))
nn = sp.symbols('n', positive=True)
qKn = (a - c)/(2*b*nn)
qDn = sp.simplify((a - c - b*(nn - 1)*qKn)/(2*b))
PiDn = sp.factor(sp.simplify((a - b*((nn - 1)*qKn + qDn) - c)*qDn))
PiKn = (a - c)**2/(4*b*nn)
print("  n empresas: q^D =", sp.factor(qDn), "; Pi^D =", PiDn, "; Pi^D/Pi^K =", sp.factor(sp.simplify(PiDn/PiKn)))
print("  Pi^D/Pi^K para n = 2, 3, 5, 10:", [sp.Rational((n + 1)**2, 4*n) for n in (2, 3, 5, 10)])
# Regla de OSBORNE: con las cuotas fijas, la cantidad total es q_i/s_i y el beneficio de i es s_i por el conjunto
si = sp.symbols('s_i', positive=True)
Pi_i = si*(a - b*x - c)*x
print("  regla de OSBORNE: d Pi_i/dx = 0 en x =", sp.solve(sp.diff(Pi_i, x), x), "(la cantidad de monopolio)")
gam = (1 - si)/si
print("  conjetura implicita gamma_i = (1-s_i)/s_i ; 1 + gamma_i =", sp.simplify(1 + gam), "; LERNER s_i(1+gamma_i)/|e| = 1/|e|")
