# Lista 04 - Programação em Python
# Conteúdo: Funções

# 1 - Multiplicação de dois números
def multiplicar(a, b):
    return a * b


# 2 - Raiz de ordem x
def calcular_raiz(n, x):
    return n ** (1 / x)


# 3 - Área do quadrado
def area_quadrado(base):
    return base ** 2


# 4 - Número perfeito
def numero_perfeito(num):
    soma = 0

    for i in range(1, num):
        if num % i == 0:
            soma += i

    return soma == num


# 5 - Verificar palíndromo
def verificar_palindromo(texto):
    texto = texto.lower()
    return texto == texto[::-1]


# 6 - Contar divisíveis por 5
def contar_divisiveis_por_5(n):
    contador = 0

    for i in range(1, n + 1):
        if i % 5 == 0:
            contador += 1

    return contador


# 7 - Contar dígitos sem usar string
def contar_digitos(numero):

    if numero == 0:
        return 1

    numero = abs(numero)
    contador = 0

    while numero > 0:
        numero = numero // 10
        contador += 1

    return contador


# MENU PRINCIPAL
opcao = -1

while opcao != 0:

    print("\n===== LISTA 04 - FUNÇÕES =====")
    print("1 - Multiplicar dois números")
    print("2 - Calcular raiz")
    print("3 - Área do quadrado")
    print("4 - Verificar número perfeito")
    print("5 - Verificar palíndromo")
    print("6 - Contar divisíveis por 5")
    print("7 - Contar dígitos")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    # 1
    if opcao == 1:
        a = float(input("Digite o primeiro valor: "))
        b = float(input("Digite o segundo valor: "))
        print("Resultado =", multiplicar(a, b))

    # 2
    elif opcao == 2:
        n = float(input("Digite o radicando: "))
        x = float(input("Digite a ordem da raiz: "))
        print("Resultado =", calcular_raiz(n, x))

    # 3
    elif opcao == 3:
        base = float(input("Digite a base do quadrado: "))
        print("Área =", area_quadrado(base))

    # 4
    elif opcao == 4:
        num = int(input("Digite um número inteiro: "))

        if numero_perfeito(num):
            print("É um número perfeito.")
        else:
            print("Não é um número perfeito.")

    # 5
    elif opcao == 5:
        texto = input("Digite uma palavra: ")

        if verificar_palindromo(texto):
            print("É um palíndromo.")
        else:
            print("Não é um palíndromo.")

    # 6
    elif opcao == 6:
        n = int(input("Digite um número: "))
        print("Quantidade =", contar_divisiveis_por_5(n))

    # 7
    elif opcao == 7:
        numero = int(input("Digite um número inteiro: "))
        print("Quantidade de dígitos =", contar_digitos(numero))

    elif opcao == 0:
        print("Programa encerrado.")

    else:
        print("Opção inválida!")