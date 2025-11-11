# conversor_tempo.py
minutos = int(input("Digite o total de minutos: "))

horas = minutos // 60
resto_minutos = minutos % 60

print(f"{minutos} minutos equivalem a {horas} hora(s) e {resto_minutos} minuto(s).")
