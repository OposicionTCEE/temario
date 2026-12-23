# Comprobaciones del Anexo II.7 (la entrada y la exclusión) y II.8 (el oligopsonio) del 3.A.19.
# Ejecutar desde la carpeta del tema:  /usr/bin/python3 Code/entrada_comprobaciones.py
# (el python3 de Homebrew no trae sympy). Imprime cada resultado y las coordenadas de las figuras
# dixit_compromiso, dixit_capacidad y precio_limite_senal.
import sympy as sp

a, b, c, F, ck, k1, q1, q2, x = sp.symbols('a b c F c_k k_1 q_1 q_2 x', positive=True)
xC = (a - c) / b
xM = xC / 2

print("=== II.7.1 Precio límite con el postulado de SYLOS")
# Demanda residual del entrante con producción del instalado x_L; coste marginal c y coste fijo F.
xL = sp.symbols('x_L', positive=True)
q2opt = sp.solve(sp.diff((a - b * (xL + q2) - c) * q2, q2), q2)[0]
benef2 = sp.simplify((a - b * (xL + q2opt) - c) * q2opt)
print("beneficio máximo del entrante (bruto):", sp.factor(benef2))
xLsol = sp.solve(sp.Eq(benef2, F), xL)
print("producción límite (raíces):", xLsol)
xLim = (a - c - 2 * sp.sqrt(b * F)) / b
print("comprobación x_L = x^C - 2 sqrt(F/b):", sp.simplify(xLim - (xC - 2 * sp.sqrt(F / b))))
pL = sp.simplify(a - b * xLim)
print("precio límite:", pL)
# Escala mínima qbar sin coste fijo: entrada no rentable si P(x_L + qbar) <= c
qbar = sp.symbols('qbar', positive=True)
pLm = sp.simplify(a - b * (xC - qbar))
print("precio límite con escala mínima:", pLm, "; prima relativa:", sp.simplify((pLm - c) / c))
epsC = c / (b * xC)  # elasticidad de la demanda lineal en x^C: p/(b x)
print("MODIGLIANI (qbar/x^C)/|eps|:", sp.simplify((qbar / xC) / epsC), "== b qbar / c")
print("bloqueo con el postulado: x^M >= x_L <=> sqrt(bF) >= (a-c)/4:",
      sp.simplify(sp.solve(sp.Eq(xM, xLim), F)[0]))
print("entrada con la respuesta de COURNOT: beneficio del entrante (a-c)^2/(9b):",
      sp.simplify(b * (xC / 3) ** 2))

print("\n=== II.7.2 Modelo de DIXIT (1980). Coste total c (variable c - c_k + capacidad c_k)")
R2 = (a - c - b * q1) / (2 * b)              # entrante: coste c en todo
R1 = (a - c - b * q2) / (2 * b)              # instalada más allá de la capacidad
R1t = (a - c + ck - b * q2) / (2 * b)        # instalada dentro de la capacidad (coste c - c_k)
T = sp.solve([sp.Eq(q1, R1), sp.Eq(q2, R2)], [q1, q2])
V = sp.solve([sp.Eq(q1, R1t), sp.Eq(q2, R2)], [q1, q2])
print("T:", sp.simplify(T[q1]), sp.simplify(T[q2]))
print("V:", sp.factor(V[q1]), sp.factor(V[q2]))
print("q_1^V - x^C/3 =", sp.simplify(V[q1] - xC / 3), "; q_2^V =", sp.simplify(V[q2] - (a - c - ck) / (3 * b)))
# Beneficio de la instalada sobre el tramo vertical (produce k_1, ha pagado c_k k_1, coste variable c - c_k)
Pia = sp.expand((a - b * (k1 + R2.subs(q1, k1)) - (c - ck)) * k1 - ck * k1)
print("beneficio acomodando, tramo TV:", sp.factor(Pia), "== (a-c-b k1) k1/2 ?",
      sp.simplify(Pia - (a - c - b * k1) * k1 / 2))
