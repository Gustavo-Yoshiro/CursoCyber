palavra = input("Digite uma palavra: ")
contVogal = 0
vogais = "aeiou"
for letra in palavra.lower():
    if letra in vogais:
        contVogal += 1
print(f"A palavra '{palavra}' contém {contVogal} vogais.")
