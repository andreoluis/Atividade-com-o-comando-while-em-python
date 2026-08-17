palavra = input("Digite uma palavra: ")
vogais = ("aeiouAEIOU")
contador = 0
i = 0

while i < len(palavra):
    if palavra[i] in vogais:
        contador += 1
    i += 1

print(f"Quantidade de vogais: {contador}")