kS = sp.solve(sp.diff(Pia, k1), k1)[0]
print("capacidad de STACKELBERG:", kS, "; beneficio:", sp.factor(Pia.subs(k1, kS)))
print("x^M <= q_1^V <=> c_k >= (a-c)/4:", sp.solve(sp.Eq(xM, V[q1]), ck))
# Disuasión
benefE = sp.expand(b * R2.subs(q1, k1) ** 2)
kb = (a - c - 2 * sp.sqrt(b * F)) / b
print("beneficio del entrante en k^b - F:", sp.simplify(benefE.subs(k1, kb) - F))
print("creíble k^b <= q_1^V <=> F >= b (q_2^V)^2:",
      sp.simplify((b * V[q2] ** 2)), "; k^b en ese F:", sp.simplify(kb.subs(F, b * V[q2] ** 2) - V[q1]))
Pim = sp.expand((a - b * k1 - (c - ck)) * k1 - ck * k1)
print("beneficio sin entrada:", sp.factor(Pim))
print("produce toda la capacidad: q_1^V < (a-c+c_k)/(2b) <=> c_k < a-c:",
      sp.factor(V[q1] - (a - c + ck) / (2 * b)))
kbar = sp.solve(sp.Eq(Pim, (a - c) ** 2 / (8 * b)), k1)
print("k barra (raíces):", [sp.simplify(r) for r in kbar])
y = sp.symbols('y', positive=True)
print("umbral de disuasión en F: y(1-y)=1/8 con y=2sqrt(bF)/(a-c):", sp.solve(sp.Eq(y * (1 - y), sp.Rational(1, 8)), y))
Fd = (3 - 2 * sp.sqrt(2)) * (a - c) ** 2 / (32 * b)
print("comprobación: kb(Fd) - kbar =", sp.simplify(kb.subs(F, Fd) - (2 + sp.sqrt(2)) * xC / 4))
print("F de bloqueo (a-c)^2/(16b): kb - x^M =", sp.simplify(kb.subs(F, (a - c) ** 2 / (16 * b)) - xM))
print("toda la zona disuadida creíble: kbar <= q_1^V <=> c_k >=", sp.nsimplify(sp.solve(sp.Eq((2 + sp.sqrt(2)) * xC / 4, V[q1]), ck)[0]),
      "=", sp.N(sp.solve(sp.Eq((2 + sp.sqrt(2)) * (1) / 4, V[q1].subs({a: 1, c: 0, b: 1})), ck)[0]), "(a-c)")
print("umbral numérico de F (a-c=1,b=1):", sp.N(Fd.subs({a: 1, c: 0, b: 1})), sp.N(sp.Rational(1, 16)))

print("\n--- coordenadas dixit_compromiso: a-c = 1, b = 1, c_k = 1/2, k_1 = 0,42")
num = {a: 1, c: 0, b: 1, ck: sp.Rational(1, 2)}
print("T =", T[q1].subs(num), T[q2].subs(num), " V =", V[q1].subs(num), V[q2].subs(num))
kk = sp.Rational(42, 100)
print("R1t(q2)=k1 en q2 =", sp.solve(sp.Eq(R1t.subs(num), kk), q2), "; R1(q2)=k1 en q2 =", sp.solve(sp.Eq(R1.subs(num), kk), q2))
print("E = (k1, R2(k1)) =", kk, R2.subs(num).subs(q1, kk))

print("\n--- coordenadas dixit_capacidad: a-c = 1, b = 1, c_k = 1/2 (q_1^V = 2/3), k^b = 0,62")
kbn = sp.Rational(62, 100)
print("F de ese k^b:", sp.N(((1 - kbn) / 2) ** 2), "; beneficio disuadiendo:", sp.N((1 - kbn) * kbn),
      "; acomodando:", sp.Rational(1, 8), "; kbar:", sp.N((2 + sp.sqrt(2)) / 4))

