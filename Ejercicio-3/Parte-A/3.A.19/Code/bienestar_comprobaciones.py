# Comprobaciones del Anexo IV (el bienestar en el oligopolio), apartados IV.1 (la medida) y IV.2 (la ineficiencia productiva).
# Ejemplo conductor del tema: demanda inversa p = a - b x, coste marginal constante c (o c_1 < c_2), n empresas.
# Unidades: salvo que se diga otra cosa, excedentes en (a-c)^2/b (o (a-c_1)^2/b con costes distintos).
# Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/bienestar_comprobaciones.py
import sympy as sp
from fractions import Fraction as Fr

a, b, c, c1, c2, th, g, n = sp.symbols('a b c c_1 c_2 theta gamma n', positive=True)
x, s = sp.symbols('x s', positive=True)

print("== IV.1.1 La perdida a lo largo de la recta de conducta (demanda lineal)")
# Condicion agregada: P(x) - c + theta x P'(x) = 0 con P = a - b x
xth = sp.solve(sp.Eq(a - b*x - c - th*b*x, 0), x)[0]
print("  x(theta) =", sp.simplify(xth), " ; x^C/(1+theta)?", sp.simplify(xth - (a - c)/(b*(1 + th))) == 0)
marg = sp.simplify(a - b*xth - c)
print("  p - c =", sp.factor(marg))
PIE = sp.integrate(a - b*s - c, (s, xth, (a - c)/b))
PIE = sp.factor(sp.simplify(PIE))
print("  PIE(theta) =", PIE)
PIEM = sp.Rational(1, 8)*(a - c)**2/b
print("  PIE/PIE^M =", sp.factor(sp.simplify(PIE/PIEM)))
T = sp.factor(sp.simplify(marg*xth))
EC = sp.factor(sp.simplify(sp.Rational(1, 2)*b*xth**2))
print("  T = (p-c) x =", T, "; EC =", EC)
print("  EC + T + PIE = ET^C (= (a-c)^2/(2b))?", sp.simplify(EC + T + PIE - (a - c)**2/(2*b)) == 0)
print("  PIE/T =", sp.simplify(PIE/T))
print("  con theta = (1+gamma)/n: PIE =", sp.factor(sp.simplify(PIE.subs(th, (1 + g)/n))))
for nm, t in [("BERTRAND", 0), ("STACKELBERG", Fr(1, 3)), ("COURNOT n=2", Fr(1, 2)), ("COURNOT n=3", Fr(1, 3)), ("cartel", 1)]:
    t = sp.Rational(t)
    print("   %-12s theta=%s  x/x^C=%s  PIE=%s  PIE/PIE^M=%s  T=%s  T/Pi^M=%s  EC=%s" % (
        nm, t, sp.simplify(1/(1 + t)), sp.simplify(t**2/(2*(1 + t)**2)), sp.simplify(4*t**2/(1 + t)**2),
        sp.simplify(t/(1 + t)**2), sp.simplify(4*t/(1 + t)**2), sp.simplify(1/(2*(1 + t)**2))))

print("== IV.1.1 Caso general: dx/dtheta y aproximacion de segundo orden")
P = sp.Function('P')
X = sp.Function('X')(th)
F = P(X) - c + th*X*sp.diff(P(X), X)
dxdth = sp.solve(sp.Eq(sp.diff(F, th), 0), sp.diff(X, th))[0]
print("  dx/dtheta =", sp.simplify(dxdth))
# Con elasticidad constante P = A x^(-1/e): la condicion (1+theta) P' + theta x P'' < 0 equivale a theta/e < 1
A_, e_ = sp.symbols('A e', positive=True)
Pce = A_*x**(-1/e_)
cond = sp.simplify(((1 + th)*sp.diff(Pce, x) + th*x*sp.diff(Pce, x, 2))/sp.diff(Pce, x))
print("  CES: [(1+theta)P' + theta x P'']/P' =", sp.simplify(cond), " (positivo si theta < e)")

print("== IV.1.2 STACKELBERG: theta = sum s_i^2 (1+gamma_i), con gamma_1 = R_2' = -1/2, gamma_2 = 0")
s1, s2 = sp.Rational(2, 3), sp.Rational(1, 3)
print("  theta^S =", s1**2*(1 - sp.Rational(1, 2)) + s2**2*1)

