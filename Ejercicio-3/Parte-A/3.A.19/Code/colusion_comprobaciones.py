"""Comprobaciones del Anexo III.3 (estabilidad del cártel) y III.4 (colusión tácita, primera mitad) del tema 3.A.19.

Uso, desde la carpeta del tema:  /usr/bin/python3 Code/colusion_comprobaciones.py
Unidades: beneficios en (a-c)^2/b y cantidades en (a-c)/b salvo que se diga otra cosa (a-c=1, b=1).
"""
import sympy as sp

q, d, n, x, l, k, m, r = sp.symbols('q delta n x lambda k m rho', positive=True)


def titulo(t):
    print('\n' + '=' * 8, t)


# ---------------------------------------------------------------------------
titulo('III.3.1  Cártel dominante con orla (D\'ASPREMONT et al., 1983): D(n,p)=n(1-p), C(q)=q^2/2')


def dajgw(N, K):
    """Precio, beneficio de un miembro y de una empresa de la orla con K miembros de N."""
    N, K = sp.Integer(N), sp.Integer(K)
    p = 2 * N**2 / ((2 * N + K) * (2 * N - K))
    qd = N / (2 * N + K)
    pid = p * qd - qd**2 / 2
    pic = p**2 / 2
    return p, qd, pid, pic


# derivación simbólica del precio y la cuota
P, Q, NN, KK = sp.symbols('P Q N K', positive=True)
# demanda residual del cártel: Q = N(1-P) - (N-K) P  =>  P = (N-Q)/(2N-K)
Pq = (NN - Q) / (2 * NN - KK)
foc = sp.diff(Pq * Q - Q**2 / (2 * KK), Q)
Qs = sp.solve(sp.Eq(foc, 0), Q)[0]
print('Q* =', sp.factor(Qs), '  p* =', sp.factor(sp.simplify(Pq.subs(Q, Qs))))
for N in [4, 5, 6, 8, 10, 20, 50, 100]:
    estables = []
    for K in range(1, N + 1):
        _, _, pid, pic = dajgw(N, K)
        interna = True if K == 1 else dajgw(N, K - 1)[3] <= pid
        externa = True if K == N else dajgw(N, K + 1)[2] <= pic
        if interna and externa:
            estables.append(K)
    print(f'N={N}: cárteles estables {estables}')
N = 10
for K in range(0, 6):
    p, qd, pid, pic = dajgw(N, K) if K > 0 else (sp.Rational(1, 2), None, None, sp.Rational(1, 8))
    print(f'  N=10, K={K}: p={float(p):.4f}', '' if K == 0 else f'pi_d={float(pid):.5f}', f'pi_c={float(pic):.5f}')

# ---------------------------------------------------------------------------
titulo('III.3.2  Cártel que actúa como un solo jugador de COURNOT: estabilidad interna')
for N in range(2, 9):
    est = []
    for K in range(2, N + 1):
        ins = sp.Rational(1, K * (N - K + 2)**2)
        out_si_sale = sp.Rational(1, (N - K + 3)**2)
        if ins >= out_si_sale:
            est.append(K)
    print(f'n={N}: tamaños internamente estables (k>=2): {est}')

titulo('III.3.2  Paradoja de las fusiones: cota del 80 %')
h = sp.expand(4 * n * (n + 10)**2 - 125 * (n + 1)**2)
print('h(n) =', h, ' factorizado:', sp.factor(h))
g = m * (n - m + 2)**2 - (n + 1)**2
print("g'(m) =", sp.factor(sp.diff(g, m)))
peor = (1, None)
for N in range(2, 1001):
    mins = [M for M in range(2, N + 1) if (N + 1)**2 > M * (N - M + 2)**2]
    s = mins[0] / N
    if s < peor[0]:
        peor = (s, (N, mins[0]))
print('menor proporción rentable con n<=1000:', peor, ' (estrictamente rentable)')
print('n=5, m=4:', (5 + 1)**2, 'frente a', 4 * (5 - 4 + 2)**2)
print('m=n-1: (n+1)^2-9(n-1) =', sp.factor(sp.expand((n + 1)**2 - 9 * (n - 1))))

