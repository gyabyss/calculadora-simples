def calculadora():
    while True:
        print("Calculadora simples")
        print()
        print("1. Soma")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("S. Sair")

        operacao = input("Escolha uma operação ou 'S' para sair: ")

        if operacao == 'S' or operacao == 's':
            print("Saindo da calculadora...")
            break

        if operacao not in ['1', '2', '3', '4']:
            print("Operação inválida. Tente novamente.")
            continue

        try:
            num_1 = float(input("Digite o primeiro número: "))
            num_2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Entrada inválida. Digite números válidos.")
            continue

        if operacao == '1':
            resultado = num_1 + num_2
            print("Resultado da soma:", resultado)
        elif operacao == '2':
            resultado = num_1 - num_2
            print("Resultado da subtração:", resultado)
        elif operacao == '3':
            resultado = num_1 * num_2
            print("Resultado da multiplicação:", resultado)
        elif operacao == '4':
            if num_2 == 0:
                print("Erro: Divisão por zero não é permitida.")
                continue
            else:
                resultado = num_1 / num_2
                print("Resultado da divisão:", resultado)


calculadora()
