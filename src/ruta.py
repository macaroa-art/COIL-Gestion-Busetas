class Ruta:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre
        self.paradas = []
        

    def agregar_parada(self, parada):
        self.paradas.append(parada)
        

    def obtener_paradas(self):
        return self.paradas      
