"""Datos y figuras del ejemplo de las consolas y el crudo (Anexo I, apartado del método, tema 3.A.19).

Dos pasos, desde la carpeta del tema:

  1) python3 -I Code/metodo_figuras.py extraer <EI-Stats-Review-ALL-data.xlsx> <consolidated_sales_e2603.xlsx>
     Lee los ficheros originales descargados y escribe Code/datos_3A19.xlsx (libro único de datos del tema:
     Léeme, Fuentes, Tratamientos, Datos en formato largo y Cifras_citadas). Las cifras de Sony y las de Nintendo
     posteriores al 31/03/2026 se copian a mano de las páginas oficiales (ver la hoja Fuentes).
       - EI-Stats-Review-ALL-data.xlsx: Energy Institute, Statistical Review of World Energy 2026 (75.ª edición,
         30/06/2026), libro «all data». El EI sirve sus ficheros tras un desafío de Cloudflare; la copia usada es la
         del almacén público de Our World in Data (https://snapshots.owid.io/8c/eed4d558ceeb045fd90c499d2c4d8c),
         cuya suma md5 (8ceed4d558ceeb045fd90c499d2c4d8c) coincide con la que OWID registra para el fichero del EI.
       - consolidated_sales_e2603.xlsx: Nintendo, Consolidated Sales Transition by Region (31/03/2026),
         https://www.nintendo.co.jp/ir/finance/historical_data/xls/consolidated_sales_e2603.xlsx
  2) python3 -I Code/metodo_figuras.py figuras
     Lee Code/datos_3A19.xlsx y escribe Img/metodo_consolas.tikz e Img/metodo_crudo.tikz. Después:
       bash Code/generar_figura.sh metodo_consolas ; bash Code/generar_figura.sh metodo_crudo

Solo usa la biblioteca estándar (en el Mac no hay openpyxl) y main/herramientas/xlsx_simple.py para escribir el libro.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

TEMA = Path(__file__).resolve().parents[1]
sys.path.insert(0, "/Users/marceloortega/TCEE/main/herramientas")
LIBRO = TEMA / "Code" / "datos_3A19.xlsx"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

# ----------------------------------------------------------------------------------------------------------------
# Fuentes y tratamientos (códigos de la hoja Fuentes y de la hoja Tratamientos)
# ----------------------------------------------------------------------------------------------------------------
FUENTES = [
    ("EI2026", "Energy Institute (2026). Statistical Review of World Energy 2026, libro de datos completo (hojas «Oil Production - barrels» y «Oil crude prices since 1861»). Publicado el 30/06/2026.",
     "https://www.energyinst.org/statistical-review/resources-and-data-downloads (copia: https://snapshots.owid.io/8c/eed4d558ceeb045fd90c499d2c4d8c, md5 8ceed4d558ceeb045fd90c499d2c4d8c)", "23/12/2026"),
    ("NIN_HIST", "Nintendo Co., Ltd. Consolidated Sales Transition by Region, as of March 31, 2026 (unidades en decenas de miles; ventas acumuladas y fechas de lanzamiento).",
     "https://www.nintendo.co.jp/ir/en/finance/historical_data/index.html", "23/12/2026"),
    ("NIN_IR", "Nintendo Co., Ltd. Dedicated Video Game Sales Units, as of September 30, 2026.",
     "https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html", "23/12/2026"),
    ("SIE", "Sony Interactive Entertainment. Business Data & Sales: Cumulative Worldwide Hardware Unit Sales (Sell-in) y ventas trimestrales de PS4 y PS5.",
     "https://sonyinteractive.com/en/our-company/business-data-sales/", "23/12/2026"),
    ("SIE_HIST", "Sony Interactive Entertainment. Company History (lanzamiento de PlayStation en 1994 y de PlayStation 2 en 2000).",
     "https://sonyinteractive.com/en/our-company/company-history/", "23/12/2026"),
    ("SCEA2006", "Sony Computer Entertainment America (17/11/2006). PlayStation 3 Launches Next Generation of Entertainment in North America (nota de prensa; lanzamiento en Japón el 11/11/2006).",
     "https://sony.mediaroom.com/2006-11-17-PlayStation-3-Launches-Next-Generation-of-Entertainment-in-North-America", "23/12/2026"),
    ("OPEP2014", "OPEP (27/11/2014). OPEC 166th Meeting concludes (nota de prensa).", "https://www.opec.org/pr-detail/84-27-nov-2014.html", "23/12/2026"),
    ("OPEP2016", "OPEP (10/12/2016). OPEC and non-OPEC Ministerial Meeting (nota de prensa).", "https://www.opec.org/pr-detail/457-10-dec-2016.html", "23/12/2026"),
    ("OPEP2020", "OPEP (12/04/2020). The 10th (Extraordinary) OPEC and non-OPEC Ministerial Meeting concludes (nota de prensa).", "https://www.opec.org/pr-detail/310-12-apr-2020.html", "23/12/2026"),
]
TRATAMIENTOS = [
    ("T0", "Dato tal como lo publica la fuente."),
    ("T1", "Miles de barriles diarios del EI divididos por 1000 (millones de barriles diarios)."),
    ("T2", "Resto de la OPEP = agregado OPEP del EI (miembros a diciembre de 2025, aplicados a toda la serie) menos Arabia Saudí."),
    ("T3", "Unidades en decenas de miles de Nintendo divididas por 100 (millones de unidades)."),
    ("T4", "Cota inferior: la fuente da «más de» la cifra; se dibuja la cifra."),
    ("T5", "En la figura, Sony se desplaza 0,3 años a la izquierda y Nintendo 0,3 a la derecha del año de lanzamiento para que no se solapen las barras de un mismo año (2006)."),
]


# ----------------------------------------------------------------------------------------------------------------
# Lectura mínima de .xlsx
# ----------------------------------------------------------------------------------------------------------------
def _colnum(col):
    n = 0
    for ch in col:
        n = n * 26 + ord(ch) - 64
    return n


def leer_hojas(ruta):
    """Devuelve {nombre de hoja: {fila: {columna: valor}}}."""
    z = zipfile.ZipFile(ruta)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si"):
            ss.append("".join(t.text or "" for t in si.iter(NS + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    destino = {r.get("Id"): r.get("Target") for r in rels}
    rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    out = {}
    for s in wb.find(NS + "sheets"):
        parte = destino[s.get(rid)].lstrip("/")
        parte = parte if parte.startswith("xl/") else "xl/" + parte
        filas = {}
        for row in ET.fromstring(z.read(parte)).iter(NS + "row"):
            f = {}
            for c in row.findall(NS + "c"):
                col = re.match(r"[A-Z]+", c.get("r")).group(0)
                v = c.find(NS + "v")
                if v is None:
                    is_ = c.find(NS + "is")
                    val = "".join(x.text or "" for x in is_.iter(NS + "t")) if is_ is not None else None
                elif c.get("t") == "s":
                    val = ss[int(v.text)]
                else:
                    val = v.text
                f[col] = val
            filas[int(row.get("r"))] = f
        out[s.get("name")] = filas
    return out


# ----------------------------------------------------------------------------------------------------------------
# Paso 1: extraer
# ----------------------------------------------------------------------------------------------------------------
CONSOLAS_SONY = [
    # plataforma, fecha de lanzamiento (y región), año para la figura, millones de unidades, a fecha de, fuente, tratamiento, en venta
    ("PlayStation", "1994 (Japón)", 1994, 102.4, "31/03/2012", "SIE; SIE_HIST", "T0; T4", "no"),
    ("PlayStation 2", "2000 (Japón)", 2000, 160.0, "31/03/2012", "SIE; SIE_HIST", "T0; T4", "no"),
    ("PlayStation 3", "11/11/2006 (Japón)", 2006, 87.4, "31/03/2017", "SIE; SCEA2006", "T0; T4", "no"),
    ("PlayStation 4", "oct.-dic. de 2013 (primeras ventas, trimestre del año fiscal 2013)", 2013, 117.0, "30/06/2022", "SIE", "T0; T4", "no"),
    ("PlayStation 5", "oct.-dic. de 2020 (primeras ventas, trimestre del año fiscal 2020)", 2020, 100.0, "10/11/2026", "SIE", "T0; T4", "sí"),
]
# Nintendo: consolas de sobremesa e híbridas (sin las portátiles Game Boy, DS y 3DS). Las cifras de Switch y Switch 2
# se toman de la página de IR a 30/09/2026, posterior al libro histórico.
NOMBRES_NINTENDO = {
    "Family Computer/NES": "NES", "Super Family Computer/SNES": "SNES", "Nintendo 64": "Nintendo 64",
    "Nintendo GameCube": "GameCube", "Wii": "Wii", "Wii U": "Wii U", "Nintendo Switch": "Switch",
    "Nintendo Switch 2": "Switch 2",
}
NINTENDO_IR_SEP2026 = {"Switch": 157.20, "Switch 2": 26.35, "Wii U": 13.56}


def extraer(ruta_ei, ruta_nin):
    from xlsx_simple import escribir_xlsx
    datos = [("figura", "serie", "entidad", "periodo", "valor", "unidad", "fuente", "tratamiento", "nota")]
    # --- EI: producción por país y precio del crudo
    ei = leer_hojas(ruta_ei)
    prod = ei["Oil Production - barrels"]
    cab = prod[3]
    cols = [c for c, v in cab.items() if c != "A" and v and v.isdigit() and _colnum(c) <= _colnum("BJ")]

    def serie(nombre):
        for fila in prod.values():
            if fila.get("A") and fila["A"].strip() == nombre:
                return {int(cab[c]): float(fila[c]) for c in cols if fila.get(c) not in (None, "", "n/a")}
        raise KeyError(nombre)

    sa, op, ru, us, mundo = (serie(n) for n in ("Saudi Arabia", "OPEC", "Russian Federation", "US", "Total World"))
    for anio in sorted(sa):
        datos.append(("metodo_crudo", "producción", "Arabia Saudí", anio, round(sa[anio] / 1000, 4), "millones de barriles diarios", "EI2026", "T1", "crudo, condensados y LGN"))
        datos.append(("metodo_crudo", "producción", "Resto de la OPEP", anio, round((op[anio] - sa[anio]) / 1000, 4), "millones de barriles diarios", "EI2026", "T1; T2", "miembros a diciembre de 2025"))
        if ru.get(anio, 0) > 0:
            datos.append(("metodo_crudo", "producción", "Rusia", anio, round(ru[anio] / 1000, 4), "millones de barriles diarios", "EI2026", "T1", "Federación de Rusia, desde 1985"))
        datos.append(("texto", "producción", "Estados Unidos", anio, round(us[anio] / 1000, 4), "millones de barriles diarios", "EI2026", "T1", ""))
        datos.append(("texto", "producción", "Mundo", anio, round(mundo[anio] / 1000, 4), "millones de barriles diarios", "EI2026", "T1", ""))
    precios = ei["Oil crude prices since 1861"]
    for fila in precios.values():
        a = fila.get("A")
        if a and a.isdigit() and fila.get("B") and int(a) >= 1965:
            datos.append(("texto", "precio del crudo", "Mundo", int(a), round(float(fila["B"]), 2), "dólares corrientes por barril", "EI2026", "T0", "1945-1983 Arabian Light en Ras Tanura; desde 1984 Brent fechado"))
            datos.append(("metodo_crudo", "precio del crudo", "Mundo", int(a), round(float(fila["C"]), 2), "dólares de 2025 por barril", "EI2026", "T0", "deflactado con el IPC de Estados Unidos por la fuente"))
    # --- Consolas: Nintendo (libro histórico) y Sony (página oficial)
    nin = leer_hojas(ruta_nin)
    lanzamiento, acumulado = {}, {}
    for hoja in nin.values():
        nombre = None
        for k in sorted(hoja):
            fila = hoja[k]
            a = (fila.get("A") or "").strip()
            if a and a not in ("Nintendo Co., Ltd.", "Consolidated Sales Transition by Region"):
                nombre = a
            if nombre not in NOMBRES_NINTENDO:
                continue
            for v in fila.values():
                if v and "released on" in str(v):
                    lanzamiento.setdefault(nombre, str(v).replace("released on", "").strip())
            vals = [v for v in fila.values() if v not in (None, "")]
            # El primer «Total» de cada plataforma es el del hardware (después vienen los de software); su última
            # celda es la venta acumulada, en decenas de miles de unidades.
            if "Total" in vals and nombre not in acumulado:
                acumulado[nombre] = float(vals[-1]) / 100
    for largo, corto in NOMBRES_NINTENDO.items():
        fecha = lanzamiento[largo]
        anio = int(re.search(r"(19|20)\d\d", fecha).group(0))
        if corto in NINTENDO_IR_SEP2026:
            valor, a_fecha, fuente = NINTENDO_IR_SEP2026[corto], "30/09/2026", "NIN_IR; NIN_HIST"
        else:
            valor, a_fecha, fuente = round(acumulado[largo], 2), "31/03/2026", "NIN_HIST"
        en_venta = "sí" if corto in ("Switch", "Switch 2") else "no"
        datos.append(("metodo_consolas", "unidades vendidas acumuladas", "Nintendo: " + corto, anio, valor, "millones de unidades", fuente, "T3; T5", f"lanzamiento {fecha}; a {a_fecha}; en venta: {en_venta}"))
    for plat, fecha, anio, valor, a_fecha, fuente, trat, en_venta in CONSOLAS_SONY:
        datos.append(("metodo_consolas", "unidades vendidas acumuladas", "Sony: " + plat, anio, valor, "millones de unidades", fuente, trat + "; T5", f"lanzamiento {fecha}; a {a_fecha}; en venta: {en_venta}"))
    cifras = [
        ("cifra citada", "valor", "fecha o periodo", "fuente"),
        ("Techo de producción que la OPEP decide mantener", "30,0 millones de barriles diarios (el acordado en diciembre de 2011)", "27/11/2014", "OPEP2014"),
        ("Ajuste de la OPEP desde el 1/01/2017", "1,2 millones de barriles diarios", "10/12/2016", "OPEP2016"),
        ("Ajuste de once productores ajenos a la OPEP, entre ellos Rusia", "558 mil barriles diarios, desde el 1/01/2017, seis meses prorrogables", "10/12/2016", "OPEP2016"),
        ("Ajuste conjunto OPEP y productores ajenos", "9,7 millones de barriles diarios, del 1/05/2020 al 30/06/2020; base octubre de 2018, salvo Arabia Saudí y Rusia, 11,0 millones cada una", "12/04/2020", "OPEP2020"),
        ("Arabia Saudí, producción 1981 y 1985", f"{sa[1981]/1000:.2f} y {sa[1985]/1000:.2f} millones de barriles diarios", "1981, 1985", "EI2026"),
        ("Resto de la OPEP, producción 1981 y 1985", f"{(op[1981]-sa[1981])/1000:.2f} y {(op[1985]-sa[1985])/1000:.2f}", "1981, 1985", "EI2026"),
        ("Estados Unidos, producción 2008 y 2014", f"{us[2008]/1000:.2f} y {us[2014]/1000:.2f}", "2008, 2014", "EI2026"),
    ]
    leeme = [
        ("Libro de datos del tema 3.A.19",),
        ("Contiene los datos de las figuras del ejemplo de las consolas y el crudo (Anexo I, apartado del método) y las cifras citadas en el texto.",),
        ("Hojas: Fuentes (códigos), Tratamientos (códigos), Datos (formato largo; columna figura = figura que usa el dato, o texto si solo se cita) y Cifras_citadas.",),
        ("Se rehace con Code/metodo_figuras.py extraer <EI-Stats-Review-ALL-data.xlsx> <consolidated_sales_e2603.xlsx>; las figuras, con Code/metodo_figuras.py figuras.",),
    ]
    escribir_xlsx(str(LIBRO), [
        ("Léeme", [("Nota",)] + leeme),
        ("Fuentes", [("código", "fuente", "enlace", "consulta")] + FUENTES),
        ("Tratamientos", [("código", "tratamiento")] + TRATAMIENTOS),
        ("Datos", datos),
        ("Cifras_citadas", cifras),
    ])
    print("Escrito", LIBRO, len(datos) - 1, "filas de datos")


# ----------------------------------------------------------------------------------------------------------------
# Paso 2: figuras
# ----------------------------------------------------------------------------------------------------------------
def _datos():
    hoja = leer_hojas(LIBRO)["Datos"]
    filas = [hoja[k] for k in sorted(hoja)]
    cab = filas[0]
    nombres = {c: cab[c] for c in cab}
    return [{nombres[c]: v for c, v in f.items()} for f in filas[1:]]


def figura_crudo(d):
    sel = lambda ent, unidad: sorted((int(float(x["periodo"])), float(x["valor"])) for x in d
                                    if x["figura"] == "metodo_crudo" and x["entidad"] == ent and x["unidad"] == unidad and int(float(x["periodo"])) >= 1970)
    precio = sel("Mundo", "dólares de 2025 por barril")
    sa = sel("Arabia Saudí", "millones de barriles diarios")
    resto = sel("Resto de la OPEP", "millones de barriles diarios")
    ru = sel("Rusia", "millones de barriles diarios")
    coords = lambda s: " ".join(f"({a},{v:.3f})" for a, v in s)
    bandas = [(1984.5, 1986.5, "1985-86"), (2013.5, 2016.5, "2014-16"), (2019.5, 2020.5, "2020")]
    sombras = lambda ymax: "\n".join(f"  \\fill[black!9] (axis cs:{a},0) rectangle (axis cs:{b},{ymax});" for a, b, _ in bandas)
    rotulos = "\n".join(f"  \\node[font=\\scriptsize, anchor=south] at (axis cs:{(a+b)/2},160) {{{t}}};" for a, b, t in bandas)
    txt = f"""% Crudo: precio y producción, 1970-2025 (Anexo I, apartado del método, el ejemplo de las consolas y el crudo).