titulo('III.3.3  Formación voluntaria (ilustración): quedarse fuera de un cártel de las demás')
for N in range(2, 9):
    cuota = sp.Rational(1, 4 * N)
    fuera = sp.Rational(1, 9)
    cn = sp.Rational(1, (N + 1)**2)
    cartel_resto = sp.Rational(1, 9 * (N - 1))
    print(f'n={N}: cuota del cártel {float(cuota):.4f}; fuera si las demás siguen {float(fuera):.4f};'
          f' COURNOT {float(cn):.4f}; cada una de las n-1 sin la de fuera {float(cartel_resto):.4f}'
          f' -> a las n-1 les conviene seguir sin ella: {cartel_resto > cn}')

# ---------------------------------------------------------------------------
titulo('III.4.1  BERTRAND con cuotas distintas: delta_i = 1 - s_i')
s = sp.symbols('s', positive=True)
PM = sp.symbols('PM', positive=True)
print(sp.simplify((PM - s * PM) / PM))

titulo('III.4.1  COURNOT lineal con n empresas (gatillo)')
PK = sp.Rational(1, 4) / n
PD = (n + 1)**2 / (16 * n**2)
PCN = 1 / (n + 1)**2
print('PD-PK =', sp.factor(sp.simplify(PD - PK)), '  PD-PCN =', sp.factor(sp.simplify(PD - PCN)))
dc = sp.factor(sp.simplify((PD - PK) / (PD - PCN)))
print('delta crítico =', dc, '  n=2:', dc.subs(n, 2), '  n=3:', dc.subs(n, 3), ' n=5:', dc.subs(n, 5),
      ' n=10:', dc.subs(n, 10))
print('derivada:', sp.factor(sp.diff(dc, n)))
print('1-delta =', sp.factor(1 - dc))
print('signo de [Cournot - Bertrand] * n * (n^2+6n+1):', sp.expand(n * (n + 1)**2 - (n - 1) * (n**2 + 6 * n + 1)))
for N in range(2, 6):
    print(f'  n={N}: COURNOT {float(dc.subs(n, N)):.4f}  BERTRAND {1 - 1 / N:.4f}')

titulo('III.4.1  Colusión parcial: cantidad mínima sostenible q(delta) con gatillo')
PKq = (1 - n * q) * q
PDq = (1 - (n - 1) * q)**2 / 4
cond = sp.expand((PKq - (1 - d) * PDq - d * PCN) * 4 * (n + 1)**2)
print('condición (multiplicada por 4(n+1)^2):', sp.factor(cond))
raices = sp.solve(sp.Eq(cond, 0), q)
qd = [rr for rr in raices if sp.simplify(rr - 1 / (n + 1)) != 0][0]
qd = sp.factor(qd)
print('q(delta) =', qd)
print('  n=2:', sp.factor(qd.subs(n, 2)))
print('  q(0) =', sp.simplify(qd.subs(d, 0)), '  q(delta crit) =', sp.simplify(qd.subs(d, dc)))
gam = sp.factor(sp.simplify(1 / qd - (n + 1)))
print('gamma(delta) =', gam, '  n=2:', sp.factor(gam.subs(n, 2)), '  en delta crit:', sp.simplify(gam.subs(d, dc)))
# derivada respecto de q en q=1/(n+1)
print('d/dq [PK-(1-d)PD-d PCN] en COURNOT:', sp.factor(sp.diff(PKq - (1 - d) * PDq - d * PCN, q).subs(q, 1 / (n + 1))))

