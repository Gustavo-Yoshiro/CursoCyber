def contarletras(frase):
    vogal = 0
    consoante = 0
    frase = frase.lower()
    for i in range(len(frase)):                # poderia usar: for char in frase: if char    char.isalpha
        if frase[i] in ('a', 'e', 'i', 'o', 'u'):
            vogal += 1
        elif frase[i].isalpha():
            consoante += 1
    
    return vogal, consoante
string = input('Digite sua frase sem acentos: ')
vogais, consoantes = contarletras(string)
print(f'Vogais: {vogais}')
print(f'Consoantes: {consoantes}')
