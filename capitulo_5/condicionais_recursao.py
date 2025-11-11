"""
Exercícios baseados no Capítulo 5 — Condicionais e Recursão
Livro: Pense em Python (Allen B. Downey)
"""

def verificar_paridade(numero):
    """Verifica se o número é par ou ímpar."""
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

def calcular_fatorial(n):
    """Calcula o fatorial de um número usando recursão."""
    if n == 0:
        return 1
    else:
        return n * calcular_fatorial(n - 1)

def potencia(base, expoente):
    """Calcula base elevada ao expoente recursivamente."""
    if expoente == 0:
        return 1
    else:
        return base * potencia(base, expoente - 1)

# Testes simples
if __name__ == "__main__":
    print(verificar_paridade(7))
    print(f"Fatorial de 5: {calcular_fatorial(5)}")
    print(f"2 elevado a 5: {potencia(2, 5)}")
