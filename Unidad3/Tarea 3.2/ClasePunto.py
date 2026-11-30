class Punto():

    def __init__(self, coordenadaX: int = 0, coordenadaY: int = 0):

        if coordenadaX < -100 or coordenadaX > 100:

            raise ValueError("La coordenada X esta mal")

        elif coordenadaY < -100 or coordenadaY > 100:

            raise ValueError("La coordenada Y esta mal")
        
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __str__(self):

        return f"Punto({self.coordenadaX}, {self.coordenadaY})"

    def __eq__(self, otro):

        return self.coordenadaX == otro.coordenadaX and self.coordenadaY == otro.coordenadaY

    