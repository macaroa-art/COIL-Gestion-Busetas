class Recorrido:
    def __init__(self, buseta, ruta):
        self.buseta = buseta
        self.ruta = ruta
        self.parada_actual = (
            ruta.paradas[0] if ruta.paradas else "Sin parada inicial"
        )
        self.activo = True

        self.buseta.iniciar_servicio()

    def actualizar_parada(self, nueva_parada):
        if not self.activo:
            print("El recorrido ya finalizó.")
            return False

        if nueva_parada not in self.ruta.obtener_paradas():
            print("La parada no pertenece a esta ruta.")
            return False

        self.parada_actual = nueva_parada
        print(f"La buseta llegó a: {self.parada_actual}")
        return True

    def consultar_estado(self):
        estado = "En recorrido" if self.activo else "Finalizado"

        return (
            f"\nEstado: {estado}"
            f"\nBuseta: {self.buseta.placa}"
            f"\nRuta: {self.ruta.nombre}"
            f"\nParada actual: {self.parada_actual}"
            f"\nCupos disponibles: {self.buseta.cupos_disponibles}/"
            f"{self.buseta.capacidad_maxima}"
        )

    def finalizar_recorrido(self):
        if not self.activo:
            print("El recorrido ya estaba finalizado.")
            return False

        self.activo = False
        self.buseta.en_servicio = False

        print("El recorrido ha finalizado.")
        return True