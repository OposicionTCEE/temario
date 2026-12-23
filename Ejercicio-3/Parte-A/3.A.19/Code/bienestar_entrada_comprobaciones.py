# Comprobaciones del Anexo IV (el bienestar en el oligopolio), apartados IV.3 (la entrada), IV.4 (la posicion y la calidad)
# y IV.5 (la colusion y el balance). Ejemplo conductor: p = a - b x, coste marginal c, coste de entrada F.
# Notacion: A = (a-c)^2/b; K = A/F (tamano del mercado medido en costes fijos); n* entrada libre, n^o optimo con entrada regulada.
# Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/bienestar_entrada_comprobaciones.py
import sympy as sp
from fractions import Fraction as Fr
import math

a, b, c, F, n, g, th = sp.symbols('a b c F n gamma theta', positive=True)
s, x = sp.symbols('s x', positive=True)
al = a - c
A = al**2/b

print("== IV.3.1 COURNOT lineal con coste de entrada F")
q = al/(b*(n + 1)); X = n*q; m = a - b*X - c
Pi = sp.simplify(m*q - F)
print("  q_n =", sp.simplify(q), "; x_n =", sp.simplify(X), "; p-c =", sp.simplify(m), "; Pi(n) =", sp.factor(Pi + F), "- F")
ET = sp.integrate(a - b*s - c, (s, 0, X)) - n*F
ET = sp.simplify(ET)
print("  ET(n) =", sp.simplify(ET), " ; = (A/2)(1-1/(n+1)^2) - nF ?", sp.simplify(ET - (A/2*(1 - 1/(n + 1)**2) - n*F)) == 0)
dET = sp.simplify(sp.diff(ET, n))
print("  dET/dn =", sp.factor(dET + F), "- F")
deco = sp.simplify(Pi + n*m*sp.diff(q, n))
print("  descomposicion Pi + n(p-c)q'(n) = dET/dn ?", sp.simplify(deco - dET) == 0, "; termino de robo:", sp.factor(n*m*sp.diff(q, n)))
print("  segunda derivada:", sp.factor(sp.diff(ET, n, 2)), " (<0: concava)")
K = sp.symbols('K', positive=True)
no = K**sp.Rational(1, 3) - 1; ne = sp.sqrt(K) - 1
print("  n^o+1 = K^(1/3), n*+1 = K^(1/2); n^o+1 = (n*+1)^(2/3)")
for nstar in [3, 7, 26, 63]:
    Kv = (nstar + 1)**2
    print("   n* = %d -> K = %d, n^o (continuo) = %.3f" % (nstar, Kv, Kv**(1/3) - 1))
# perdida de la entrada libre frente al optimo con entrada regulada (continuo), en unidades de F
v = sp.symbols('v', positive=True)
ETF = lambda nn, KK: KK/2*(1 - 1/(nn + 1)**2) - nn
lossF = sp.simplify(ETF(v**sp.Rational(2, 3) - 1, v**2) - ETF(v - 1, v**2))
print("  ET(n^o)-ET(n*) en unidades de F, con v = n*+1:", sp.expand(lossF))
print("   con n*=7:", lossF.subs(v, 8), "; ET(n^o) =", sp.simplify(ETF(3, 64)))
print("  enteros con K = 64:", [(k, round(ETF(k, 64), 3)) for k in range(1, 9)], "; Pi(7) =", 64/64 - 1, "; Pi(8) =", 64/81 - 1)

print("== IV.3.2 Numeros enteros (MANKIW y WHINSTON): ET(n)-ET(n-1) <= Pi(n-1) en el lineal")
for KK in [3, 5, 10, 17, 50, 120]:
    ok = all(ETF(k, KK) - ETF(k - 1, KK) <= (KK/k**2 - 1) + 1e-12 for k in range(1, 40))
    nst = max([k for k in range(0, 200) if k == 0 or KK/(k + 1)**2 - 1 >= 0])
    nopt = max(range(0, 200), key=lambda k: ETF(k, KK))
    print("   K=%s: cota cumplida %s; n* = %d, n^o = %d" % (KK, ok, nst, nopt))
# region con defecto: n* = m y n^o >= m+1
for mm in range(0, 5):
    lo = 2*(mm + 1)**2*(mm + 2)**2/(2*mm + 3); hi = (mm + 2)**2
    print("   n* = %d exige K < %d; ET(m+1)>ET(m) exige K > %.3f -> region %s" % (mm, hi, lo, "SI" if lo < hi else "no"))
mmv = sp.symbols('m', positive=True)
print("   condicion 2m+3 > 2(m+1)^2 <=> m <", sp.nsolve(2*mmv**2 + 2*mmv - 1, mmv, 0.4))
print("   monopolio: ET(1)>0 si K>8/3; Pi(1)<0 si K<4")

