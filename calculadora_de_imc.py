# proposta

print("Calculadora de IMC")

# pergunta e armazenamento

altura_texto = input("Qual é a sua altura? (ex:1.80) \n")
peso_texto = input("Qual é o seu peso? (ex 74.5) \n")

# transforme em float

altura_texto = float(altura_texto)
peso_texto = float(peso_texto)

# calcule o IMC! 

imc = peso_texto / (altura_texto ** 2)

# mostre o resultado

print(f"\n O seu IMC é de {imc:.2f}!\n")