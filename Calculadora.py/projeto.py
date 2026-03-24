print ("===  calculadora simples  ===")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
print("/nEscolha a operação:")
print("1. soma")
print("2. Subtração")
print("3. Multiplicação")
print("4. Divisão")
print("0. Sair")

op =int(input("Digite a opção :"))
if op == 1:
    resultado = num1 + num2
    print("O resultado da soma é:", resultado)
elif op == 2:   
    resultado = num1 - num2
    print("O resultado da subtração é:", resultado)
elif op == 3:
    resultado = num1 * num2
    print("o resultado da multiplicaçâo é:", resultado)
elif op == 4 :
    if num2 != 0:
        resultado = num1 / num2
        print("O resultado da divisão é:", resultado)
    else:
        print("Erro: Divisão por zero não é permitida.")
elif op == 0 :
    print("Encerrando a calculadora.")
else:
    print("Opção inválida. Por favor, escolha uma opção válida.") 