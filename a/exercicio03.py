senha_correta = "memphisrenova"
tentativas = 0

while tentativas < 3:
    senha = input("Digite a senha: ")
    if senha == senha_correta:
        print("Acesso Liberado!")
        break
    tentativas += 1 
    print(f"Senhaa errada. Tentativas restantes antes da explosão: {3 - tentativas}")

if tentativas == 3:
    print("Acesso Negado.")


