# Comprobaciones de la segunda mitad del apartado de la colusión tácita (Anexo III, subapartados de la vigilancia
# imperfecta, la demanda que fluctúa, las asimetrías y el contacto en varios mercados) y de las cifras de las figuras
# colusion_vigilancia y colusion_auges.
# Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/colusion_segunda_comprobaciones.py
# (el python3 de Homebrew no tiene sympy).
import math
import sympy as sp

d = sp.symbols('delta', positive=True)

print("== 1. Vigilancia imperfecta: modelo de precios de TIROLE (1988, pp. 262-264), a partir de GREEN y PORTER (1984)")
z, PM, tau = sp.symbols('zeta PiM tau', positive=True)
VK, VG = sp.symbols('VK VG')
# V^K = (1-z)(PM/2 + d V^K) + z d V^G ;  V^G = d^tau V^K
sol = sp.solve([sp.Eq(VK, (1 - z) * (PM / 2 + d * VK) + z * d * VG), sp.Eq(VG, d**tau * VK)], [VK, VG], dict=True)[0]
print("   V^K =", sp.simplify(sol[VK]))
print("   V^K coincide con (1-z)(PM/2)/[1-(1-z)d-z d^(tau+1)]:",
      sp.simplify(sol[VK] - (1 - z) * (PM / 2) / (1 - (1 - z) * d - z * d**(tau + 1))) == 0)
# Desviación: (1-z)(PM + d V^G) + z d V^G <= V^K  <=>  d (V^K - V^G) >= PM/2
desv = (1 - z) * (PM + d * sol[VG]) + z * d * sol[VG]
print("   V^K - desviación = (1-z)[d(V^K-V^G) - PM/2]:",
      sp.simplify(sol[VK] - desv - (1 - z) * (d * (sol[VK] - sol[VG]) - PM / 2)) == 0)
lhs = sp.simplify(d * (sol[VK] - sol[VG]) - PM / 2)
cond = sp.expand(sp.simplify(lhs * 2 * (1 - (1 - z) * d - z * d**(tau + 1)) / PM))
print("   condición x 2[1-(1-z)d-z d^(tau+1)]/PM - [2(1-z)d + (2z-1)d^(tau+1) - 1] =",
      sp.simplify(cond - (2 * (1 - z) * d + (2 * z - 1) * d**(tau + 1) - 1)))
zn, dn = 0.2, 0.8
for Tn in range(0, 6):
    g = 2 * (1 - zn) * dn + (2 * zn - 1) * dn**(Tn + 1)
    print(f"   zeta={zn}, delta={dn}, tau={Tn}: 2(1-z)d+(2z-1)d^(tau+1) = {g:.4f}", "cumple" if g >= 1 else "no cumple")
Tst = math.log((2 * (1 - zn) * dn - 1) / (1 - 2 * zn)) / math.log(dn) - 1
print(f"   raíz real de tau: {Tst:.3f}; menor entero que cumple: 3")
V3 = (1 - zn) * 0.5 / (1 - (1 - zn) * dn - zn * dn**4)
Vperf = (1 - zn) * 0.5 / (1 - dn)
print(f"   V^K (tau=3) = {V3:.4f} PiM; con vigilancia perfecta (1-z)(PM/2)/(1-d) = {Vperf:.4f} PiM; pérdida = {1 - V3 / Vperf:.4f}")
print(f"   duración media de la fase de colusión 1/zeta = {1 / zn:.1f}; fracción del tiempo en guerra = tau/(1/zeta+tau) = {3 / (1 / zn + 3):.4f}")
print(f"   con tau infinito hace falta 2(1-z)d >= 1: con zeta=0,2, delta >= {1 / (2 * (1 - zn)):.4f}")
print("   con tau=0 la condición es d >= 1 (imposible):", sp.simplify((2 * (1 - z) * d + (2 * z - 1) * d) - d) == 0)

print("== 2. Demanda que fluctúa: ROTEMBERG y SALONER (1986), versión de TIROLE (1988, pp. 248-250)")
PR, PA, pA = sp.symbols('PiR PiA piA', positive=True)
V = (PR + PA) / (4 * (1 - d))
print("   colusión plena: PiA/2 <= d V  <=>  d >=", sp.simplify(sp.solve(sp.Eq(PA / 2, d * V), d)[0]))
piAsol = sp.solve(sp.Eq(pA / 2, d * (PR + pA) / (4 * (1 - d))), pA)[0]
psi = d / (2 - 3 * d)
print("   beneficio del auge sostenible = psi PiR:", sp.simplify(piAsol - psi * PR) == 0)
print("   psi >= 1  <=>  delta >= 1/2:", sp.solve(sp.Eq(psi, 1), d))
dn = 0.6
psin = dn / (2 - 3 * dn)
print(f"   delta=0,6: psi = {psin:.4f}; delta^ con aA=2 (PiA=1, PiR=1/4) = {2 * 1 / (3 * 1 + 0.25):.4f}")
for aA in [1.5, math.sqrt(3), 2.0, 2.5, 3.0]:
    pm = aA / 2
    p = pm if aA**2 / 4 <= psin / 4 else (aA - math.sqrt(aA**2 - psin)) / 2
    print(f"   a_A={aA:.4f}: precio de monopolio del auge {pm:.4f}; precio sostenible del auge {p:.4f}; recesión 0,5")
