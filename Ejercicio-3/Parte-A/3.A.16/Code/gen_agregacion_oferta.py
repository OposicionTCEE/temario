#!/usr/bin/env python3
# Genera Img/anx_agregacion_oferta.tikz: tres paneles con la oferta de mercado
# (por empresa, Q/J) cuando hay J empresas heterogeneas con costes en forma de U.
#
# Cada empresa j tiene precio de cierre p_c,j repartido uniformemente en [3, 6]
# y oferta  q_j(p) = 1 + 0,5 (p - p_c,j)  para p >= p_c,j , cero por debajo:
# salta de 0 a 1 en su precio de cierre y crece despues.
#
# Al promediar entre empresas, cada salto vale 1/J y la escalera se afina:
# las no convexidades individuales se diluyen en el agregado (STARR, 1969).
# Limite J -> infinito:  Q/J = (p-3)/3 + (p-3)^2/12   en [3,6] ;  0,5p - 1,25  si p > 6.

PMIN, PMAX = 3.0, 6.2
PANELES = [(2, "(a)"), (5, "(b)"), (40, "(c)")]
ANCHO_PANEL, SEP = 4.3, 0.9          # cm por panel y separacion
QMAX, ALTO = 1.95, 5.0               # Q/J maximo representado y alto en cm


def oferta_media(p, J):
    """Cantidad ofrecida por empresa, Q(p)/J, con J empresas heterogeneas."""
    total = 0.0
    for j in range(1, J + 1):
        pc = 3.0 + 3.0 * (j - 0.5) / J
        if p >= pc:
            total += 1.0 + 0.5 * (p - pc)
    return total / J


def limite(p):
    """Forma limite cuando J tiende a infinito."""
    if p <= 6.0:
        return (p - 3.0) / 3.0 + (p - 3.0) ** 2 / 12.0
    return 0.5 * p - 1.25


def camino(J):
    """Puntos (Q/J, p) del trazo, con los saltos horizontales explicitos."""
    cortes = sorted(3.0 + 3.0 * (j - 0.5) / J for j in range(1, J + 1))
    pts = [(0.0, PMIN)]
    p_ant = PMIN
    for pc in cortes:
        pts.append((oferta_media(pc - 1e-9, J), pc))   # llega por debajo
        pts.append((oferta_media(pc, J), pc))          # salto horizontal
        p_ant = pc
    # tramo final, continuo, hasta PMAX
    n = 12
    for k in range(1, n + 1):
        p = p_ant + (PMAX - p_ant) * k / n
        pts.append((oferta_media(p, J), p))
    return pts


def comprimir(pts, tol=1e-4):
    """Quita puntos intermedios colineales para que el .tikz no sea ilegible."""
    out = [pts[0]]
    for q, p in pts[1:]:
        if abs(q - out[-1][0]) > tol or abs(p - out[-1][1]) > tol:
            out.append((q, p))
    return out


def esc(q, p):
    """Escala a centimetros dentro de un panel."""
    return q / QMAX * ANCHO_PANEL, (p - PMIN) / (PMAX - PMIN) * ALTO


lineas = [
    "% Agregacion de la oferta con empresas heterogeneas: las no convexidades",
    "% individuales (el salto en el precio de cierre) se diluyen al crecer el numero",
    "% de empresas. Eje horizontal: cantidad por empresa, Q/J. Generado por",
    "% Code/gen_agregacion_oferta.py",
    "\\begin{tikzpicture}[>={Stealth[length=2mm]}, font=\\scriptsize,",
    "    curva/.style={line width=1.2pt},",
    "    limite/.style={line width=0.7pt, gray!65, dash pattern=on 2pt off 1.6pt}]",
]

for idx, (J, rotulo) in enumerate(PANELES):
    dx = idx * (ANCHO_PANEL + SEP)
    lineas.append("")
    lineas.append(f"  % ---------- panel {rotulo}: J = {J} ----------")
    lineas.append(f"  \\begin{{scope}}[xshift={dx:.2f}cm]")
    lineas.append(f"    \\draw[->, line width=0.6pt] (0,0) -- ({ANCHO_PANEL + 0.35:.2f},0)"
                  f" node[below=2pt] {{$Q/J$}};")
    lineas.append(f"    \\draw[->, line width=0.6pt] (0,0) -- (0,{ALTO + 0.35:.2f})"
                  f" node[left=2pt] {{$p_x$}};")

    # curva limite
    pl = []
    for k in range(0, 61):
        p = PMIN + (PMAX - PMIN) * k / 60
        pl.append(esc(limite(p), p))
    lineas.append("    \\draw[limite] " +
                  " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pl) + ";")

    # escalera
    pts = comprimir(camino(J))
    ps = [esc(q, p) for q, p in pts]
    lineas.append("    \\draw[curva] " +
                  " -- ".join(f"({a:.3f},{b:.3f})" for a, b in ps) + ";")

    lineas.append(f"    \\node[below=11pt] at ({ANCHO_PANEL/2:.2f},0) "
                  f"{{{rotulo} $J={J}$}};")
    lineas.append("  \\end{scope}")

lineas.append("")
lineas.append("\\end{tikzpicture}")

destino = __file__.rsplit("/Code/", 1)[0] + "/Img/anx_agregacion_oferta.tikz"
with open(destino, "w", encoding="utf8") as f:
    f.write("\n".join(lineas) + "\n")
print("escrito", destino)
