def Eh_palindromo(frase):
    for i in range (len(frase)):
        if frase[len(frase) - i - 1] != frase [i]:
            return False
    return True


string = input('Digite sua frase: ')
if Eh_palindromo(string):
    print("É um palimdrome")
else:
    print('Num e')