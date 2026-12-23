# Genera Img/patrones_variedades.tikz: los patrones del modelo de las variedades en el plano (q, n)
# (Anexo III.3, la forma constante). Adaptacion de la figura 5 de SPENCE (1976) a la utilidad
# cuasilineal U = m + E ln Q del anexo, con Q el agregado CES:
#   W(n, q) = E (mu ln n + ln q) - n (F + c q)
# Parametros: sigma = 3 (mu = 3/2), c = 1, F = 10, E = 600.
#   M (mercado y optimo restringido): q* = (sigma-1)F/c = 20, n* = E/(sigma F) = 20
#   O (primer rango):                 q = q* = 20,          n = mu n* = 30
#   S (entrada como instrumento):     q = q*/mu = 13,33,    n = mu n* = 30
# Curvas: beneficio nulo n = E/(F + c q); precio de mercado p = mu c, esto es, n q = E/(mu c);
# curvas de igual excedente que pasan por M (W*) y por S (W^p).
# Uso, desde la carpeta del tema:  python3 Code/patrones_variedades.py && bash Code/generar_figura.sh patrones_variedades
import math, os

E, F, c, sigma = 600.0, 10.0, 1.0, 3.0
mu = sigma / (sigma - 1.0)


def W(n, q):
    return E * (mu * math.log(n) + math.log(q)) - n * (F + c * q)


def wmax_n(n):
    # maximo de W en q con n dado: q = E/(n c)
    return W(n, E / (n * c))


def biseccion(f, a, b, it=200):
    fa = f(a)
    for _ in range(it):
        m = 0.5 * (a + b)
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return 0.5 * (a + b)


def contorno(L, puntos=90):
    # extremos en n: donde el maximo en q de W(n, .) iguala L (a cada lado de n = mu E/(F + ...))
    n_c = (mu - 1.0) * E / F  # n del primer rango, donde W alcanza su maximo global
    n_lo = biseccion(lambda n: wmax_n(n) - L, 1e-3, n_c)
    n_hi = biseccion(lambda n: wmax_n(n) - L, n_c, 1e4)
    izq, der = [], []
    for k in range(puntos + 1):
        t = 0.5 * (1.0 - math.cos(math.pi * k / puntos))
        n = n_lo + t * (n_hi - n_lo)
        qm = E / (n * c)
        g = lambda q: W(n, q) - L
        if g(qm) <= 0:
            izq.append((qm, n)); der.append((qm, n)); continue
        izq.append((biseccion(g, 1e-6, qm), n))
        der.append((biseccion(g, qm, 1e5), n))
    return izq + der[::-1] + [izq[0]]


def coords(pts):
    return " ".join("(%.2f,%.2f)" % (q, n) for q, n in pts)


qs, ns = (sigma - 1.0) * F / c, E / (sigma * F)
no, qp = mu * ns, qs / mu
Wm, Wp = W(ns, qs), W(no, qp)

tikz = r"""%% Los patrones del modelo de las variedades en el plano de la escala y el numero (Anexo III.3).
%%   Generado por Code/patrones_variedades.py (no editar a mano: cambiar el guion y volver a generarlo).
%%   W(n,q) = E (mu ln n + ln q) - n (F + c q), con sigma = 3, mu = 3/2, c = 1, F = 10, E = 600.
%%   M = (20, 20): mercado y optimo restringido; O = (20, 30): primer rango; S = (13,33; 30): entrada como instrumento.
%%   W* = %.1f (curva por M, tangente en M a la de beneficio nulo); W^p = %.1f (curva por S, tangente en S a la del precio).
%% Generar el PDF, desde la carpeta del tema:  bash Code/generar_figura.sh patrones_variedades
\begin{tikzpicture}
\begin{axis}[
  width=11.6cm, height=8.6cm,
  xmin=0, xmax=50, ymin=0, ymax=58,
  xlabel={$q$}, ylabel={$n$},
  axis lines=left,
  xtick={13.333,20}, xticklabels={$q^{\mathrm p}$,$q^{*}=q^{\mathrm o}$},
  ytick={20,30}, yticklabels={$n^{*}=n^{\mathrm r}$,$n^{\mathrm o}=n^{\mathrm p}$},
  tick label style={font=\scriptsize},
  label style={font=\scriptsize},
  every axis x label/.style={at={(current axis.right of origin)}, anchor=west, font=\scriptsize},
  every axis y label/.style={at={(current axis.above origin)}, anchor=south, font=\scriptsize},
  clip=false,
  samples=200,
]
  %% curvas de igual excedente
  \addplot[black!45, thin] coordinates {%s};
  \addplot[black!45, thin] coordinates {%s};
  \node[anchor=west, font=\scriptsize, text=black!60] at (axis cs:%.2f,%.2f) {$W^{*}$};
  \node[anchor=west, font=\scriptsize, text=black!60] at (axis cs:%.2f,%.2f) {$W^{\mathrm p}$};

  %% beneficio nulo: n = E/(F + c q)
  \addplot[black, very thick, domain=0.5:49] {600/(10+x)};
  \node[anchor=west, font=\scriptsize] at (axis cs:49.3,10.17) {$\pi=0$};

  %% precio de mercado: n q = E/(mu c)
  \addplot[black, thick, dashed, domain=7.2:49] {400/x};
  \node[anchor=west, font=\scriptsize] at (axis cs:49.3,7.4) {$p=\mu c$};

  %% guias
  \addplot[gray!70, dotted, thin] coordinates {(20,0) (20,30)};
  \addplot[gray!70, dotted, thin] coordinates {(13.333,0) (13.333,30)};
  \addplot[gray!70, dotted, thin] coordinates {(0,20) (20,20)};
  \addplot[gray!70, dotted, thin] coordinates {(0,30) (20,30)};

  %% puntos
  \fill (axis cs:20,20) circle (1.7pt);
  \node[anchor=north east, font=\scriptsize] at (axis cs:19.6,19.4) {$M$};
  \fill (axis cs:20,30) circle (1.7pt);
  \node[anchor=south west, font=\scriptsize] at (axis cs:20.4,30.3) {$O$};
  \fill (axis cs:13.333,30) circle (1.7pt);
  \node[anchor=south east, font=\scriptsize] at (axis cs:12.9,30.3) {$S$};
\end{axis}
\end{tikzpicture}
"""

cm = contorno(Wm)
cp = contorno(Wp)
# rotulos de las curvas de igual excedente: a la derecha, a media altura de cada una
lab_m = max(cm, key=lambda p: p[0])
lab_p = max(cp, key=lambda p: p[0])
salida = tikz % (Wm, Wp, coords(cm), coords(cp), lab_m[0] + 0.4, lab_m[1], lab_p[0] + 0.4, lab_p[1] - 2.0)
ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Img", "patrones_variedades.tikz")
with open(ruta, "w", encoding="utf-8") as f:
    f.write(salida)
print("Escrito", os.path.normpath(ruta), "| W* = %.2f, W^p = %.2f, W^o = %.2f" % (Wm, Wp, W(no, qs)))
