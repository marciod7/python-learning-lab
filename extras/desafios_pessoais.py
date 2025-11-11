# desafios_pessoais.py
# Autor: Márcio Oliveira
# Desafios extras baseados nos capítulos 1 e 2 do livro Pense em Python

import math

print("=== Desafios Pessoais de Python ===")

# 🔹 Desafio 1: Dobro e triplo de um número
numero = float(input("\nDigite um número: "))
print(f"O dobro de {numero} é {numero * 2}")
print(f"O triplo de {numero} é {numero * 3}")

# 🔹 Desafio 2: Cálculo de desconto
preco = float(input("\nDigite o preço de um produto: R$ "))
desconto = float(input("Digite o desconto (%): "))
valor_final = preco - (preco * desconto / 100)
print(f"Preço com desconto: R$ {valor_final:.2f}")

# 🔹 Desafio 3: Circunferência de um círculo
raio = float(input("\nDigite o raio de um círculo: "))
circunferencia = 2 * math.pi * raio
print(f"A circunferência é: {circunferencia:.2f}")

print("\nDesafios concluídos com sucesso! 🚀")