% Datos: Code/datos_3A19.xlsx (hoja Datos, figura metodo_crudo), del Energy Institute, Statistical Review of World Energy 2026.
%   Arriba, precio del crudo en dólares de 2025 por barril (Arabian Light hasta 1983, Brent desde 1984).
%   Abajo, producción en millones de barriles diarios (crudo, condensados y LGN): Arabia Saudí, resto de la OPEP (miembros a
%   diciembre de 2025) y Rusia (desde 1985). Bandas: 1985-86, 2014-16 y 2020.
% Generado por Code/metodo_figuras.py figuras. PDF:  bash Code/generar_figura.sh metodo_crudo
\\begin{{tikzpicture}}
\\begin{{axis}}[name=precio,
  width=15cm, height=5.2cm, scale only axis=false,
  xmin=1969.5, xmax=2025.5, ymin=0, ymax=175,
  ylabel={{$p_x$}}, ylabel style={{font=\\footnotesize, rotate=-90}},
  xtick={{1970,1975,...,2025}}, xticklabels={{}},
  ytick={{0,50,100,150}},
  tick label style={{font=\\footnotesize}},
  axis lines*=left, clip=false,
]
{sombras(175)}
{rotulos}
  \\addplot[black, thick] coordinates {{{coords(precio)}}};