print("== IV.3.4 Disuasion (DIXIT, 1980), alfa = a-c-c_k, perdidas frente al optimo (una empresa al coste c+c_k)")
al2, y = sp.symbols('alpha y', positive=True)
Fv = al2**2*y**2/(4*b)
kb = al2*(1 - y)/b
L_det = sp.simplify((al2 - b*kb)**2/(2*b))
L_acc = sp.simplify((al2/4)**2/(2*b) + Fv)
L_sim = sp.simplify((al2/3)**2/(2*b) + Fv)
print("  disuasion:", L_det, "= 2F ?", sp.simplify(L_det - 2*Fv) == 0)
print("  acomodacion STACKELBERG:", sp.expand(L_acc), "; simultaneo COURNOT:", sp.expand(L_sim))
print("  disuadir mejor que acomodar si F <", sp.solve(sp.Eq(2*Fv, L_acc), y), "-> y=1/(2 sqrt2); F = alfa^2/(32 b)")
print("  disuadir mejor que simultaneo si F <", sp.solve(sp.Eq(2*Fv, L_sim), y), "-> F = alfa^2/(18 b)")
print("  zona disuadida (rentabilidad): y en [(2-sqrt2)/4, 1/2) -> F en [", sp.N((3 - 2*sp.sqrt(2))/32, 4), ", 1/16) alfa^2/b")
print("  produccion disuadiendo > STACKELBERG total (3/4) si y < 1/4 <=> F < alfa^2/(64 b)")
print("  en el bloqueo, F = 1/16: perdida 2F =", sp.Rational(2, 16), "= monopolio 1/8")

print("== IV.4.1 HOTELLING: coste total de desplazamiento con posiciones simetricas s, 1-s (t=1)")
z, sv = sp.symbols('z s', nonnegative=True)
Cl = sp.simplify(2*(sp.integrate(sv - z, (z, 0, sv)) + sp.integrate(z - sv, (z, sv, sp.Rational(1, 2)))))
Cq = sp.expand(2*sp.integrate((z - sv)**2, (z, 0, sp.Rational(1, 2))))
print("  lineal:", sp.expand(Cl), "; cuadratico:", Cq)
for val in [0, sp.Rational(1, 4), sp.Rational(1, 2)]:
    print("   s=%s: lineal %s, cuadratico %s" % (val, Cl.subs(sv, val), Cq.subs(sv, val)))
print("  minimos:", sp.solve(sp.diff(Cl, sv), sv), sp.solve(sp.diff(Cq, sv), sv))
# posiciones dadas en los cuartiles con coste cuadratico: margen t (z2-z1) = t/2
print("  cuadratico, extremos: margen t, desplazamiento 1/12; cuartiles: margen 1/2, desplazamiento 1/48")
print("  ganancia de los compradores al pasar de extremos a cuartiles:", sp.Rational(1, 2) + sp.Rational(1, 12) - sp.Rational(1, 48), "; perdida de las empresas: 1/2")
# privado frente a social con precios fijos (lineal): dC/ds y demanda
print("  dC_lineal/ds =", sp.diff(Cl, sv), " (negativa si s<1/4)")

print("== IV.4.3 Tres empresas, coste cuadratico: equilibrio de localizacion simetrico (z1, 1/2, 1-z1)")
p1, p2, p3, z1, z2, z3, t = sp.symbols('p1 p2 p3 z1 z2 z3 t', real=True)
h12 = (z1 + z2)/2 + (p2 - p1)/(2*t*(z2 - z1))
h23 = (z2 + z3)/2 + (p3 - p2)/(2*t*(z3 - z2))
q1 = h12; q2 = h23 - h12; q3 = 1 - h23
foc = [sp.diff((p1 - 0)*q1, p1), sp.diff(p2*q2, p2), sp.diff(p3*q3, p3)]
sol = sp.solve(foc, [p1, p2, p3], dict=True)[0]
Pi1 = sp.simplify((p1*q1).subs(sol))
dPi1 = sp.simplify(sp.diff(Pi1, z1).subs({z2: sp.Rational(1, 2), z3: 1 - z1, t: 1}))
roots = [r for r in sp.solve(sp.numer(sp.together(dPi1)), z1) if r.is_real]
print("  raices de dPi1/dz1 = 0 en la configuracion simetrica:", [sp.N(r, 5) for r in roots])
for r in roots:
    rv = float(r)
    if -0.5 < rv < 0.5:
        sub = {z1: rv, z2: 0.5, z3: 1 - rv, t: 1}
        pv = {k: float(vv.subs(sub)) for k, vv in sol.items()}
        H12 = float(h12.subs(sub).subs(pv)); H23 = float(h23.subs(sub).subs(pv))
        cost = (sp.integrate((z - rv)**2, (z, 0, H12)) + sp.integrate((z - 0.5)**2, (z, H12, H23)) + sp.integrate((z - (1 - rv))**2, (z, H23, 1)))
        print("   z1 = %.4f: precios %s, fronteras %.4f %.4f, desplazamiento %.5f (optimo 1/108 = %.5f)" % (rv, {str(k): round(vv, 4) for k, vv in pv.items()}, H12, H23, float(cost), 1/108))

