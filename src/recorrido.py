class Recorrido:
    def __init__(self, buseta, ruta):
        self.buseta = buseta
        self.ruta = ruta
        self.parada_actual = "Inicio"
        self.activo = True

    def actualizar_parada(self, nueva_parada):
        if nueva_parada in self.ruta.obtener_paradas():
            self.parada_actual = nueva_parada

    def finalizar_recorrido(self):
        self.activo = False

    def consultar_estado(self):
        return (
            f"Buseta: {self.buseta.placa}\n"
            f"Ruta: {self.ruta.nombre}\n"
            f"Parada actual: {self.parada_actual}\n"
            f"Estado: {'Activo' if self.activo else 'Finalizado'}"
        )
