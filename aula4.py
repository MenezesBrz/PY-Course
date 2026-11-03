#print(1) # int
#print(1.5) # float

#print(type('Isaque'))
#print(type(1))
#print(type(1.5))

#name = input("Digite seu nome:")
#numero1 = int(input("Digite um numero inteiro:"))
#numero2 = int(input("Digite outro numero inteiro:"))
#soma = numero1 + numero2

#print(name, soma, sep=" , ")

def calculadora():

    numero1 = float(input("Digite um número: "))
    numero2 = float(input("Digite outro número: "))
    operacao = input("Qual operação deseja usar: ").strip()

    if operacao == "+":
        print(numero1 + numero2)
    elif operacao == "-":
        print(numero1 - numero2)
    elif operacao == "*":
        print(numero1 * numero2)
    elif operacao == "/":
        if numero2 == 0:
            print("Erro: divisão por zero não é permitida")
            return 
        resultado = numero1 / numero2
    else:
        print("Use operações válidas!")  
        return 

calculadora()          