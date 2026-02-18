Frase = input('Digite uma frase para verificar se todas são caracteres: ')
FraseSemEspaço = Frase.replace(" ","") #strip é so começo e final
if FraseSemEspaço.isalpha():
    print('São todos caracteres')
else:
    print('Não são todos caracteres')