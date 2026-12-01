class Ruta:
    def __init__(self, codigo, nombre):
        if not codigo or not codigo.strip():
            raise ValueError("El código no puede estar vacío.")

        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        self.codigo = codigo.strip().upper()
        self.nombre = nombre.strip()
        self.paradas = []

    def agregar_parada(self, parada):
        if not parada or not parada.strip():
            print("La parada no puede estar vacía.")
            return False

        parada = parada.strip()

        if parada.lower() in [p.lower() for p in self.paradas]:
            print("Esta parada ya está registrada.")
            return False

        self.paradas.append(parada)
        print(f"Parada agregada: {parada}")
        return True

    def obtener_paradas(self):
        return self.paradas.copy()