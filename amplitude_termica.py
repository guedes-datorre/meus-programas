# proposta

print("\nCalculadora De Amplitude Térmica\n")

# pergunta e armazenamento

temperatura_max = input("Qual a Temperatura Máxima? \n")
temperatura_min = input("Qual a Temperatura Mínima? \n")

# transforme em float

temperatura_max = float(temperatura_max)
temperatura_min = float(temperatura_min)

# calcule a amplitude térmica

amplitude_termica = temperatura_max - temperatura_min

# mostre o resultado

print(f"\nAmplitude Térmica: {amplitude_termica}.\n ")