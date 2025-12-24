N1 = int(input("Digite um número:"))
N2 = int(input("Digite outro número:"))
operacao = input("Escolha a operação: (+,-,*,/)")

match operacao:
    case "+": 
        resposta = N1+N2
        print(resposta)
    case "-": 
        resposta = N1-N2
        print(resposta)
    case "*": 
        resposta = N1*N2
        print(resposta)
    case "/": 
        resposta = N1/N2
        print(resposta)

#Calculadora Concluida