from RpgTurnos.Service.JogadorService import JogadorService

class JogadorServiceImpl(JogadorService):
    
    def usar_habilidade_especial(self, jogador):
        print(f"{jogador.getNome()} usou uma habilidade especial da classe {jogador.getClasse()}!")

    def comprar_item(self, jogador, preco):
        """Deduz ouro ao comprar um item da loja."""
        if jogador.getOuro() >= preco:
            jogador.setOuro(jogador.getOuro() - preco)
            print(f"Item comprado! Ouro restante: {jogador.getOuro()}")
            return True
        else:
            print("Ouro insuficiente!")
            return False

    def avancar_fase(self, jogador):
        """Avança para a próxima fase após derrotar inimigos."""
        jogador.setFase(jogador.getFase() + 1)
        print(f"{jogador.getNome()} avançou para a fase {jogador.getFase()}!")

    def receber_dano(self, jogador, dano):
        """Reduz vida e verifica se o jogador foi derrotado."""
        nova_vida = jogador.getVida() - dano
        jogador.setVida(nova_vida)

        if nova_vida <= 0:
            print(f"{jogador.getNome()} foi derrotado! Voltando para a fase anterior...")
            jogador.set_fase(max(1, jogador.getFase() - 1))
    
    def ganhar_experiencia(self, jogador, xp):
        nova_experiencia = jogador.getExperiencia() + xp
        jogador.setExperiencia(nova_experiencia)

        if nova_experiencia >= jogador.getNivel() * 10:
            jogador.setNivel(jogador.getNivel() + 1)
            jogador.setExperiencia(0)
            jogador.setPontosAtributo(jogador.getPontosAtributo() + 5)
            print(f"{jogador.getNome()} subiu para nível {jogador.getNivel()}! Você tem {jogador.getPontosAtributo()} pontos de atributo.")

    def aumentar_atributo(self, jogador, atributo, quantidade):
        if jogador.getPontosAtributo() >= quantidade:
            novo_valor = getattr(jogador, f"get_{atributo}")() + quantidade
            setattr(jogador, f"set_{atributo}", lambda x: None)(novo_valor)  # Atualiza valor do atributo
            jogador.setPontosAtributo(jogador.getPontosAtributo() - quantidade)

            print(f"{jogador.getNome()} aumentou {atributo} para {novo_valor} pontos!")
        else:
            print("Você não tem pontos suficientes!")