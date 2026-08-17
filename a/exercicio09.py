valor = int(input("Digite o valor a sacar: "))
notas_50 = 0

while valor >= 50:
    valor -= 50
    notas_50 += 1

print(f"Notas de 50: {notas_50}")
print(f"Restante que não da pra sacar em notas de 50: {valor}")
