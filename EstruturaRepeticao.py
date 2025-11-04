texto = input("Informe um texto:")
VOGAIS = "AEIOU"


#exemplo utilizando iteravel 
for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end= "")
else:
    print("nao possui vogais")


#exemplo utilizando a funçao bult-in range
for numero in range(0, 51, 5):
    print(numero, end="")