\\end{{axis}}
\\begin{{axis}}[at={{(precio.south west)}}, anchor=north west, yshift=-0.35cm,
  width=15cm, height=5.6cm,
  xmin=1969.5, xmax=2025.5, ymin=0, ymax=26,
  ylabel={{$q_i$}}, ylabel style={{font=\\footnotesize, rotate=-90}},
  xtick={{1970,1975,...,2025}}, x tick label style={{/pgf/number format/1000 sep={{}}, font=\\footnotesize}},
  ytick={{0,5,10,15,20,25}}, y tick label style={{font=\\footnotesize}},
  axis lines*=left, clip=false,
  legend style={{font=\\footnotesize, draw=none, fill=none, at={{(0.01,0.99)}}, anchor=north west, cells={{anchor=west}}, legend columns=3, /tikz/every even column/.append style={{column sep=0.5cm}}}},
  legend cell align=left,
]
{sombras(26)}
  \\addplot[black, very thick] coordinates {{{coords(sa)}}};
  \\addlegendentry{{Arabia Saudí}}
  \\addplot[black!50, thick] coordinates {{{coords(resto)}}};
  \\addlegendentry{{Resto de la OPEP}}
  \\addplot[black, thick, dashed] coordinates {{{coords(ru)}}};
  \\addlegendentry{{Rusia}}
