"""Juego sencillo del ahorcado para la consola."""


def jugar():
    nombre = input("¿Cuál es tu nombre? ").strip() or "jugador"
    print(f"Hola, {nombre}. Vamos a jugar al ahorcado.")

    palabra = "venezuela"
    letras_usadas = set()
    vidas = 5

    while vidas > 0:
        visible = "".join(letra if letra in letras_usadas else "*" for letra in palabra)
        print(f"\nPalabra: {visible}")
        if "*" not in visible:
            print("¡Felicidades, has ganado!")
            return

        letra = input("Introduce una letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("Introduce una sola letra.")
            continue
        if letra in letras_usadas:
            print("Ya has probado esa letra.")
            continue

        letras_usadas.add(letra)
        if letra not in palabra:
            vidas -= 1
            print(f"Esa letra no está en la palabra. Te quedan {vidas} vidas.")

    print(f"Has perdido. La palabra era: {palabra}")


if __name__ == "__main__":
    try:
        jugar()
    except EOFError:
        print("\nPartida terminada.")
