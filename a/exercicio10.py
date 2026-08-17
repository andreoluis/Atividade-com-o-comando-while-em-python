import random 

numero_secreto = random.randint(1, 100)
palpite = 0

while palpite != numero_secreto:
    palpite = int(input("Tente adivinhar o número (1-100): "))

    if palpite < numero_secreto:
        print("Mais alto!")
    elif palpite > numero_secreto:
        print("Mais baixo!")

print("Você acertou!")