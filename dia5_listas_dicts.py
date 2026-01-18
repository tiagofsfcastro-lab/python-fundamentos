# Lista de números

# Adicionar um número à lista

# Dicionário com informações de uma pessoa

# Atualizar informação

numeros = [14, 17, 18, 19, 20]
print("Primeiro número:", numeros[0])
print("Último número:", numeros[-1])

numeros.append(10)
print("Lista atualizada:", numeros)

pessoa1 = {
    "nome": "Tiago",
    "idade": 17,
    "cidade": "Porto"
}

pessoa2 = {
    "nome": "Mariana",
    "idade": 12,
    "cidade": "Porto"
}

pessoa3 = {
    "nome": "Susana",
    "idade": 50,
    "cidade": "Porto"
}

print("Nome:", pessoa1["nome"])
print("Idade:", pessoa1["idade"])
print("cidade:", pessoa1["cidade"])

print("Nome:", pessoa2["nome"])
print("Idade:", pessoa2["idade"])
print("Cidade:", pessoa2["cidade"])

print("Nome:", pessoa3["nome"])
print("Idade:", pessoa3["idade"])
print("Cidade:", pessoa3["cidade"])

pessoa2["idade"] = 11
print("Idade Mariana atualizada:", pessoa2["idade"])