class Tortuga:
    def __init__(self):
        self.posicion_x = 0

    def reiniciar(self):
        self.posicion_x = 0

    def mover_derecha(self, pasos):
        print(" " * self.posicion_x + "-" * pasos + "|")
        self.posicion_x += pasos

    def mover_abajo(self, pasos):
        for _ in range(pasos - 1):
            print(" " * self.posicion_x + "|")
