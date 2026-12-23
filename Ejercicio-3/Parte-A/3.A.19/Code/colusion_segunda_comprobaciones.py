# Comprobaciones de la segunda mitad del apartado de la colusión tácita (Anexo III) y de las cifras de la figura
# colusion_auges. Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/colusion_segunda_comprobaciones.py
# (el python3 de Homebrew no tiene sympy).
import math
import sympy as sp

print("== 1. Vigilancia imperfecta: modelo de precios de TIROLE (1988, pp. 262-265), a partir de GREEN y PORTER (1984)")
a, d, PM, T = sp.symbols('alpha delta PiM T', positive=True)
Vp, Vm = sp.symbols('Vp Vm')
# V+ = (1-a)(PM/2 + d V+) + a d V- ;  V- = d^T V+
sol = sp.solve([sp.Eq(Vp, (1 - a) * (PM / 2 + d * Vp) + a * d * Vm), sp.Eq(Vm, d**T * Vp)], [Vp, Vm], dict=True)[0]
Vplus = sp.simplify(sol[Vp])
print("V+ =", Vplus)
# Restricción: (1-a)(PM/2 + d V+) + a d V- >= (1-a)(PM + d V-) + a d V-  <=>  d (V+ - V-) >= PM/2
lhs = sp.simplify(d * (sol[Vp] - sol[Vm]) - PM / 2)
cond = sp.simplify(sp.factor(lhs * 2 * (1 - (1 - a) * d - a * d**(T + 1)) / PM))
print("2[1-(1-a)d-a d^(T+1)] [d(V+-V-) - PM/2]/PM =", sp.expand(cond))
print("   debe ser 2(1-a)d + (2a-1) d^(T+1) - 1:", sp.simplify(sp.expand(cond) - (2 * (1 - a) * d + (2 * a - 1) * d**(T + 1) - 1)) == 0)
al, de = 0.2, 0.8
for Tn in range(0, 8):
    g = 2 * (1 - al) * de + (2 * al - 1) * de**(Tn + 1)
    print(f"   alpha={al}, delta={de}, T={Tn}: 2(1-a)d+(2a-1)d^(T+1) = {g:.4f}", "cumple" if g >= 1 else "no cumple")
Tst = math.log((2 * (1 - al) * de - 1) / (1 - 2 * al)) / math.log(de) - 1
print(f"   raíz real de T: {Tst:.3f}; T entero mínimo = 3")
V3 = (1 - al) * 0.5 / (1 - (1 - al) * de - al * de**4)
Vperf = (1 - al) * 0.5 / (1 - de)
print(f"   V+ (T=3) = {V3:.4f} PiM; sin guerras (vigilancia perfecta) = {Vperf:.4f} PiM; pérdida = {1 - V3 / Vperf:.3f}")
print(f"   duración media de la fase de colusión = {1 / al:.1f} periodos; fracción del tiempo en guerra = {3 / (1 / al + 3):.3f}")
print(f"   con T infinito hace falta (1-a) d >= 1/2: con a=0.2, d >= {1 / (2 * (1 - al)):.3f}")

print("== 2. Demanda que fluctúa: ROTEMBERG y SALONER (1986), versión de TIROLE (1988, pp. 248-250)")
PL, PH = sp.symbols('PiL PiH', positive=True)
V = (PL + PH) / (4 * (1 - d))
full = sp.simplify(sp.solve(sp.Eq(PH / 2, d * V), d)[0])
print("   delta_0 (colusión plena en los dos estados) =", full)
# Con delta < delta_0: piH tal que piH/2 = d (PL + piH)/(4(1-d))
piH = sp.symbols('piH', positive=True)
piHsol = sp.solve(sp.Eq(piH / 2, d * (PL + piH) / (4 * (1 - d))), piH)[0]
print("   pi_alto sostenible =", sp.simplify(piHsol), " ( = K PiL con K = d/(2-3d) )")
dn = 0.6
K = dn / (2 - 3 * dn)
print(f"   delta={dn}: K = {K:.3f}; colusión plena en el auge si (abar/a_low)^2 <= K, es decir abar <= {math.sqrt(K):.4f}")
for abar in [1.5, math.sqrt(3), 2.0, 2.5, 3.0]:
    pim = abar / 2
    if abar**2 / 4 <= K * 0.25:
        p = pim
    else:
        p = (abar - math.sqrt(abar**2 - 4 * K * 0.25)) / 2
    print(f"   abar={abar:.4f}: precio de monopolio {pim:.4f}; precio colusivo sostenible {p:.4f}; precio en la recesión 0,5")