\\end{{axis}}
\\end{{tikzpicture}}
"""
    (TEMA / "Img" / "metodo_crudo.tikz").write_text(txt, encoding="utf-8")


def figura_consolas(d):
    filas = [x for x in d if x["figura"] == "metodo_consolas"]
    sony = [(int(float(x["periodo"])), float(x["valor"]), x["entidad"].split(": ")[1], "en venta: sí" in x["nota"]) for x in filas if x["entidad"].startswith("Sony")]
    nin = [(int(float(x["periodo"])), float(x["valor"]), x["entidad"].split(": ")[1], "en venta: sí" in x["nota"]) for x in filas if x["entidad"].startswith("Nintendo")]
    # Rótulos que se apartan hacia un lado para no cruzarse con la barra vecina del mismo año o del siguiente.
    ANCLAS = {"PlayStation 3": "south east", "Wii": "south west", "Wii U": "south east", "GameCube": "south west"}
    abrev = {"PlayStation": "PS", "PlayStation 2": "PS2", "PlayStation 3": "PS3", "PlayStation 4": "PS4", "PlayStation 5": "PS5"}
    lineas = []
    for serie, dx, color in ((sony, -0.3, "black"), (nin, 0.3, "black!45")):
        for anio, v, nombre, venta in serie:
            x = anio + dx
            lineas.append(f"  \\draw[{color}, line width=3.2pt] (axis cs:{x:.1f},0) -- (axis cs:{x:.1f},{v:.2f});")
            relleno = "white" if venta else color
            lineas.append(f"  \\fill[{relleno}, draw={color}, line width=0.8pt] (axis cs:{x:.1f},{v:.2f}) circle (2.2pt);")
            ancla = ANCLAS.get(nombre, "south")
            dxr = {"south": 0.0, "south east": 0.25, "south west": -0.25}[ancla]
            lineas.append(f"  \\node[font=\\scriptsize, anchor={ancla}] at (axis cs:{x + dxr:.2f},{v + 4:.2f}) {{{abrev.get(nombre, nombre)}}};")
    txt = """% Consolas de sobremesa: unidades vendidas acumuladas de cada plataforma de Sony y de Nintendo, por año de lanzamiento
