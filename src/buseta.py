class Buseta:
    def __init__(self, placa, capacidad_maxima):
        if not isinstance(capacidad_maxima, int) or capacidad_maxima <= 0:
            raise ValueError("La capacidad debe ser un entero positivo.")

        if not placa or not placa.strip():
            raise ValueError("La placa no puede estar vacía.")

        self.placa = placa.strip().upper()
        self.capacidad_maxima = capacidad_maxima
        self.cupos_disponibles = capacidad_maxima
        self.en_servicio = False

    def iniciar_servicio(self):
        self.en_servicio = True
        print(f"Buseta {self.placa} inició el servicio.")

    def registrar_subida(self, cantidad):
        if not self.en_servicio:
            print("La buseta no está en servicio.")
            return False

        if not isinstance(cantidad, int) or cantidad <= 0:
            print("La cantidad debe ser positiva.")
            return False

        if cantidad > self.cupos_disponibles:
            print("No hay suficientes cupos disponibles.")
            return False

        self.cupos_disponibles -= cantidad
        print(f"Subieron {cantidad} pasajeros.")
        return True

    def registrar_bajada(self, cantidad):
        if not self.en_servicio:
            print("La buseta no está en servicio.")
            return False

        if not isinstance(cantidad, int) or cantidad <= 0:
            print("La cantidad debe ser positiva.")
            return False

        pasajeros = self.capacidad_maxima - self.cupos_disponibles

        if cantidad > pasajeros:
            print("No hay tantos pasajeros en la buseta.")
            return False

        self.cupos_disponibles += cantidad
        print(f"Bajaron {cantidad} pasajeros.")
        return True

    def tiene_cupo(self):
        return self.cupos_disponibles > 0