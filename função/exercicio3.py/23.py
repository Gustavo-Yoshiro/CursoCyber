import random
def cacas_niqul():
    num1 = random.randint(1,9)
    num2 = random.randint(1,9)
    num3 = random.randint(1,9)
    if num1 == num2 and num2 == num3:
        return ('Parabens voce ganhou')
    else:
        return('Infelizmente perdeste')
    
    
    
print(cacas_niqul())