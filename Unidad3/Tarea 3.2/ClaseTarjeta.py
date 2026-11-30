class Tarjeta():

    def __init__(self, titular: str, saldo: int = 0):

        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):

        if cantidad > self.saldo:

            raise ValueError("No tiene suficiente dinero")

        self.saldo = self.saldo - cantidad

    def recibir_ingreso(self, cantidad: float):

        self.saldo = self.saldo + cantidad

class TarjetaCredito(Tarjeta):

    def __init__(self, titular: str, limite_credito, saldo: int = 0, deuda_acumulada: int = 0):

        super().__init__(titular, saldo)
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad: float):

        if((self.deuda_acumulada + cantidad) > self.limite_credito):

            raise ValueError("Limite de credito superado")

        self.deuda_acumulada += cantidad

    def pagar_deudas(self):

        if(self.saldo < self.deuda_acumulada):

            raise ValueError("No tiene suficiente saldo")

        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0

tarjeta1 = TarjetaCredito("David", 5000, 3000, 300)

tarjeta1.pagar(500)
tarjeta1.recibir_ingreso(100)
tarjeta1.pagar_deudas()
print(tarjeta1.saldo)