def PAR_IMPAR(numero):
    if numero % 2 == 0:
        return True
    else:
        return False
    
    


n = int(input('Digite seu numero:  '))
if PAR_IMPAR(n):
    print('Numero par')
else: 
    print('Impar')
    