print("== IV.4.2 Vertical canonico (SHAKED y SUTTON, 1982, version de TIROLE)")
fl, fh, u1, u2 = sp.symbols('varphi_l varphi_h u1 u2', positive=True)
hat = (fh + fl)/3
W = u1*sp.integrate(s, (s, fl, hat)) + u2*sp.integrate(s, (s, hat, fh))
Wopt = u2*sp.integrate(s, (s, fl, fh))
print("  perdida frente a todos en u2:", sp.factor(sp.simplify(Wopt - W)), "; = (u2-u1)(fh-2fl)(fh+4fl)/18 ?",
      sp.simplify(Wopt - W - (u2 - u1)*(fh - 2*fl)*(fh + 4*fl)/18) == 0)
print("  valor social de u1:", sp.factor(sp.diff(W, u1)), "; privado:", -(fh - 2*fl)**2/9)
print("  ejemplo fl=1, fh=3:", sp.factor(sp.diff(W, u1)).subs({fl: 1, fh: 3}), (-(fh - 2*fl)**2/9).subs({fl: 1, fh: 3}))

print("== IV.5.1 Del COURNOT del duopolio al cartel (unidades de A=(a-c)^2/b)")
ECf = lambda T: sp.Rational(1, 2)/(1 + T)**2
Pf = lambda T: T/(1 + T)**2
PIEf = lambda T: T**2/(2*(1 + T)**2)
h = sp.Rational(1, 2); k1 = sp.Integer(1); z0 = sp.Integer(0)
print("  de CN a K: compradores", ECf(h) - ECf(k1), "; empresas", Pf(k1) - Pf(h), "; perdida", PIEf(k1) - PIEf(h))
print("  de B a K: compradores", ECf(z0) - ECf(k1), "; empresas", Pf(k1) - Pf(z0), "; perdida", PIEf(k1) - PIEf(z0))
dp = sp.Rational(1, 2) - sp.Rational(1, 3); xk = sp.Rational(1, 2); xcn = sp.Rational(2, 3)
print("  rectangulo Dp*x^K =", dp*xk, "; triangulo =", dp*(xcn - xk)/2, "; margenes perdidos (p^CN-c)Dx =", sp.Rational(1, 3)*(xcn - xk))
print("  derivadas: dPIE/dtheta =", sp.simplify(sp.diff(th**2/(2*(1 + th)**2), th)), "; dSumPi/dtheta =", sp.factor(sp.diff(th/(1 + th)**2, th)))
# sobreprecio: D/T aproximado
om, e, L0 = sp.symbols('omega epsilon L0', positive=True)
DT = e*(om/2 + L0)/(1 - e*om)
print("  D/T ~", DT, "; om=0.23,e=1,L0=0:", round(float(DT.subs({om: 0.23, e: 1, L0: 0})), 3), "; om=0.16:", round(float(DT.subs({om: 0.16, e: 1, L0: 0})), 3),
      "; om=0.23,e=1,L0=0.2:", round(float(DT.subs({om: 0.23, e: 1, L0: 0.2})), 3))
# comprobacion exacta lineal de la aproximacion: p0 = c + L0 p0, demanda lineal con elasticidad e en p0
def exacta(omv, ev, L0v):
    p0 = 1.0; cc = p0*(1 - L0v); x0 = 1.0; bb = p0/(ev*x0); aa = p0 + bb*x0
    pk = p0*(1 + omv); xk_ = (aa - pk)/bb
    T = (pk - p0)*xk_; D = 0.5*(pk - p0)*(x0 - xk_) + (p0 - cc)*(x0 - xk_)
    return D/T
print("  exacta lineal om=0.23,e=1,L0=0:", round(exacta(0.23, 1, 0), 3), "; L0=0.2:", round(exacta(0.23, 1, 0.2), 3))