print("== IV.1.2 Liderazgo en precios con producto diferenciado: ET^S < ET^B")
lam = sp.symbols('lambda', positive=True)
A1 = 1  # a - c = 1, b = 1
def ET_dif(n1, n2, l):
    # q_i = [(1-l) - nu_i + l nu_j]/(1-l^2); ET = U - c sum q = (q1+q2) - (q1^2 + 2 l q1 q2 + q2^2)/2  (a-c=1,b=1)
    q1_ = ((1 - l) - n1 + l*n2)/(1 - l**2)
    q2_ = ((1 - l) - n2 + l*n1)/(1 - l**2)
    return (q1_ + q2_) - (q1_**2 + 2*l*q1_*q2_ + q2_**2)/2
nuB = (1 - lam)/(2 - lam)
nu1S = (1 - lam)*(2 + lam)/(2*(2 - lam**2))
nu2S = (1 - lam)*(4 + 2*lam - lam**2)/(4*(2 - lam**2))
dif = sp.simplify(ET_dif(nu1S, nu2S, lam) - ET_dif(nuB, nuB, lam))
print("  ET^S - ET^B =", sp.factor(dif))
print("  signo en lambda = 0,1..0,9:", [round(float(dif.subs(lam, v/10)), 6) for v in range(1, 10)])

print("== IV.1.3 COURNOT con n empresas")
nn = sp.symbols('n', positive=True, integer=True)
print("  PIE^CN(n) =", sp.factor(sp.simplify(PIE.subs(th, 1/nn))), "; PIE/ET^C =", sp.factor(sp.simplify(PIE.subs(th, 1/nn)/((a - c)**2/(2*b)))))
print("  PIE/PIE^M para n=1..10:", [str(Fr(4, (k + 1)**2)) for k in range(1, 11)], [round(4/(k + 1)**2, 3) for k in range(1, 11)])
print("  PIE/ET^C para n=1..10:", [round(1/(k + 1)**2, 4) for k in range(1, 11)])
print("  PIE/(p x) con lineal y Harberger: 1/2 L^2 |e|, L = theta/|e| =>", end=" ")
pp = a - b*xth
eps = pp/(b*xth)
L = (pp - c)/pp
print(sp.simplify(PIE/(pp*xth) - sp.Rational(1, 2)*L**2*eps) == 0, "; = theta^2/(2|e|)?", sp.simplify(PIE/(pp*xth) - th**2/(2*eps)) == 0)

print("== IV.1.5 COURNOT: theta = H (suma de las condiciones ponderadas por las cuotas); gradiente de DANSBY-WILLIG")
# dW/dq_i = P - C_i' = s_i P/|e|  =>  ||grad W||/P = sqrt(sum s_i^2)/|e| = sqrt(H)/|e|
print("  (comprobacion trivial: sum (s_i/|e|)^2 = H/e^2)")

print("== IV.2 Costes crecientes: tamanos relativos en COURNOT y en el optimo")
k1, k2 = sp.symbols('kappa_1 kappa_2', positive=True)
print("  COURNOT q1/q2 = (b+k2)/(b+k1); optimo k2/k1; diferencia:", sp.factor(sp.simplify(k2/k1 - (b + k2)/(b + k1))))

print("== IV.2.2 Duopolio con costes distintos: perdida asignativa y productiva")
Am, Dc = sp.symbols('A Delta', positive=True)   # A = a - c_1, Delta = c_2 - c_1
q1c = (Am + Dc)/(3*b); q2c = (Am - 2*Dc)/(3*b); xc = q1c + q2c
pmc1 = Am - b*xc                      # p - c_1
aloc = sp.simplify(sp.Rational(1, 2)*pmc1*(Am/b - xc))
prod = sp.simplify(Dc*q2c)
tot = sp.factor(sp.simplify(aloc + prod))
print("  p - c_1 =", sp.factor(pmc1), "; x^* - x^CN =", sp.factor(Am/b - xc))
print("  asignativa =", sp.factor(aloc), "; productiva =", sp.factor(prod), "; total =", tot, "=", sp.expand(tot*18*b), "/(18b)")
# comprobacion directa: ET* - ET^CN
ETstar = Am**2/(2*b)
ETcn = sp.integrate(Am - b*s, (s, 0, xc)) - Dc*q2c   # medido con c_1 como origen
print("  directa:", sp.simplify(ETstar - ETcn - tot) == 0)
dtot = sp.diff(tot, Dc)
print("  d total/dDelta =", sp.factor(dtot), "; se anula en Delta =", sp.solve(dtot, Dc))
print("  total en Delta = A/2:", sp.simplify(tot.subs(Dc, Am/2)), " (monopolio de la 1: A^2/(8b))")
print("  total en Delta = 4A/11:", sp.simplify(tot.subs(Dc, 4*Am/11)), "=", float(sp.simplify(tot.subs({Dc: 4*Am/11, Am: 1, b: 1}))))
cruce = sp.solve(sp.Eq(tot, Am**2/(8*b)), Dc)
print("  perdida de COURNOT = monopolio de la eficiente en Delta =", cruce)
for d in (sp.Rational(4, 11), sp.Rational(5, 22)):
    q1v, q2v = q1c.subs(Dc, d*Am), q2c.subs(Dc, d*Am)
    print("   Delta = %s A: s_2 = %s" % (d, sp.simplify(q2v/(q1v + q2v))))
