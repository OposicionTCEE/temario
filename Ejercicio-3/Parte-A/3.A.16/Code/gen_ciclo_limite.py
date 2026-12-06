#!/usr/bin/env python3
# Genera Img/anx_ciclo_limite.tikz: telarana con oferta no lineal.
#
# Demanda inversa:  P^d(x) = 10 - 0,75 x            (pendiente constante -0,75)
# Oferta inversa:   P^s(x) = 6 + 0,30 u + 0,06 u^3  con u = x - x*,  x* = 16/3
#
# Cerca del equilibrio la oferta es mas tendida que la demanda (0,30 < 0,75),
# de modo que la trayectoria diverge; lejos, el termino cubico la vuelve mas
# inclinada y la divergencia se detiene. El resultado es un ciclo limite.

from bisect import bisect_left

XEQ = 16.0 / 3.0
PEQ = 6.0
PASOS = 7            # pares (precio, cantidad) que se dibujan
X0 = 5.0             # cantidad comprometida el primer periodo


def demanda(x):
    return 10.0 - 0.75 * x


def oferta(x):
    u = x - XEQ
    return PEQ + 0.30 * u + 0.06 * u ** 3


def oferta_inversa(p):
    """Cantidad que se produce cuando se espera el precio p (busqueda binaria)."""
    lo, hi = 0.2, 10.4
    for _ in range(80):
        mid = (lo + hi) / 2
        if oferta(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# --- trayectoria: vertical a la demanda, horizontal a la oferta ---
pts, x = [], X0
for _ in range(PASOS):
    p = demanda(x)
    pts.append((x, p))          # sube hasta la demanda: ahi se forma el precio
    x = oferta_inversa(p)
    pts.append((x, p))          # avanza hasta la oferta: cantidad del periodo siguiente

lineas = [
    "% Telarana con oferta no lineal: la divergencia queda acotada y la trayectoria",
    "% converge a un ciclo limite. Generado por Code/gen_ciclo_limite.py",
    "% P^d(x) = 10 - 0,75x ; P^s(x) = 6 + 0,30u + 0,06u^3 con u = x - 16/3.",
    "\\begin{tikzpicture}[x=0.74cm, y=0.74cm, >={Stealth[length=2mm]}, font=\\scriptsize,",
    "    punto/.style={circle, fill=black, inner sep=1.0pt},",
    "    curva/.style={line width=0.95pt, gray!55},",
    "    tela/.style={line width=0.85pt, ->}]",
    "",
    "  \\draw[->, line width=0.6pt] (0,0) -- (10.9,0) node[below=2pt] {$x$};",
    "  \\draw[->, line width=0.6pt] (0,0) -- (0,10.6) node[left=2pt] {$p_x$};",
    "",
]

# curvas
dem = [(x / 10.0 * 10.4 + 0.0, demanda(x / 10.0 * 10.4)) for x in range(0, 11)]
lineas.append("  \\draw[curva] (0,10) -- (10.4,{:.3f});".format(demanda(10.4)))
ofe = []
for k in range(0, 61):
    xx = 0.6 + (10.2 - 0.6) * k / 60
    ofe.append((xx, oferta(xx)))
ofe = [(a, b) for a, b in ofe if 0.1 <= b <= 10.4]
lineas.append("  \\draw[curva] plot coordinates {" +
              " ".join("({:.3f},{:.3f})".format(a, b) for a, b in ofe) + "};")
lineas.append("  \\node[right=1pt] at (10.4,{:.3f}) {{$P^{{d}}$}};".format(demanda(10.4)))
lineas.append("  \\node[above=1pt] at ({:.3f},{:.3f}) {{$P^{{s}}$}};".format(*ofe[-1]))
lineas.append("")

# trayectoria
lineas.append("  \\draw[tela] " +
              " -- ".join("({:.3f},{:.3f})".format(a, b) for a, b in pts) + ";")
lineas.append("")
lineas.append("  \\node[punto] at ({:.3f},{:.3f}) {{}};".format(XEQ, PEQ))
lineas.append("  \\node[below right=1pt and 2pt] at ({:.3f},{:.3f}) {{$E$}};".format(XEQ, PEQ))
lineas.append("")
lineas.append("\\end{tikzpicture}")

destino = __file__.rsplit("/Code/", 1)[0] + "/Img/anx_ciclo_limite.tikz"
with open(destino, "w", encoding="utf8") as f:
    f.write("\n".join(lineas) + "\n")
print("escrito", destino)
