def vel_media(dist,tempo):
    return dist/tempo

Km, horas= map(float,input('Digite a kilometragem e o tempo gasto: ').split())
print(f'{vel_media(Km,horas)}km/h')