print("  derivadas en Delta=0: productiva", sp.simplify(sp.diff(prod, Dc).subs(Dc, 0)), "; asignativa", sp.simplify(sp.diff(aloc, Dc).subs(Dc, 0)))

print("== IV.2.2 Ejemplo numerico: A = 1, b = 1, Delta = 0,2")
v = {Am: 1, b: 1, Dc: sp.Rational(1, 5)}
print("  COURNOT: q1=%s q2=%s x=%s p-c1=%s asig=%s prod=%s total=%s" % tuple(sp.nsimplify(e.subs(v)) for e in (q1c, q2c, xc, pmc1, aloc, prod, tot)))
print("  BERTRAND: p = c2, x = 1 - 0,2 = 0,8; perdida = 0,2^2/2 =", Fr(1, 50))
print("  Monopolio de la 1 (cartel con pagos): x = 0,5; perdida = 1/8")
# Cartel sin pagos: solucion de NASH con desacuerdo en COURNOT (como en anx3:cuotas)
import math
def benef(qa, qb, d=0.2):
    p = 1 - qa - qb
    return p*qa, (p - d)*qb
d1, d2 = 0.16, 0.04
best = None
N = 1200
for i in range(N + 1):
    for j in range(N + 1):
        qa, qb = 0.5*i/N, 0.5*j/N
        P1, P2 = benef(qa, qb)
        if P1 > d1 and P2 > d2:
            val = (P1 - d1)*(P2 - d2)
            if best is None or val > best[0]:
                best = (val, qa, qb, P1, P2)
_, qa, qb, P1, P2 = best
xk = qa + qb
asig_k = 0.5*(1 - xk)**2
prod_k = 0.2*qb
print("  cartel sin pagos (NASH): q1=%.3f q2=%.3f x=%.3f p-c1=%.3f Pi1=%.3f Pi2=%.3f; asig=%.4f prod=%.4f total=%.4f" % (qa, qb, xk, 1 - xk, P1, P2, asig_k, prod_k, asig_k + prod_k))
print("  cartel sin pagos: beneficio conjunto = %.4f frente a 0,25 (%.1f %% menos)" % (P1 + P2, 100*(1 - (P1 + P2)/0.25)))
print("  ET^CN =", sp.nsimplify((ETstar - tot).subs(v)), "; EC^CN =", sp.nsimplify((b*xc**2/2).subs(v)))

print("== IV.2.3 El excedente total de COURNOT con costes distintos: ET = b x^2 (1/2 + H)")
cs = sp.symbols('c_1:4', positive=True)
nn3 = 3
pcn = (a + sum(cs))/(nn3 + 1)
qs = [(pcn - ci)/b for ci in cs]
X3 = sum(qs)
ET3 = sp.integrate(a - b*s, (s, 0, X3)) - sum(ci*qi for ci, qi in zip(cs, qs))
H3 = sum(qi**2 for qi in qs)/X3**2
print("  ET - b x^2 (1/2 + H) =", sp.simplify(ET3 - b*X3**2*(sp.Rational(1, 2) + H3)))

