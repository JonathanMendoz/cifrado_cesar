import string
from langdetect import detect

# 🔹 Alfabeto ampliado: letras + números
ALFABETO = string.ascii_lowercase + string.digits


def algoritmo_descifrado(texto_cifrado, clave_descifrado, direccion):
    """Esta funcion decifra el texto cifrado a partir de una clave y direccion"""

    texto_plano = ''

    for letra in texto_cifrado:
        if letra not in ALFABETO:
            texto_plano += letra
        else:
            indice_letra_cifrada = ALFABETO.index(letra)

            if direccion == "derecha":
                indice_letra_descifrada = (indice_letra_cifrada - clave_descifrado) % len(ALFABETO)
            else:  # izquierda
                indice_letra_descifrada = (indice_letra_cifrada + clave_descifrado) % len(ALFABETO)

            texto_plano += ALFABETO[indice_letra_descifrada]

    return texto_plano


def fuerza_bruta(texto_cifrado):
    """Esta funcion realiza fuerza bruta probando izquierda y derecha"""

    # 🔹 ahora el espacio de claves usa el nuevo alfabeto (36 caracteres)
    espacio_claves = range(len(ALFABETO))

    for clave in espacio_claves:
        for direccion in ["derecha", "izquierda"]:

            texto_plano = algoritmo_descifrado(texto_cifrado, clave, direccion)

            try:
                lenguaje = detect(texto_plano)

                if lenguaje == "es":
                    print("=================================")
                    print("El texto descifrado es:", texto_plano)
                    print("La clave de descifrado es:", clave)
                    print("La direccion es:", direccion)
                    print("=================================")
                    return

            except:
                continue

    print("No se pudo determinar automaticamente el descifrado.")


if __name__ == "__main__":
    texto_cifrado = input("Por favor introduce el texto cifrado: ").lower()
    fuerza_bruta(texto_cifrado)