% (Anexo I, apartado del método, el ejemplo de las consolas y el crudo). Millones de unidades.
% Datos: Code/datos_3A19.xlsx (hoja Datos, figura metodo_consolas): Sony Interactive Entertainment (Business Data & Sales;
% «más de», a la fecha de cada plataforma) y Nintendo (Consolidated Sales Transition by Region, 31/03/2026, y Dedicated Video
% Game Sales Units, 30/09/2026). Sony se dibuja 0,3 años a la izquierda y Nintendo 0,3 a la derecha del año de lanzamiento.
% Círculo blanco: plataforma aún a la venta. Microsoft no se dibuja (no hay una serie oficial comparable).
% Generado por Code/metodo_figuras.py figuras. PDF:  bash Code/generar_figura.sh metodo_consolas
\\begin{tikzpicture}
\\begin{axis}[
  width=15cm, height=6.4cm,
  xmin=1982, xmax=2027.5, ymin=0, ymax=185,
  xtick={1985,1990,...,2025}, x tick label style={/pgf/number format/1000 sep={}, font=\\footnotesize},
  ytick={0,50,100,150}, y tick label style={font=\\footnotesize},
  axis lines*=left, clip=false,
]
""" + "\n".join(lineas) + """
  % Leyenda, encima del área del gráfico
  \\draw[black, line width=3.2pt] (axis cs:2003.2,192) -- (axis cs:2003.2,202);
  \\node[font=\\footnotesize, anchor=west] at (axis cs:2003.6,197) {Sony};
  \\draw[black!45, line width=3.2pt] (axis cs:2008.2,192) -- (axis cs:2008.2,202);
  \\node[font=\\footnotesize, anchor=west] at (axis cs:2008.6,197) {Nintendo};
  \\fill[white, draw=black, line width=0.8pt] (axis cs:2015.0,197) circle (2.2pt);
  \\node[font=\\footnotesize, anchor=west] at (axis cs:2015.5,197) {a la venta};
\\end{axis}
\\end{tikzpicture}
"""
    (TEMA / "Img" / "metodo_consolas.tikz").write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "extraer":
        extraer(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 2 and sys.argv[1] == "figuras":
        d = _datos()
        figura_crudo(d)
        figura_consolas(d)
        print("Escritos Img/metodo_crudo.tikz e Img/metodo_consolas.tikz")
    else:
        print(__doc__)