# ---------------------------------------------------------------------------
titulo('III.4.2  Producto diferenciado, p_i = a - b q_i - lambda b q_j (a-c=1, b=1)')
# cantidades
qK = 1 / (2 * (1 + l))
PiK = qK * (1 - (1 + l) * qK)
qDev = (1 - l * qK) / 2
PiD = qDev**2
qN = 1 / (2 + l)
PiN = qN**2
print('cantidades: PiK', sp.factor(PiK), ' PiD', sp.factor(PiD), ' PiCN', PiN)
dq = sp.factor(sp.simplify((PiD - PiK) / (PiD - PiN)))
print('  delta crítico (cantidades) =', dq, ' en 0:', dq.subs(l, 0), ' en 1:', dq.subs(l, 1))
print('  derivada:', sp.factor(sp.diff(dq, l)))
# precios: demanda directa q_i = [(1-lambda) - (p_i - c) + lambda (p_j - c)]/(1-lambda^2), con márgenes m_i
mi, mj = sp.symbols('m_i m_j')
qi = ((1 - l) - mi + l * mj) / (1 - l**2)
mK = sp.Rational(1, 2)
PiKp = sp.factor(sp.simplify((mi * qi).subs({mi: mK, mj: mK})))
print('precios: PiK', PiKp)
br = sp.solve(sp.Eq(sp.diff(mi * qi, mi), 0), mi)[0]
mDev = sp.simplify(br.subs(mj, mK))
print('  desviación interior: margen', sp.factor(mDev))
qj_dev = sp.simplify((((1 - l) - mj + l * mi) / (1 - l**2)).subs({mi: mDev, mj: mK}))
print('  demanda de la engañada en la desviación interior:', sp.factor(qj_dev))
umbral = sp.solve(sp.Eq(sp.numer(sp.factor(qj_dev)), 0), l)
print('  la engañada se queda sin compradores si lambda >', umbral)
PiDp_int = sp.factor(sp.simplify((mi * qi).subs({mi: mDev, mj: mK})))
mB = sp.solve(sp.Eq(br.subs(mj, mi), mi), mi)[0]
PiBp = sp.factor(sp.simplify((mi * qi).subs({mi: mB, mj: mB})))
print('  BERTRAND: margen', sp.factor(mB), ' beneficio', PiBp)
dp_int = sp.factor(sp.simplify((PiDp_int - PiKp) / (PiDp_int - PiBp)))
print('  delta crítico (precios, desviación interior) =', dp_int)
# desviación de esquina: margen que deja a la rival sin demanda: (1-lambda) - mK + lambda m = 0
mEsq = sp.solve(sp.Eq((1 - l) - mK + l * mi, 0), mi)[0]
# con q_j = 0 la empresa i atiende la demanda p_i = a - b q_i: q_i = 1 - m_i
PiDp_esq = sp.factor(sp.simplify(mEsq * (1 - mEsq)))
print('  esquina: margen', sp.factor(mEsq), ' beneficio', PiDp_esq)
dp_esq = sp.factor(sp.simplify((PiDp_esq - PiKp) / (PiDp_esq - PiBp)))
print('  delta crítico (precios, esquina) =', dp_esq)
T4 = (2 - l)**2 * (l**2 + l - 1) / ((2 - l)**2 * (l**2 + l - 1) + l**4)
print('  coincide con la fórmula de la T4:', sp.simplify(dp_esq - T4) == 0)
print('  coincide la interior con (2-l)^2/(l^2-8l+8):', sp.simplify(dp_int - (2 - l)**2 / (l**2 - 8 * l + 8)) == 0)
import math
mejor = max(((float(dp_esq.subs(l, t / 10000)), t / 10000) for t in range(int(10000 * (math.sqrt(3) - 1)) + 1, 10000)))
print('  máximo del delta crítico en precios:', mejor)
print('  valor en el umbral sqrt3-1:', float(dp_int.subs(l, sp.sqrt(3) - 1)), float(dp_esq.subs(l, sp.sqrt(3) - 1)))
# comprobar que la esquina es la mejor desviación cuando lambda > sqrt3-1 (comparación numérica)
for t in [0.75, 0.8, 0.9, 0.95]:
    best = max(float((mm * qi).subs({mi: mm, mj: mK, l: t})) if float((((1 - l) - mj + l * mi) / (1 - l**2)).subs({mi: mm, mj: mK, l: t})) >= 0 else float(mm * (1 - mm))
               for mm in [i / 2000 for i in range(1, 1000)])
    print(f'   lambda={t}: mejor desviación por búsqueda {best:.5f}; esquina {float(PiDp_esq.subs(l, t)):.5f}')
