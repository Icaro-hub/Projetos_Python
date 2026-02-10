def divisao(a, b):
    resultado = a / b
    resultado = 10 / 0
    try:
        #Código que gera uma exceção
        resultado = 10 / 0
        print(resultado)
    except ZeroDivisionError:
        print("ERRO: Divisão por zero")