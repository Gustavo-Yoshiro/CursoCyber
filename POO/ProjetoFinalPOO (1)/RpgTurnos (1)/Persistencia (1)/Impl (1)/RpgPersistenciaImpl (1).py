from RpgTurnos.Persistencia.RpgPersistencia import RpgPersistencia
from RpgTurnos.Persistencia.Impl.BancoDeDados import BancoDeDados

class RpgPersistenciaImpl(RpgPersistencia):
    def __init__(self):
        self.banco = BancoDeDados()

    def salvar_personagem(self, personagem):
        sql = """
        INSERT INTO personagens (nome, classe_id, nivel, vida, ataque, defesa, pontos_atributo, forca, inteligencia, agilidade,ouro)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?);
        """
        parametros = [
            personagem.getNome(), personagem.getClasse(), personagem.getNivel(),
            personagem.getVida(), personagem.getAtaque(), personagem.getDefesa(),
            personagem.getPontosAtributo(), personagem.getForca(),
            personagem.getInteligencia(), personagem.getAgilidade(),
            personagem.getOuro()
        ]
        self.banco.executar(sql, parametros)

    def salvar_inimigo(self, inimigo):
        sql = """
        INSERT INTO inimigos (nome, tipo, nivel, vida, ataque, defesa, forca,inteligencia,agilidade, fase)
        VALUES (?, ?, ?, ?, ?, ?, ?,?,?,?);
        """
        parametros = [
            inimigo.getNome(), inimigo.getTipo(), inimigo.getNivel(),
            inimigo.getVida(), inimigo.getAtaque(), inimigo.getDefesa(), inimigo.getForca(), 
            inimigo.getInteligencia(),inimigo.getAgilidade(),inimigo.getFase()
        ]
        self.banco.executar(sql, parametros)

    def salvar_partida(self, partida):
        sql = """
        INSERT INTO partida (jogador_id, fase_atual)
        VALUES (?, ?);
        """
        parametros = [partida.getJogadorId(), partida.getFaseAtual()]
        self.banco.executar(sql, parametros)

    def carregar_ultima_partida(self):
        sql = """
        SELECT jogador_id, fase_atual FROM partida ORDER BY id DESC LIMIT 1;
        """
        resultado = self.banco.executarQuery(sql)
        if resultado:
            partida = {
                "jogador_id": resultado[0][0],
                "fase_atual": resultado[0][1]
            }
            return partida
        else:
            return None
    def atualizar_atributo_personagem(self, personagem_id, atributo, quantidade):
        sql = f"UPDATE personagens SET {atributo} = {atributo} + ?, pontos_atributo = pontos_atributo - ? WHERE id = ?"
        self.banco.executar(sql, (quantidade, quantidade, personagem_id))

    def salvar_classe(self, nome, habilidade_especial, ataque_bonus, vida_bonus, defesa_bonus):
    
        sql = """
        INSERT INTO classes_personagem (nome, habilidade_especial, ataque_bonus, vida_bonus, defesa_bonus)
        VALUES (?, ?, ?, ?, ?);
        """
        self.banco.executar(sql, (nome, habilidade_especial, ataque_bonus, vida_bonus, defesa_bonus))

    def atualizar_fase(self, jogador_id, nova_fase):
        sql = "UPDATE partida SET fase_atual = ? WHERE jogador_id = ?;"
        self.banco.executar(sql, (nova_fase, jogador_id))

    def atualizar_ouro(self, jogador_id, novo_ouro):
        sql = "UPDATE personagens SET ouro = ? WHERE jogador_id = ?;"
        self.banco.executar(sql, (novo_ouro, jogador_id))

    def carregar_loja(self):
        sql = "SELECT item, preco FROM loja;"
        return self.banco.executarQuery(sql)

    def comprar_item(self, jogador_id, item, preco):
        partida = self.banco.executarQuery("SELECT ouro FROM personagens WHERE id = ?;", (jogador_id,))
        if partida and partida[0][0] >= preco:
            novo_ouro = partida[0][0] - preco
            self.atualizar_ouro(jogador_id, novo_ouro)
            print(f"Item {item} comprado! Ouro restante: {novo_ouro}")
            return True
        else:
            print("Ouro insuficiente!")
            return False
    def carregar_personagem(self, personagem_id):
        sql = """
        SELECT id, nome, classe_id, nivel, experiencia, vida, ataque, defesa, pontos_atributo, forca, inteligencia, agilidade, ouro
        FROM personagens WHERE id = ?;
        """
        resultado = self.banco.executarQuery(sql, (personagem_id,))
        
        if resultado:
            personagem = {
                "id": resultado[0][0],
                "nome": resultado[0][1],
                "classe_id": resultado[0][2],
                "nivel": resultado[0][3],
                "experiencia": resultado[0][4],
                "vida": resultado[0][5],
                "ataque": resultado[0][6],
                "defesa": resultado[0][7],
                "pontos_atributo": resultado[0][8],
                "forca": resultado[0][9],
                "inteligencia": resultado[0][10],
                "agilidade": resultado[0][11],
                "ouro": resultado[0][12]
            }
            return personagem
        else:
            return None

    def carregar_inimigo(self, inimigo_id):
        sql = """
        SELECT nome, tipo, nivel, vida, ataque, defesa, fase
        FROM inimigos WHERE id = ?;
        """
        resultado = self.banco.executarQuery(sql, (inimigo_id,))
        
        if resultado:
            inimigo = {
                "nome": resultado[0][0],
                "tipo": resultado[0][1],
                "nivel": resultado[0][2],
                "vida": resultado[0][3],
                "ataque": resultado[0][4],
                "defesa": resultado[0][5],
                "fase": resultado[0][6]
            }
            return inimigo
        else:
            return None
        
    def atualizar_personagem_completo(self, personagem):
        sql = """
        UPDATE personagens
        SET nome = ?,
            classe_id = ?,
            nivel = ?,
            experiencia = ?,
            vida = ?,
            ataque = ?,
            defesa = ?,
            pontos_atributo = ?,
            forca = ?,
            inteligencia = ?,
            agilidade = ?,
            ouro = ?
        WHERE id = ?;
        """
        parametros = [
            personagem["nome"],
            personagem["classe_id"],
            personagem["nivel"],
            personagem["experiencia"],
            personagem["vida"],
            personagem["ataque"],
            personagem["defesa"],
            personagem["pontos_atributo"],
            personagem["forca"],
            personagem["inteligencia"],
            personagem["agilidade"],
            personagem["ouro"],
            personagem["id"]
        ]
        self.banco.executar(sql, parametros)

    
    def atualizar_atributo_personagem(self, personagem_id, atributo, quantidade):
        sql = f"UPDATE personagens SET {atributo} = {atributo} + ?, pontos_atributo = pontos_atributo - ? WHERE id = ?"
        self.banco.executar(sql, (quantidade, quantidade, personagem_id))
    
    
    def buscar_ultimo(self):
        sql = "SELECT MAX(id) FROM personagens"
        
        # Executa a consulta primeiro
        resultado = self.banco.executarQuery(sql)
        
        # Obtém o último ID
        ultimo_id = resultado[0][0] if resultado else None
        
        return ultimo_id
    