print("\n=== II.7.3 Precio límite como señal (MILGROM y ROBERTS, 1982a), demanda lineal x(p) = (a-p)/b")
p, cc = sp.symbols('p c_theta', positive=True)
Pim1 = (p - cc) * (a - p) / b
pM = (a + cc) / 2
print("pérdida respecto del monopolio:", sp.factor(sp.simplify(Pim1.subs(p, pM) - Pim1)), "== (p - pM)^2 / b")
print("cruce único: d/dc de la pérdida =", sp.simplify(sp.diff(Pim1.subs(p, pM) - Pim1, cc)), "(>0 si p < p^M)")
# Valores de la figura (ilustrativos): p^M(c_bajo) = 0,55, p^M(c_alto) = 0,65, b = 1, delta G_alto = 0,04, delta G_bajo = 0,07
import math
pl, ph, gh, gl = 0.55, 0.65, 0.04, 0.07
pt = ph - math.sqrt(gh)
pb = pl - math.sqrt(gl)
print("precio separador de menor coste:", pt, "; límite inferior del intervalo:", pb)
# Con COURNOT tras la entrada: G(c1) = (a-c1)^2/(4b) - (a-2c1+c2)^2/(9b)
c1, c2 = sp.symbols('c_1 c_2', positive=True)
G = (a - c1) ** 2 / (4 * b) - (a - 2 * c1 + c2) ** 2 / (9 * b)
print("dG/dc1 =", sp.factor(sp.diff(G, c1)), " (negativa si a + 7c_1 > 8c_2)")

print("\n=== II.7.5 Costes de las rivales, COURNOT con n empresas")
n = sp.symbols('n', positive=True, integer=True)
dc1, dc = sp.symbols('dc_1 dc', positive=True)
# q_1 = [a - n c_1 + sum_{j!=1} c_j] / ((n+1) b), Pi_1 = b q_1^2
q1n = (a - n * c1 + (n - 1) * c2) / ((n + 1) * b)
dq1 = sp.diff(q1n, c1) * dc1 + sp.diff(q1n, c2) * dc
print("dq_1 =", sp.factor(dq1), "-> rentable si (n-1) dc > n dc_1")
q1d = (a - 2 * c1 + c2) / (3 * b)
print("duopolio: dq_1 =", sp.factor(sp.diff(q1d, c1) * dc1 + sp.diff(q1d, c2) * dc), "-> dc > 2 dc_1")

print("\n=== II.7.6 Ocupación preventiva (EATON y LIPSEY, 1979; TIROLE, 1988, pp. 347-349)")
r, f, Pd, tau, Tt = sp.symbols('r f Pi_d tau T', positive=True)
s_ = sp.symbols('s', positive=True)
L2 = sp.integrate(Pd * sp.exp(-r * s_), (s_, tau, Tt)) + sp.integrate(2 * Pd * sp.exp(-r * s_), (s_, Tt, sp.oo)) - f * sp.exp(-r * tau)
sol = sp.solve(sp.Eq(sp.simplify(L2), 0), tau)
print("fecha de indiferencia del entrante T_2:", [sp.simplify(z) for z in sol])
print("T - T_2 =", sp.simplify(Tt - sol[0]), "== (1/r) ln(Pi_d/(r f - Pi_d))")

print("\n=== II.8 Oligopsonio de COURNOT")
Z, zi, w0, h, IP, eps, N = sp.symbols('Z z_i w_0 h IPMg varepsilon_S N', positive=True)
z = sp.symbols('z', positive=True)
foc = IP - (w0 + h * N * z) - h * z  # simétrico: Z = N z
zs = sp.solve(foc, z)[0]
ws = sp.simplify(w0 + h * N * zs)
print("z* =", zs, "; w* =", ws, "; IPMg - w* =", sp.factor(IP - ws))
print("markdown (IPMg-w)/w = s/eps:", sp.simplify((IP - ws) / ws - (1 / N) * (h * N * zs) / ws))
s = sp.symbols('s_i', positive=True)
print("cuña normalizada sobre IPMg con w(1 + s/eps): ", sp.simplify((s / eps) / (1 + s / eps)), "== s/(eps+s)")