print("== IV.5.2 Conducta y entrada libre: n*+1+gamma = sqrt((1+gamma)K)")
Pin = sp.simplify(A*(1 + g)/(n + 1 + g)**2)
tot = sp.simplify(A*((1 + g)/n)/(1 + (1 + g)/n)**2)
print("  beneficio por empresa con theta=(1+gamma)/n:", sp.simplify(tot/n), "=", Pin, "?", sp.simplify(tot/n - Pin) == 0)
print("  cartel con entrada libre (theta=1): Pi^M/n = F -> n = K/4; ET = EC^M = A/8")
for KK in [16, 36, 64]:
    vv = math.sqrt(KK)
    print("   K=%d: COURNOT n*=%.2f ET=%.3fF ; cartel n=%.1f ET=%.3fF ; monopolio ET=%.3fF ; primer optimo %.3fF" % (
        KK, vv - 1, KK/2 + 0.5 - vv, KK/4, KK/8, 3*KK/8 - 1, KK/2 - 1))

print("== IV.5.4 Balance: perdidas frente al primer optimo (una empresa al coste, F subvencionado), unidades de A, con v = n*+1")
vv = sp.symbols('v', positive=True)
l_e = sp.simplify((sp.Rational(1, 2) - 1/vv**2) - (sp.Rational(1, 2) + 1/(2*vv**2) - 1/vv))
l_M = sp.Rational(1, 8)
l_o = sp.simplify((sp.Rational(1, 2) - 1/vv**2) - (sp.Rational(1, 2) - sp.Rational(3, 2)*vv**sp.Rational(-4, 3) + vv**-2))
l_AC = (1 - sp.sqrt(1 - 4/vv**2))**2/8
l_K = sp.simplify((sp.Rational(1, 2) - 1/vv**2) - sp.Rational(1, 8))
print("  entrada libre:", l_e, "; monopolio:", l_M, "; COURNOT con entrada regulada:", l_o, "; precio = coste medio:", l_AC, "; cartel con entrada libre:", l_K)
print("  l_e = l_M en v =", sp.solve(sp.Eq(l_e, l_M), vv), " -> n* = 1 y n* = 5; maximo de l_e en v =", sp.solve(sp.diff(l_e, vv), vv), "valor", l_e.subs(vv, 3))
for vval in [2, 3, 4, 6, 8, 12]:
    print("   v=%d: e %.4f M %.4f o %.4f AC %.5f K %.4f" % (vval, float(l_e.subs(vv, vval)), 0.125, float(l_o.subs(vv, vval)), float(l_AC.subs(vv, vval)), float(l_K.subs(vv, vval))))
# enteros con K = 16 y K = 20 (unidades de F)
for KK in [16, 20]:
    ETn = {k: KK/2*(1 - 1/(k + 1)**2) - k for k in range(1, 8)}
    nst = max(k for k in range(1, 20) if KK/(k + 1)**2 >= 1)
    mAC = (1 - math.sqrt(1 - 4/KK))/2
    print("   K=%d: n*=%d ET(n*)=%.3fF; n^o=%d ET=%.3fF; monopolio %.3fF; coste medio %.3fF; primer optimo %.3fF" % (
        KK, nst, ETn[nst], max(ETn, key=ETn.get), max(ETn.values()), ETn[1], KK/2 - 1 - KK*mAC**2/2, KK/2 - 1))

print("== IV.4.3 Tres empresas en (1/8, 1/2, 7/8): coste de desplazamiento exacto")
R = sp.Rational
zz = sp.symbols('zz')
c_eq = (sp.integrate((zz - R(1, 8))**2, (zz, 0, R(13, 48))) + sp.integrate((zz - R(1, 2))**2, (zz, R(13, 48), R(35, 48)))
        + sp.integrate((zz - R(7, 8))**2, (zz, R(35, 48), 1)))
c_loc = (sp.integrate((zz - R(1, 8))**2, (zz, 0, R(5, 16))) + sp.integrate((zz - R(1, 2))**2, (zz, R(5, 16), R(11, 16)))
         + sp.integrate((zz - R(7, 8))**2, (zz, R(11, 16), 1)))
print("  equilibrio:", c_eq, "; posiciones con el mas proximo:", c_loc, "; optimo 1/108; cociente", float(c_eq/R(1, 108)))
print("  parte de la posicion en el exceso:", float((c_loc - R(1, 108))/(c_eq - R(1, 108))))
z1v = R(1, 8)
print("  margenes:", (R(1, 2) - z1v)*(R(1, 2) + z1v/3), (R(1, 2) - z1v)*(R(1, 2) - z1v/3), "; frontera:", R(1, 4) + z1v/6)
print("  n empresas en (2i-1)/(2n): lineal t/(4n), cuadratico t/(12 n^2); minimo de nF + t/(4n) en n = (1/2) sqrt(t/F)")
