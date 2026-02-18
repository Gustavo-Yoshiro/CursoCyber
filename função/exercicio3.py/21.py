def pedra_papel_tesoura(jogada1, jogada2):
    opcoes = ['pedra', 'papel', 'tesoura']
    
    if jogada1 not in opcoes or jogada2 not in opcoes:
        return "Jogada inválida! Use 'pedra', 'papel' ou 'tesoura'."
    
    if jogada1 == jogada2:
        return "Empate!"
    
    if (jogada1 == 'pedra' and jogada2 == 'tesoura') or (jogada1 == 'papel' and jogada2 == 'pedra') or (jogada1 == 'tesoura' and jogada2 == 'papel'):
        return "Jogador 1 vence!"
    
    return "Jogador 2 vence!"

jogador1 = input("Jogador 1, faça sua jogada (pedra, papel ou tesoura): ").lower()
jogador2 = input("Jogador 2, faça sua jogada (pedra, papel ou tesoura): ").lower()

resultado = pedra_papel_tesoura(jogador1, jogador2)
print(resultado)
