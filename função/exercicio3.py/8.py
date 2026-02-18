def Eh_Primo(numero):
    if numero <= 1:
        return False
    Primos_Inicial = [2, 3, 5, 7]
    if numero in Primos_Inicial :
        return True
    else:
        if numero % Primos_Inicial[0] == 0 or numero % Primos_Inicial[1] == 0 or numero % Primos_Inicial[2] == 0 or numero % Primos_Inicial[3] == 0:
            return False
        else:
            return True
              

n = int(input('Digite um numero: '))
resposta = Eh_Primo(n)
if resposta:
    print('É primo')
else:
    print("Não é primo")