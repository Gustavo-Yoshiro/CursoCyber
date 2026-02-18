from RpgTurnos.Service.PersonagemService import PersonagemService

class PersonagemServiceImpl(PersonagemService):
    def atacar(self, atacante, alvo):
        dano = max(atacante.getAtaque() + atacante.getForca() - alvo.getDefesa(), 0)
        self.receber_dano(alvo, dano)
        print(f"{atacante.getNome()} atacou {alvo.getNome()}, causando {dano} de dano!")

    def receber_dano(self, personagem, dano):
        nova_vida = personagem.getVida() - dano
        personagem.setVida(nova_vida)

        if nova_vida <= 0:
            print(f"{personagem.getNome()} foi derrotado!")

  