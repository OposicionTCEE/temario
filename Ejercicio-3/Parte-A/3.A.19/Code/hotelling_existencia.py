# Coordenadas de la figura Img/hotelling_existencia.tikz (Anexo II, apartado de HOTELLING, subapartado de los precios con
# coste lineal): la región de posiciones (z_1, z_2), con z_1 <= z_2, en que la etapa de precios con coste lineal tiene
# equilibrio en estrategias puras. Es la Proposición 1 de D'ASPREMONT, GABSZEWICZ y THISSE (1979) en la notación del tema
# (a = z_1, b = 1 - z_2, longitud 1, tarifa t):
#   empresa 1:  (2 + z_1 + z_2)^2 >= 12 (2 + z_1 - 2 z_2)   <=>  z_2 >= 6 sqrt(6 + z_1) - 14 - z_1
#   empresa 2:  (4 - z_1 - z_2)^2 >= 12 (1 + 2 z_1 - z_2)   <=>  z_1 <= 16 - z_2 - 6 sqrt(7 - z_2)
# Las dos fronteras se cortan en (1/4, 3/4). Uso:  python3 Code/hotelling_existencia.py
# Imprime las dos fronteras (21 puntos cada una) en el formato de coordenadas de TikZ y comprueba el corte.
import math

def frontera_1(z1):
    return 6 * math.sqrt(6 + z1) - 14 - z1

def frontera_2(z2):
    return 16 - z2 - 6 * math.sqrt(7 - z2)

f1 = [(i / 20 * 0.25, frontera_1(i / 20 * 0.25)) for i in range(21)]
f2 = [(frontera_2(0.75 + i / 20 * 0.25), 0.75 + i / 20 * 0.25) for i in range(21)]
print('Frontera de la empresa 1:', ' -- '.join('(%.4f,%.4f)' % p for p in f1))
print('Frontera de la empresa 2:', ' -- '.join('(%.4f,%.4f)' % p for p in f2))
print('Corte: frontera_1(1/4) = %.6f; frontera_2(3/4) = %.6f' % (frontera_1(0.25), frontera_2(0.75)))
print('Extremos: z_2 en z_1 = 0: %.4f; z_1 en z_2 = 1: %.4f' % (frontera_1(0), frontera_2(1)))
