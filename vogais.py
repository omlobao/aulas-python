def conta_vogais(texto):
    # Define o conjunto de vogais sem acentuação (maiúsculas e minúsculas)
    vogais = set("aeiouAEIOU")
    
    # Inicializa o contador de vogais
    contador = 0
    
    # Percorre cada caractere da string e verifica se é uma vogal
    for letra in texto:
        if letra in vogais:
            contador += 1
    
    # Retorna o número total de vogais
    return contador


# Lê a entrada do usuário
texto = input()

# Chama a função e imprime o resultado no formato exigido
print(f"O número de vogais na palavra '{texto}' é: {conta_vogais(texto)}")
