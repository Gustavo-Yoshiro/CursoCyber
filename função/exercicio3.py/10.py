def converter_temp(Celsius):
    return (f'A temperatura em Fahrenheit é de {(Celsius * 9/5) + 32 } e a de Kelvin é de {Celsius + 273}')


graus = int(input("Qual a temperatura em Celsius: "))
print(converter_temp(graus))