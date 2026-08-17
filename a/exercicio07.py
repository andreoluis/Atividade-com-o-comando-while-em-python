while True:
    nota  = float(input("Digite uma nota (0 a 10); "))

    if nota < 0 or nota > 10:
        print("Nota inválida. Encerrando o programa.")
        break

    print(f"Nota registrada: {nota}")