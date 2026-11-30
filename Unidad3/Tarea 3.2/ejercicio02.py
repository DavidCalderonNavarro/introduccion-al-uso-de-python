from ClasePunto import Punto
from ClaseSegmento import Segmento

"""
1. Crea los puntos (3,4) y (3,-3).
"""

punto1 = Punto(3,4)
punto2 = Punto(3, -3)

"""
2. Crea un segmento que una ambos puntos.
"""

segmento1 = Segmento(punto1, punto2)

"""
3. Calcula la longitud del segmento.
"""

print(segmento1.longitud())