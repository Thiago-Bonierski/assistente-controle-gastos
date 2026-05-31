class Transacao_mensal:
    def __init__(self, id_transacao_mensal, tipo, categoria, valor, dia_vencimento, data_fim, descricao, forma_pagamento, ativa):
            self.id_transacao_mensal = id_transacao_mensal
            self.tipo = tipo
            self.categoria = categoria
            self.valor = valor
            self.dia_vencimento = dia_vencimento
            self.data_fim = data_fim
            self.descricao = descricao
            self.forma_pagamento = forma_pagamento
            self.ativa = ativa

    def listar(self):
        print("\nTransação:")
        print(f"id: {self.id_transacao_mensal}")
        print(f"tipo: {self.tipo}")
        print(f"categoria: {self.categoria}")
        print(f"valor: {self.valor}")
        print(f"dia_vencimento: {self.dia_vencimento}")
        print(f"data_fim: {self.data_fim}")
        print(f"descricao: {self.descricao}")
        print(f"forma_pagamento: {self.forma_pagamento}")
        print(f"ativa: {self.ativa}")