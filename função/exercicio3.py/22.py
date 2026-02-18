import random
def simular_dados():
    d1 = random.randint(1,6)
    d2 = random.randint(1,6)
    return d1+d2

print(f'A soma dos dados é igual : {simular_dados()}')