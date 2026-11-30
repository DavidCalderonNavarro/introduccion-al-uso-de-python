from ClasePunto import Punto
import math

class Segmento():

    def __init__(self, puntoA: Punto = Punto(0,0), puntoB: Punto = Punto(1,1)):

        self.puntoA = puntoA
        self.puntoB = puntoB

    def __str__(self):

        return f"Segmento[{self.puntoA}, {self.puntoB}]"

    def longitud(self):
        return float(math.sqrt(
            (self.puntoB.coordenadaX - self.puntoA.coordenadaX)**2 +
            (self.puntoB.coordenadaY - self.puntoA.coordenadaY)**2
        ))

    def __eq__(self, otro):

        return self.puntoA == otro.puntoA and self.puntoB == otro.puntoB
        