class Transacao:
    def __init__(self, id_transacao, tipo, categoria, valor, data, descricao, forma_pagamento, ativa):
            self.id_transacao = id_transacao
            self.tipo = tipo
            self.categoria = categoria
            self.valor = valor
            self.data = data
            self.descricao = descricao
            self.forma_pagamento = forma_pagamento
            self.ativa = ativa

    def listar(self):
        print("\nTransação:")
        print(f"id: {self.id_transacao}")
        print(f"tipo: {self.tipo}")
        print(f"categoria: {self.categoria}")
        print(f"valor: {self.valor}")
        print(f"data: {self.data}")
        print(f"descricao: {self.descricao}")
        print(f"forma_pagamento: {self.forma_pagamento}")
        print(f"ativa: {self.ativa}")