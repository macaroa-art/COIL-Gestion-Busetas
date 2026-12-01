from buseta import Buseta
from ruta import Ruta
from recorrido import Recorrido


def ejecutar_demo():
    ruta_universitaria = Ruta("R01", "Centro - Campus Universitario")

    ruta_universitaria.agregar_parada("Centro")
    ruta_universitaria.agregar_parada("Parque Central")
    ruta_universitaria.agregar_parada("Universidad")

    buseta = Buseta("ABC-123", 20)

    recorrido = Recorrido(buseta, ruta_universitaria)

    print("\n--- Registro de pasajeros ---")
    buseta.registrar_subida(8)
    buseta.registrar_bajada(3)

    print("\n--- Seguimiento del recorrido ---")
    recorrido.actualizar_parada("Parque Central")

    print("\n" + recorrido.consultar_estado())

    print("\n--- Finalización ---")
    recorrido.finalizar_recorrido()


if __name__ == "__main__":
    ejecutar_demo()