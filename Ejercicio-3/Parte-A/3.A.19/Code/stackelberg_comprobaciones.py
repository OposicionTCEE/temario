# Comprobaciones del apartado del modelo de STACKELBERG y el compromiso (Anexo II, anx2:stackelberg).
# Todo lo que el texto da como derivado o como cálculo propio sale de aquí.
# Ejecutar con el python del sistema, que tiene sympy y scipy:  /usr/bin/python3 Code/stackelberg_comprobaciones.py
import sympy as sp
import numpy as np
from scipy.optimize import brentq, minimize_scalar

a, b, c, l, n = sp.symbols('a b c lambda n', positive=True)
q1, q2, qL = sp.symbols('q1 q2 qL', positive=True)

print('=== 1. Liderazgo en cantidades, duopolio lineal (anx2:stack_cantidades)')
P = a - b*(q1 + q2)
Pi1 = (P - c)*q1
Pi2 = (P - c)*q2
R2 = sp.solve(sp.diff(Pi2, q2), q2)[0]
print('R2(q1) =', R2)
print('demanda residual de la líder, p - c =', sp.expand((P - c).subs(q2, R2)))
q1S = sp.solve(sp.diff(Pi1.subs(q2, R2), q1), q1)[0]
q2S = sp.simplify(R2.subs(q1, q1S))
pS = sp.simplify(P.subs({q1: q1S, q2: q2S}))
print('q1S =', q1S, ' q2S =', q2S, ' xS =', sp.simplify(q1S + q2S), ' pS =', pS)
P1S = sp.factor(Pi1.subs({q1: q1S, q2: q2S})); P2S = sp.factor(Pi2.subs({q1: q1S, q2: q2S}))
print('Pi1S =', P1S, ' Pi2S =', P2S)
qCN = (a - c)/(3*b); PCN = sp.factor(Pi1.subs({q1: qCN, q2: qCN}))
print('PiCN =', PCN, ' cocientes líder/CN =', sp.simplify(P1S/PCN), ' seguidora/CN =', sp.simplify(P2S/PCN))
print('efecto estratégico en q^CN: q1 P\' R2\' =', sp.simplify(qCN*(-b)*sp.diff(R2, q1)))
xS = q1S + q2S; xCN = 2*qCN
print('EC: S', sp.factor(b*xS**2/2), ' CN', sp.factor(b*xCN**2/2))
print('pérdida respecto de (a-c)^2/(2b): S', sp.factor((a-c)**2/(2*b) - b*xS**2/2 - P1S - P2S),
      ' CN', sp.factor((a-c)**2/(2*b) - b*xCN**2/2 - 2*PCN))
R1 = sp.solve(sp.diff(Pi1, q1), q1)[0]
print('mejor respuesta ex post de la líder, R1(q2S) =', sp.simplify(R1.subs(q2, q2S)))
# Lente entre las isobeneficio de las dos por E^S (con a-c = 1, b = 1): q2 = 1 - q1 - 1/(8 q1) y q1 = 1 - q2 - 1/(16 q2).
print('cortes de las dos isobeneficio por E^S (q1):', np.roots([12, -8, 1]), '(q2 = q1/2)')
# Reparto de x^M que mejora a las dos: q1/2 > 1/8 y (1/2 - q1)/2 > 1/16, es decir, 1/4 < q1 < 3/8.

print('\n=== 2. Una líder y n-1 seguidoras de COURNOT')
qf = (a - c - b*qL)/(b*n)
qs = sp.symbols('qs')
print('comprobación de la seguidora:', sp.simplify(sp.solve(a - b*(qL + (n - 2)*qs + 2*qs) - c, qs)[0] - qf))
PL = (a - b*(qL + (n - 1)*qf) - c)*qL
print('demanda residual de la líder, p - c =', sp.factor(a - b*(qL + (n - 1)*qf) - c))
qLs = sp.solve(sp.diff(PL, qL), qL)[0]
print('qL =', sp.simplify(qLs), ' qf =', sp.simplify(qf.subs(qL, qLs)),
      ' margen =', sp.simplify(a - b*(qLs + (n - 1)*qf.subs(qL, qLs)) - c))
print('PiL =', sp.factor(PL.subs(qL, qLs)), ' Pif =', sp.factor(b*qf.subs(qL, qLs)**2))

print('\n=== 3. Cadena de tres empresas que deciden una tras otra')
x1, x2, x3 = sp.symbols('x1 x2 x3')
r3 = sp.solve(sp.diff((a - b*(x1 + x2 + x3) - c)*x3, x3), x3)[0]
r2 = sp.solve(sp.diff((a - b*(x1 + x2 + r3) - c)*x2, x2), x2)[0]
s1 = sp.solve(sp.diff((a - b*(x1 + r2 + r3.subs(x2, r2)) - c)*x1, x1), x1)[0]
s2 = r2.subs(x1, s1); s3 = r3.subs({x1: s1, x2: s2})
print('q_k:', sp.simplify(s1), sp.simplify(s2), sp.simplify(s3))

print('\n=== 4. La guerra de STACKELBERG: las dos producen x^M')
print('margen con 2 x^M =', sp.simplify(a - b*2*(a - c)/(2*b) - c))

