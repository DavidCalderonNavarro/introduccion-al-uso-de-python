class Jarra():

    def __init__(self, capacidad, contenido = 0):

        if capacidad <= 0 or contenido < 0 or capacidad < contenido:

            raise ValueError("Parametro erroneo")

        if contenido > capacidad:

            contenido = capacidad

        self.capacidad = capacidad
        self.contenido = contenido

    def llenar(self):

        self.contenido = self.capacidad

    def vaciar(self):

        self.contenido = 0

    def servir(self, numero):

        if numero > self.contenido:

            raise ValueError("No hay suficiente agua en la jarra")

        self.contenido -= numero

    def llenar_desde(self, otra):

        cantidad = min(self.capacidad - self.contenido, otra.contenido)

        self.contenido += cantidad
        otra.contenido -= cantidad





