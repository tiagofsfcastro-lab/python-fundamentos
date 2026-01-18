# Criar uma lista para guardar as notas
notas = []

# Pedir 3 notas ao utilizador
for i in range(5):
    nota = float(input(f"Digite a nota {i+1}: "))
    notas.append(nota)

# Calcular a média
media = sum(notas) / len(notas)

# Mostrar resultado
print("Notas inseridas:", notas)
print("Média final:", media)

# Verificar aprovação
if media >= 9.5:
    print("Aprovado ✅")
else:
    print("Reprovado ❌")