aAs = sp.symbols('a_A', positive=True)
print("   el precio del auge iguala al de la recesión (1/2) en a_A =", sp.solve(sp.Eq(sp.Rational(1, 2) * (aAs - sp.Rational(1, 2)), psi / 4), aAs),
      "= (1-d)/(2-3d):", sp.simplify(sp.solve(sp.Eq(sp.Rational(1, 2) * (aAs - sp.Rational(1, 2)), psi / 4), aAs)[0] - (1 - d) / (2 - 3 * d)) == 0)

print("== 3. Crecimiento de la demanda (TIROLE, 1988, p. 250, ejercicio 6.4): factor efectivo delta (1+g)")
g, n, PMs = sp.symbols('g n PiM', positive=True)
lhs = (PMs / n) / (1 - d * (1 + g))
print("   PiM/[n(1-d(1+g))] >= PiM  <=>  d(1+g) >= 1-1/n:", sp.simplify(sp.solve(sp.Eq(lhs, PMs), d)[0] * (1 + g) - (1 - 1 / n)) == 0)

print("== 4. Asimetría de costes con precios y producto homogéneo (cálculo propio)")
s1, A, B = sp.symbols('s1 A B', positive=True)
# Empresa 1: s1 A/(1-d) >= A + d B/(1-d)  <=> s1 >= 1 - d(1 - B/A);  empresa 2: s1 <= d
lim1 = sp.solve(sp.Eq(s1 * A / (1 - d), A + d * B / (1 - d)), s1)[0]
print("   cota de la eficiente: s1 >=", sp.simplify(lim1), "; de la ineficiente: s1 <= delta")
print("   factible si delta >= 1/(2 - B/A):", sp.simplify(sp.solve(sp.Eq(lim1, d), d)[0] - 1 / (2 - B / A)) == 0)
a, c1, Dc, p = sp.symbols('a c1 Deltac p', positive=True)
Ap = (p - c1) * (a - p)            # b = 1
Bv = Dc * (a - c1 - Dc)
p1 = (a + c1) / 2
print("   B/A con p = (a+c1)/2:", sp.factor(sp.simplify(Bv / Ap.subs(p, p1))), "(= 4 Dc (a-c1-Dc)/(a-c1)^2)")
dd = 0.2
th = 4 * dd * (1 - dd)
print(f"   Dc/(a-c1)=0,2: B/A = {th:.4f}; delta crítico = {1 / (2 - th):.4f}; con delta = 0,8, s1 entre {1 - 0.8 * (1 - th):.4f} y 0,8")
print("   delta crítico = 1/(2[(1-d)^2+d^2]) con d=0,2:", 1 / (2 * ((1 - dd)**2 + dd**2)))

print("== 5. Capacidades (cálculo propio en la línea de COMPTE, JENNY y REY, 2002)")
def proporcional(ks):
    k = sum(ks)
    out = []
    for ki in ks:
        qmin = max(0.0, 1 - (k - ki))
        out.append((ki - ki / k) / (ki - qmin))
    return out
def libre(ks):
    k = sum(ks)
    kL = max(ks)
    return (k - 1) / ((k - 1) + min(1.0, k - kL))
for ks in [(0.5, 0.5, 0.5), (0.7, 0.4, 0.4), (0.9, 0.3, 0.3)]:
    r = proporcional(ks)
    k = sum(ks)
    print(f"   capacidades {ks}: suma {k:.2f}; cuotas proporcionales: factores {[round(x, 4) for x in r]}, máximo {max(r):.4f}",
          f"= max(1-1/k, kL/k) = {max(1 - 1 / k, max(ks) / k):.4f}; reparto libre: {libre(ks):.4f}")
# Comprobación del reparto libre con un programa lineal sencillo: menor delta con cuotas que cumplen todas las condiciones
def factible(ks, dl):
    k = sum(ks)
    need = [(1 - dl) * ki + dl * max(0.0, 1 - (k - ki)) for ki in ks]
    return sum(need) <= 1 + 1e-12 and all(nd <= ki + 1e-12 for nd, ki in zip(need, ks))
for ks in [(0.7, 0.4, 0.4), (0.9, 0.3, 0.3)]:
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if factible(ks, mid) else (mid, hi)
    print(f"   reparto libre por bisección {ks}: {hi:.4f}")

print("== 6. Contacto en varios mercados (TIROLE, 1988, p. 251)")
print("   raíz positiva de 4d^2+d-2:", float((-1 + sp.sqrt(33)) / 8))
print("   equivalencia (d/(1-d) + d^2/(1-d^2) - 2)(1-d^2) = 4d^2+d-2:",
      sp.simplify((d / (1 - d) + d**2 / (1 - d**2) - 2) * (1 - d**2) - (4 * d**2 + d - 2)) == 0)
# periodo impar: ganancia PM/2 en el mercado 1; pérdida futura PM/2 [d/(1-d) + d/(1-d^2)]
odd = sp.simplify((d / (1 - d) + d / (1 - d**2) - 1) * (1 - d**2))
print("   periodo impar: condición (d/(1-d) + d/(1-d^2) - 1)(1-d^2) =", sp.expand(odd), "; raíz positiva:",
      [float(r) for r in sp.solve(odd, d) if r.is_real and r > 0])
print("   mercado que se reúne cada dos periodos, solo: delta >=", 1 / math.sqrt(2))

print("== 7. Disuasión: con probabilidad de detección anual de 0,13-0,17, la multa que disuade es 1/p veces la ganancia")
for pr in (0.13, 0.17):
    print(f"   1/{pr} = {1 / pr:.2f}")
