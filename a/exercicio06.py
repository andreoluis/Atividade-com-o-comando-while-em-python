saldo = float(input("Digite o saldo inicial: "))

while saldo > 0:
    saque = float(input("Dite o valor do saque: "))
    saldo -= saque
    print(f"Saldo atual: {saldo:.2f}")

print("Saldo zerado ou negativo. Encerrando.")