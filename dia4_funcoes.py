# Definir uma função simples
def saudacao(nome):
    print("Olá,", nome, "! Bem-vindo ao Python.")

# Chamar a função
saudacao("João")
saudacao("Maria")
# Função que soma dois números
def soma(a, b):
    return a + b
resultado = soma(5, 2)
print("Resultado:", resultado)

def calcula_media(nota1, nota2, nota3):
   soma = nota1 + nota2 + nota3 
   media = soma / 3 
   return media 

resultado2 = calcula_media(14, 18, 20)
print = ("Média:", calcula_media)