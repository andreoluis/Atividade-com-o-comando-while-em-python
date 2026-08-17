limite = int(input("Digite um limte: "))
contador = 0
i = 1

while i <= limite:
    if i % 2 == 0:
        contador += 1
    i += 1

print(f"Quantidade de números pares: {contador}")