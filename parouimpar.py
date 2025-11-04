while True:

    numero = int(input("Digite um número: "))

    # % retorna o valor da divisao, se for igual a zero é par, se for contrário é impar.
    if numero % 2 == 0:
        print(f"O número {numero} é par.")
    else:
        print(f"O número {numero} é ímpar.")


    opcao = input("Deseja verificar outro número? (s/n): ").strip().lower()

    if opcao == 'n':
        print("Programa encerrado. Até mais!")
        break
