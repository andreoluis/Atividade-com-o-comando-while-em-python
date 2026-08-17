soma = 0 
numero = int(input("digite um número(0 para parar):"))

while numero != 0:

 soma += numero
 numero = int(input("digite outro número(0 para parar):"))
print("soma total: ", soma)