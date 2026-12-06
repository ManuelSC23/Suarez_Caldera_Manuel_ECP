frase = input("Introduce unha frase (FIN para parar): ")

while frase != "FIN":

    lista = [palabra.lower() for palabra in frase.split()]

    match lista:
        case ["ola"]:
            print("Saúdos")
        case ["ver", marca]:
            print(f"Buscando {marca.capitalize()}")
        case _:
            print("Non entendo")

    frase = input("Introduce unha frase (FIN para parar): ")