print('\n=== 5. Liderazgo en precios con el sistema lineal (anx2:stack_precios), márgenes nu = p - c')
n1, n2 = sp.symbols('nu1 nu2')
A = (1 - l)*(a - c); D = b*(1 - l**2)
d1 = (A - n1 + l*n2)/D; d2 = (A - n2 + l*n1)/D
R2p = sp.solve(sp.diff(n2*d2, n2), n2)[0]
print('R2(nu1) =', sp.factor(R2p))
print('numerador de la demanda de la líder sobre R2 =', sp.factor(sp.expand((A - n1 + l*n2).subs(n2, R2p))))
n1S = sp.solve(sp.diff((n1*d1).subs(n2, R2p), n1), n1)[0]
n2S = sp.simplify(R2p.subs(n1, n1S))
nB = A/(2 - l)
print('nu1S =', sp.factor(n1S)); print('nu2S =', sp.factor(n2S))
for nombre, e in [('nu1S-nuB', n1S - nB), ('nu2S-nuB', n2S - nB), ('nu1S-nu2S', n1S - n2S)]:
    print(nombre, '=', sp.factor(sp.simplify(e)))
q1Sp = sp.factor(d1.subs({n1: n1S, n2: n2S})); q2Sp = sp.factor(d2.subs({n1: n1S, n2: n2S}))
print('q1S =', q1Sp, ' q2S =', q2Sp, ' q2S-q1S =', sp.factor(sp.simplify(q2Sp - q1Sp)))
print('xS - xB =', sp.factor(sp.simplify(q1Sp + q2Sp - 2*nB/D)))
P1Sp = sp.factor(n1S*q1Sp); P2Sp = sp.factor(n2S*q2Sp); PB = sp.factor(nB**2/D)
print('Pi1S =', P1Sp); print('Pi2S =', P2Sp); print('PiB =', PB)
print('Pi1S-PiB =', sp.factor(sp.simplify(P1Sp - PB))); print('Pi2S-Pi1S =', sp.factor(sp.simplify(P2Sp - P1Sp)))
R1p = sp.solve(sp.diff(n1*d1, n1), n1)[0]
print('R1(nu2S) - nu1S =', sp.factor(sp.simplify(R1p.subs(n2, n2S) - n1S)))

print('\n=== 6. Liderazgo en cantidades con el sistema lineal (nota de la dualidad)')
y1, y2 = sp.symbols('y1 y2')
Q1 = (a - b*y1 - l*b*y2 - c)*y1; Q2 = (a - b*y2 - l*b*y1 - c)*y2
r2q = sp.solve(sp.diff(Q2, y2), y2)[0]
y1S = sp.solve(sp.diff(Q1.subs(y2, r2q), y1), y1)[0]; y2S = r2q.subs(y1, y1S)
PLq = sp.factor(Q1.subs({y1: y1S, y2: y2S})); PFq = sp.factor(sp.simplify(Q2.subs({y1: y1S, y2: y2S})))
print('q1S =', sp.factor(y1S), ' q2S =', sp.factor(sp.simplify(y2S)))
print('PiL - PiF =', sp.factor(sp.simplify(PLq - PFq)), '(signo de lambda: con lambda < 0, ventaja de la seguidora)')

print('\n=== 7. La cantidad de la líder frente a la de monopolio con demandas no lineales (nota OJO)')
def seguidora(Pf, cc, x1v):
    f = lambda x2v: Pf(x1v + x2v) - cc + x2v*(Pf(x1v + x2v + 1e-7) - Pf(x1v + x2v - 1e-7))/2e-7
    try:
        return brentq(f, 1e-9, 5)
    except ValueError:
        return 0.0
for nombre, Pf, cc, hi in [('p = 1 - x^2, c = 0,1', lambda x: 1 - x**2 if x < 1 else 0.0, 0.1, 1.0),
                           ('p = x^(-1/2), c = 1', lambda x: x**-0.5, 1.0, 5.0),
                           ('p lineal 1 - x, c = 0,1', lambda x: 1 - x, 0.1, 1.0)]:
    lid = minimize_scalar(lambda t: -(Pf(t + seguidora(Pf, cc, t)) - cc)*t, bounds=(1e-6, hi), method='bounded')
    mon = minimize_scalar(lambda t: -(Pf(t) - cc)*t, bounds=(1e-6, hi), method='bounded')
    print('%-26s líder %.4f   monopolio %.4f' % (nombre, lid.x, mon.x))

print('\n=== 8. Coordenadas de la figura de precios (c = 0, a = 1, b = 1, lambda = 0,9)')
lv = 0.9; Av = 0.1
nuB = Av/(2 - lv); nu1 = Av*(2 + lv)/(2*(2 - lv**2)); nu2 = (Av + lv*nu1)/2; pA = (Av + lv*nu2)/2
print('pB = %.6f  p1S = %.6f  p2S = %.6f  A = (%.6f, %.6f)' % (nuB, nu1, nu2, pA, nu2))
print('nivel de la isobeneficio por E^S (por b(1-l^2)) = %.7f; por E^B = %.7f' % (nu1*(Av - nu1 + lv*nu2), nuB**2))