print("   el precio del auge baja del de la recesión si abar > (1-d)/(2-3d) =", (1 - dn) / (2 - 3 * dn))

print("== 3. Crecimiento de la demanda (TIROLE, 1988, ejercicio 6.4, p. 250): el factor efectivo es mu*delta")
mu = sp.symbols('mu', positive=True)
PK, PD, Pl = sp.symbols('PK PD Pl', positive=True)
lhs = PK / (1 - mu * d)
rhs = PD + mu * d * Pl / (1 - mu * d)
print("   condición equivalente:", sp.simplify(sp.solve(sp.Eq(lhs, rhs), mu * d)) if False else "PK/(1-mu d) >= PD + mu d Pl/(1-mu d)  <=>  mu d >= (PD-PK)/(PD-Pl)")

print("== 4. Asimetría de costes con precios y producto homogéneo (cálculo propio)")
# Empresa 1 eficiente: delta >= (1-s1)/(1-theta); empresa 2: delta >= 1-s2 = s1
th, s1 = sp.symbols('theta s1', positive=True)
sol_d = sp.solve(sp.Eq((1 - s1) / (1 - th), s1), s1)[0]
print("   s1 que iguala las dos cotas:", sp.simplify(sol_d), " -> delta crítico =", sp.simplify(sol_d))
ac, c1, c2, p = 1.0, 0.0, 0.2, 0.5
thn = (c2 - c1) * (ac - c2) / ((p - c1) * (ac - p))
print(f"   ejemplo a=1, b=1, c1=0, c2=0,2, p=0,5: theta = {thn:.3f}; delta crítico = 1/(2-theta) = {1 / (2 - thn):.4f}")
dd = 0.8
print(f"   con delta=0,8: s1 entre {1 - dd * (1 - thn):.3f} y {dd:.3f}")

print("== 5. Capacidades (en la línea de COMPTE, JENNY y REY, 2002; cálculo propio)")
def delta_crit(ks):
    k = sum(ks)
    res = []
    for ki in ks:
        m = max(0.0, 1 - (k - ki))
        # ki/k >= (1-d) ki + d m  ->  d >= (ki - ki/k)/(ki - m)
        res.append((ki - ki / k) / (ki - m))
    return res
for ks in [(0.5, 0.5, 0.5), (0.8, 0.35, 0.35), (0.4, 0.4, 0.4), (1.0, 1.0, 1.0)]:
    r = delta_crit(ks)
    print(f"   capacidades {ks}: suma {sum(ks):.2f}; factores críticos {[round(x, 4) for x in r]}; max = {max(r):.4f}")
    k = sum(ks)
    print(f"      fórmula max(1-1/k, k_i/k): {[round(max(1 - 1 / k, ki / k), 4) for ki in ks]}")

print("== 6. Contacto en varios mercados (TIROLE, 1988, p. 251)")
dm = sp.symbols('dm', positive=True)
cond = sp.Eq(2, dm / (1 - dm) + dm**2 / (1 - dm**2))
print("   raíces de 4d^2+d-2:", sp.solve(4 * dm**2 + dm - 2, dm), "->", float((-1 + sp.sqrt(33)) / 8))
print("   comprobación de la equivalencia:", sp.simplify((dm / (1 - dm) + dm**2 / (1 - dm**2) - 2) * (1 - dm**2) - (4 * dm**2 + dm - 2)))
print("   mercado que se reúne cada dos periodos, solo: delta^2 >= 1/2 -> delta >=", 1 / math.sqrt(2))
ga, gb, la, lb = sp.symbols('g_A g_B l_A l_B', positive=True)
print("   factor conjunto (mediante) =", sp.simplify((ga + gb) / (ga + gb + la + lb)))
