# parte 1 - potencia eletrica

print("\nPotencia Eletrica\n")

# pergunta e armazenamento

u = input("Quantos Volts?(Tensão)\n")
i = input("Quantos Ampares?(Corrente)\n")

# transforme em float

u = float(u)
i = float(i)

# calcule

p = i * u

# mostre o resultado

print(f"\nPotencia Eletrica(watts):{p}\n")

# parte 2 - gasto de energia

print("Agora, o gasto de energia!")

# pergunta e armazenamento

horas_ligado = input("Por Quantas Horas o Aparelho Fica Ligado Por Dia?\n")
preco = 1.50
mes = 30

# transforme em float

horas_ligado = float(horas_ligado)
preco = float(preco)
mes = float(mes)

# calcule

consumo = (p / 1000) * horas_ligado * mes
custo = consumo * preco

# mostre o resultado

print(f"\nSeu Gasto de Energia é de: {custo:.2f} Reais Por Mês\n")