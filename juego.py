import random

OPCIONES = {"1": "piedra", "2": "papel", "3": "tijera"}

# Cada jugada vence a la que tiene asociada.
VENCE_A = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}


def decidir_resultado(jugador, computadora):
    if jugador not in VENCE_A or computadora not in VENCE_A:
        raise ValueError("La jugada no es válida.")
    if jugador == computadora:
        return "empate"
    if VENCE_A[jugador] == computadora:
        return "victoria"
    return "derrota"


def pedir_jugada():
    while True:
        print("\nElige tu jugada:")
        for numero, nombre in OPCIONES.items():
            print(f"{numero}. {nombre.capitalize()}")
        print("4. Salir")

        respuesta = input("Opción: ").strip().lower()
        if respuesta in {"4", "salir"}:
            return None
        if respuesta in OPCIONES:
            return OPCIONES[respuesta]
        if respuesta in VENCE_A:
            return respuesta
        print("Elige una opción del 1 al 4.")


def mostrar_marcador(marcador):
    print(
        f"Marcador: {marcador['victoria']} ganadas, "
        f"{marcador['derrota']} perdidas, {marcador['empate']} empatadas"
    )


def main():
    mensajes = {
        "victoria": "¡Ganaste!",
        "derrota": "Ganó la computadora.",
        "empate": "Empate.",
    }
    marcador = {"victoria": 0, "derrota": 0, "empate": 0}
    print("Piedra, papel o tijera")

    while True:
        jugador = pedir_jugada()
        if jugador is None:
            break

        computadora = random.choice(list(VENCE_A))
        resultado = decidir_resultado(jugador, computadora)
        marcador[resultado] += 1

        print(f"\nTú: {jugador} | Computadora: {computadora}")
        print(mensajes[resultado])
        mostrar_marcador(marcador)

    print("\nFin del juego.")
    mostrar_marcador(marcador)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")
