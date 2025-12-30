def verificar_palindromo(palavra):
    return palavra == palavra[::-1]

def imprimir_verificacao():
    palavra = input("Digite uma palavra: ")
    palavra_blue_lower = f"\033[94m{palavra}\033[0m".lower() 

    if verificar_palindromo(palavra):
        print(f"A palavra '{palavra_blue_lower}' é um \033[92mpalíndromo\033[0m.")
    else:
        print(f"A palavra '{palavra_blue_lower}' não é um \033[91mpalíndromo\033[0m.")

imprimir_verificacao()