print("== IV.2.3 LAHIRI y ONO: efecto de una reduccion del coste de la empresa j (lineal, n empresas)")
nsym = sp.symbols('n', positive=True)
qj, X_ = sp.symbols('q_j x', positive=True)
# dW/dc_j = sum_i (P - c_i) dq_i/dc_j - q_j, con P - c_i = b q_i, dq_j/dc_j = -n/(b(n+1)), dq_i/dc_j = 1/(b(n+1))
dW = b*qj*(-nsym/(b*(nsym + 1))) + b*(X_ - qj)/(b*(nsym + 1)) - qj
print("  dW/dc_j =", sp.factor(sp.simplify(dW)), "  => bajar c_j sube W si s_j > 1/(2(n+1))")
dWs = b*qj*(nsym/(b*(nsym + 1))) - b*(X_ - qj)/(b*(nsym + 1))
print("  subvencion por unidad: dW/dsigma_j =", sp.factor(sp.simplify(dWs)), "  => sube W si s_j > 1/(n+1)")
# comprobacion con la formula ET = b x^2 (1/2 + H) y n = 3
dET = sp.diff(ET3, cs[2])
q3 = qs[2]
print("  con n=3, dET/dc_3 - [x - 8 q_3]/4 =", sp.simplify(dET - (X3 - 8*q3)/4))
# general: dW/dc_j = -2 q_j + (x P' + P'' sum q_i^2)/((n+1) P' + x P'')
Pp, Ppp, Hs = sp.symbols("P1 P2 H")
gen = -2*qj + (X_*Pp + Ppp*Hs*X_**2)/((nsym + 1)*Pp + X_*Ppp)
print("  general con P''=0:", sp.simplify(gen.subs(Ppp, 0) - (X_ - 2*(nsym + 1)*qj)/(nsym + 1)) == 0)
E = sp.symbols('E')
umbral = sp.simplify(((X_*Pp + Ppp*Hs*X_**2)/((nsym + 1)*Pp + X_*Ppp)/(2*X_)).subs(Ppp, -E*Pp/X_))
print("  umbral de cuota s_j (bajar c_j reduce W si s_j < umbral):", sp.factor(umbral))
# comprobacion numerica del caso general con demanda P = A x^(-1/e): n=2, costes distintos
def cournot_ces(cv, Aa=1.0, e=2.0):
    # resolver P(x)(1 - s_i/e) = c_i  =>  s_i = e (1 - c_i/P);  sum s_i = 1  => P = sum c_i / (n - 1/e)
    nfirm = len(cv)
    Pv = sum(cv)/(nfirm - 1/e)
    xv = (Aa/Pv)**e
    sh = [e*(1 - ci/Pv) for ci in cv]
    return Pv, xv, [si*xv for si in sh]
def W_ces(cv, Aa=1.0, e=2.0):
    Pv, xv, qv = cournot_ces(cv, Aa, e)
    # integral de A s^(-1/e) de 0 a x = A x^(1-1/e)/(1-1/e)
    return Aa*xv**(1 - 1/e)/(1 - 1/e) - sum(ci*qi for ci, qi in zip(cv, qv))
cv = [1.0, 1.3]
Pv, xv, qv = cournot_ces(cv)
hh = 1e-6
num = (W_ces([cv[0], cv[1] + hh]) - W_ces([cv[0], cv[1] - hh]))/(2*hh)
Hv = sum((qi/xv)**2 for qi in qv)
P1v = -(1/2.0)*Pv/xv          # P' = -(1/e) P/x
P2v = (1/2.0)*(1/2.0 + 1)*Pv/xv**2
genv = -2*qv[1] + (xv*P1v + P2v*Hv*xv**2)/(3*P1v + xv*P2v)
print("  CES e=2, c=(1;1,3): dW/dc_2 numerica = %.6f ; formula = %.6f ; s_2 = %.4f ; umbral = %.4f" % (
    num, genv, qv[1]/xv, (1 - Hv*1.5)/(2*(3 - 1.5))))

print("== IV.2.3 SALANT y SHAFFER: con suma de costes dada, x no cambia y H crece con la varianza")
cb, vv = sp.symbols('cbar V', positive=True)
# sum q_i^2 = sum (p - c_i)^2/b^2 = [n (p - cbar)^2 + n V]/b^2
print("  (identidad: sum (p-c_i)^2 = n (p-cbar)^2 + n Var(c))")

print("== IV.2.4 FARRELL y SHAPIRO (lineal, costes constantes)")
cM = sp.symbols('c_M')
p0 = sp.symbols('p', positive=True)
# precio sin cambio si p - c_M = b (q_1 + q_2) = (p - c_1) + (p - c_2)
print("  el precio baja solo si c_M <", sp.simplify(sp.solve(sp.Eq(p0 - cM, (p0 - c1) + (p0 - c2)), cM)[0]))
m = sp.symbols('m', positive=True)
dXI, XO, Xt = sp.symbols('dX_I X_O X', real=True)
# m de fuera: dq_i = -dX; dX = dX_I/(m+1); dCS = b X dX; dPi_O = -2 b X_O dX
dX = dXI/(m + 1)
dE = b*Xt*dX - 2*b*XO*dX
print("  efecto externo dE =", sp.factor(dE), " => con dX_I < 0, dE > 0 si X_O > X/2")
