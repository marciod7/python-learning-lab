"""
Refatorando o código do capítulo 4 — removendo repetições e tornando mais legível.
"""

import turtle

t = turtle.Turtle()

def desenhar(t, n, comprimento, angulo):
    """Desenha n segmentos com um certo comprimento e ângulo."""
    for _ in range(n):
        t.forward(comprimento)
        t.left(angulo)

def desenhar_flor(t, petalas, tamanho):
    """Desenha uma flor composta de várias pétalas."""
    for _ in range(petalas):
        desenhar(t, 50, tamanho / 10, 360 / petalas)
        t.left(360 / petalas)

t.color("purple")
desenhar_flor(t, 6, 100)
turtle.done()
