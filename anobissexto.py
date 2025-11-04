# Lê o ano como número inteiro
ano = int(input())

# Verifica se o ano é bissexto
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print("SIM")
else:
    print("NÃO")
