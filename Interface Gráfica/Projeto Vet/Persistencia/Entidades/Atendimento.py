from datetime import datetime

class Atendimento:
    def __init__(self, **kwargs):
        """
        Classe que representa um atendimento veterinário com tratamento robusto para:
        - Campos obrigatórios
        - Campos opcionais
        - Argumentos inesperados
        
        Campos esperados (obrigatórios):
        - id, data, hora, pet_id, tipo_atendimento_id, veterinario_id, atendente_id
        
        Campos opcionais comuns:
        - descricao, diagnostico, data_registro, pet_nome, tipo_atendimento,
        - veterinario_nome, atendente_nome, tutor_id, tutor_name, tipo_atendimento_nome
        """
        # Campos obrigatórios (com fallback para evitar erros)
        self.id = kwargs.get('id', 0)
        self.pet_id = kwargs.get('pet_id', 0)
        self.tipo_atendimento_id = kwargs.get('tipo_atendimento_id', 0)
        self.veterinario_id = kwargs.get('veterinario_id', 0)
        self.atendente_id = kwargs.get('atendente_id', 0)
        
        # Tratamento especial para data
        data = kwargs.get('data')
        if isinstance(data, str):
            try:
                self.data = datetime.strptime(data, "%Y-%m-%d").date()
            except ValueError:
                self.data = datetime.now().date()
        else:
            self.data = data or datetime.now().date()
        
        # Tratamento especial para hora
        hora = kwargs.get('hora')
        if isinstance(hora, str):
            self.hora = hora[:5]  # Formato HH:MM
        else:
            self.hora = hora or "00:00"
        
        # Campos opcionais
        self.descricao = kwargs.get('descricao')
        self.diagnostico = kwargs.get('diagnostico')
        self.pet_nome = kwargs.get('pet_nome')
        self.tipo_atendimento = kwargs.get('tipo_atendimento')
        self.veterinario_nome = kwargs.get('veterinario_nome')
        self.atendente_nome = kwargs.get('atendente_nome')
        self.tutor_id = kwargs.get('tutor_id')
        self.tutor_name = kwargs.get('tutor_name')
        self.tipo_atendimento_nome = kwargs.get('tipo_atendimento_nome')  # Novo campo
        
        # Data de registro (com tratamento especial)
        data_registro = kwargs.get('data_registro')
        if data_registro is None:
            self.data_registro = datetime.now()
        elif isinstance(data_registro, str):
            try:
                self.data_registro = datetime.strptime(data_registro, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                self.data_registro = datetime.now()
        else:
            self.data_registro = data_registro
        
        # Armazena campos extras que não foram mapeados
        self._extra_fields = {k: v for k, v in kwargs.items() 
                            if not hasattr(self, k) and not k.startswith('_')}

    def get_data_formatada(self):
        """Retorna a data formatada como DD/MM/YYYY"""
        return self.data.strftime("%d/%m/%Y") if hasattr(self.data, 'strftime') else str(self.data)[:10]

    def get_hora_formatada(self):
        """Retorna a hora formatada como HH:MM"""
        if isinstance(self.hora, str):
            return self.hora[:5]
        elif hasattr(self.hora, 'hour'):  # Se for objeto time
            return f"{self.hora.hour:02d}:{self.hora.minute:02d}"
        return str(self.hora)[:5]  # Fallback

    def __repr__(self):
        return (f"Atendimento(id={self.id}, data={self.get_data_formatada()}, "
                f"pet='{self.pet_nome or self.pet_id}', "
                f"veterinario='{self.veterinario_nome or self.veterinario_id}')")