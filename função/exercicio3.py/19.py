def AM_PM(horas):
    hora, minu = map(int, horas.split(':'))
    if hora> 12: 
        return (f'{hora - 12} PM, {minu}')
    else:
        return (f'{hora} AM { minu}')
    
hor = input('Que horas são (00:00): ')
print(AM_PM(hor))
