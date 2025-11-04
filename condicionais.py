MAIOR_IDADE = 18
IDADE_ESPECIAL = 17

idade = int(input("informe sua idade:"))

if idade >= MAIOR_IDADE:
    print("maior de idade, pode tirar cnh.")

elif idade == IDADE_ESPECIAL:
    print("habilitado para aula teorica")

else:
    print("menor de idade, nao pode tirar.")

