# tempo_viagem.py
distancia = float(input("Digite a distância em km: "))
velocidade = float(input("Digite a velocidade média em km/h: "))

tempo = distancia / velocidade

print(f"A viagem vai durar aproximadamente {tempo:.1f} horas.")
