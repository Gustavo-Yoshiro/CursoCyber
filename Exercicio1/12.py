Frase = input('Digite uma frase para verificar se todas são digitos: ')
FraseSemEspaço = Frase.replace(" ","") #strip é so começo e final
if FraseSemEspaço.isdigit():
    print('São todos digitos')
else:
    print('Não são todos digitos')