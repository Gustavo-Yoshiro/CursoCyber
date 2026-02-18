def contar_digitos(digito):
    digito = str(digito)
    digito = digito.strip()
    return len(digito)


digit = int(input('Qual o digito: '))
print(f'Ele tem {contar_digitos(digit)} numeros')