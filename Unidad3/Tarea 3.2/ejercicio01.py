from ClaseJarra import Jarra

"""
1. Crea dos jarras, ambas vacías y con 500 y 1000 de capacidad.
"""

jarra1 = Jarra(500, 0)
jarra2 = Jarra(1000, 0)

"""
2. Llena ambas jarras.
"""

jarra1.llenar()
jarra2.llenar()

"""
3. Vacía la segunda jarra.
"""

jarra2.vaciar()

"""
4. Sirve 200 de la primera jarra.
"""

jarra1.servir(200)

"""
5. Llena la segunda jarra desde la primera.
"""

jarra2.llenar_desde(jarra1)

"""
6. Muestro el cntenido de las dos jarras
"""

print(jarra1.contenido)
print(jarra2.contenido)