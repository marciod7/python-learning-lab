"""
Exercícios baseados no Capítulo 4 — Funções e Interfaces
Livro: Pense em Python (Allen B. Downey)
"""

import turtle

# Criando a tartaruga
t = turtle.Turtle()

def desenhar_quadrado(t, tamanho):
    """Desenha um quadrado com lados do tamanho especificado."""
    for _ in range(4):
        t.forward(tamanho)
        t.left(90)

def desenhar_poligono(t, n, tamanho):
    """Desenha um polígono com n lados."""
    for _ in range(n):
        t.forward(tamanho)
        t.left(360 / n)

def desenhar_circulo_aproximado(t, r):
    """Desenha um círculo por aproximação usando vários lados."""
    perimetro = 2 * 3.14159 * r
    n = 50
    comprimento = perimetro / n
    desenhar_poligono(t, n, comprimento)

# Teste das funções
t.color("blue")
desenhar_quadrado(t, 100)
t.penup()
t.forward(150)
t.pendown()
t.color("green")
desenhar_circulo_aproximado(t, 60)

turtle.done()