# dónde se cortan las dos curvas
corte = sp.nsolve(dq - dp_esq, l, 0.9)
print('  cantidades = precios en lambda =', corte, ' delta =', float(dq.subs(l, corte)))
for t in [0.2, 0.5, 0.7, 0.775, 0.9, 0.99]:
    dpv = dp_int.subs(l, t) if t <= math.sqrt(3) - 1 else dp_esq.subs(l, t)
    print(f'   lambda={t}: cantidades {float(dq.subs(l, t)):.4f}  precios {float(dpv):.4f}')

# ---------------------------------------------------------------------------
titulo('III.4.3  Toma y daca en el dilema del prisionero: T>R>P>S')
T, R, Pp, S = sp.symbols('T R P S', positive=True)
coop = R / (1 - d)
alterna_desvio = (T + d * S) / (1 - d**2)
castigar = (T + d * S) / (1 - d**2)
perdonar = R / (1 - d)
print('no desviarse exige (1+d)R >= T + d S ; castigar exige T + d S >= (1+d) R  -> solo con igualdad, d =',
      sp.solve(sp.Eq((1 + d) * R, T + d * S), d))

titulo('III.4.4  Palo y zanahoria (ABREU, 1986), duopolio de COURNOT lineal')
PK2 = sp.Rational(1, 8)
PDK2 = sp.Rational(9, 64)
PP = (1 - 2 * x) * x
PDP = (1 - x)**2 / 4
c1 = sp.factor(sp.simplify((PDK2 - PK2) / (PK2 - PP)))
c2 = sp.factor(sp.simplify((PDP - PP) / (PK2 - PP)))
print('PK-PP =', sp.factor(PK2 - PP), '  PD(x)-PP =', sp.factor(sp.expand(PDP - PP)))
print('condición del acuerdo: delta >=', c1, ';  del castigo: delta >=', c2)
xs = [s_ for s_ in sp.solve(sp.Eq(c1, c2), x) if s_ > sp.Rational(1, 3)]
print('x* =', xs, '  delta mínimo =', [sp.simplify(c1.subs(x, s_)) for s_ in xs])
print('margen en el castigo con x=5/12:', 1 - 2 * sp.Rational(5, 12), ' beneficio', PP.subs(x, sp.Rational(5, 12)),
      ' frente a COURNOT 1/9 =', sp.Rational(1, 9))
V = PP.subs(x, sp.Rational(5, 12)) + sp.Rational(9, 32) * PK2 / (1 - sp.Rational(9, 32))
print('valor del castigo en delta=9/32 (por periodo x (1-delta)):', sp.simplify(V * (1 - sp.Rational(9, 32))))
print('valor del castigo con gatillo en 9/17, por periodo:', sp.Rational(1, 9))

titulo('III.4.5  Horizonte incierto: rho*delta >= delta crítico')
for nombre, valor in [('BERTRAND n=2', sp.Rational(1, 2)), ('COURNOT n=2', sp.Rational(9, 17)), ('ABREU n=2', sp.Rational(9, 32))]:
    print(f'  {nombre}: hace falta rho > {valor} = {float(valor):.3f} aunque delta -> 1')

titulo('III.4.1  Factorización de la condición con cantidad q (comprobación de la identidad del texto)')
Lq = 4 * (n + 1)**2 * (1 - n * q) * q - (1 - d) * (n + 1)**2 * (1 - (n - 1) * q)**2 - 4 * d
Rq = ((n + 1) * q - 1) * ((n + 1)**2 - d * (n + 3) * (n - 1) - (n + 1) * ((n + 1)**2 - d * (n - 1)**2) * q)
print('diferencia entre los dos lados:', sp.expand(Lq - Rq))
print('derivada de delta^B interior:', sp.factor(sp.diff((2 - l)**2 / (l**2 - 8 * l + 8), l)))
print('corchete de la esquina - [(2-l)^2(l^2+l-1)+l^4]:',
      sp.expand((2 * l - 1) * (1 + l) * (2 - l)**2 - 4 * l**2 * (1 - l) - ((2 - l)**2 * (l**2 + l - 1) + l**4)))
