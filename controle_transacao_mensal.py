import database
from transacao_mensal import Transacao_mensal
import datetime

class Controle_Mensal:
    def __init__(self):
        database.iniciar_banco()


    def adicionar_transacao_mensal(self, tipo, categoria, valor, dia_vencimento, data_fim, descricao, forma_pagamento):
        transacao = Transacao_mensal(None, tipo, categoria, valor, dia_vencimento, data_fim, descricao, forma_pagamento, ativa=True)
        database.adicionar_transacao_mensal(transacao)


    def listar_transacoes_mensais(self):
        return database.listar_transacoes("transacoes_mensais")


    def excluir_transacao_mensal(self, input_id):
        database.excluir_transacao("transacoes_mensais", id_transacao_mensal=input_id)


    def calcular_total_receitas_mensais(self):
        total_receitas = sum(transacao["valor"] for transacao in self.listar_transacoes_mensais() if transacao["tipo"] == "receita" and transacao["ativa"] == 1)
        return total_receitas

    def calcular_total_despesas_mensais(self):
        total_despesas = sum(transacao["valor"] for transacao in self.listar_transacoes_mensais() if transacao["tipo"] == "despesa" and transacao["ativa"] == 1)
        return total_despesas

    def calcular_saldo_mensal(self):
        saldo = self.calcular_total_receitas_mensais() - self.calcular_total_despesas_mensais()
        return saldo
    

    def listar_receitas_mensais(self):
        transacoes = self.listar_transacoes_mensais()
        total_receitas = sum(transacao["valor"] for transacao in transacoes if transacao["tipo"] == "receita" and transacao["ativa"] == 1)
        return {
            "transacoes":[t for t in transacoes if t["tipo"] == "receita" and t["ativa"] == 1],
            "total":total_receitas
        }

    def listar_despesas_mensais(self):
        transacoes = self.listar_transacoes_mensais()
        total_receitas = sum(transacao["valor"] for transacao in transacoes if transacao["tipo"] == "despesa" and transacao["ativa"] == 1)
        return {
            "transacoes":[t for t in transacoes if t["tipo"] == "despesa" and t["ativa"] == 1],
            "total":total_receitas
        }

    def filtrar_categoria_mensal(self, categoria_filtro):
        transacoes = [t for t in self.listar_transacoes_mensais() if t["categoria"] == categoria_filtro]

        receitas_categoria = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        despesas_categoria = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        total_categoria = receitas_categoria - despesas_categoria

        return {
            "transacoes": [t for t in transacoes if t["ativa"] == 1 and t["categoria"] == categoria_filtro],
            "receitas": receitas_categoria,
            "despesas": despesas_categoria,
            "total": total_categoria
        }
        

    def filtrar_pagamento_mensal(self, forma_pagamento_filtro):
        transacoes = [t for t in self.listar_transacoes_mensais() if t["forma_pagamento"] == forma_pagamento_filtro]

        receitas_pagamento = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        despesas_pagamento = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        total_pagamento = receitas_pagamento - despesas_pagamento

        return {
            "transacoes": [t for t in transacoes if t["ativa"] == 1 and t["forma_pagamento"] == forma_pagamento_filtro],
            "receitas": receitas_pagamento,
            "despesas": despesas_pagamento,
            "total": total_pagamento
        }
    

    def previsao_mensal(self, mes_previsao):
        mes_atual = datetime.datetime.now()
        mes_previsao = datetime.datetime.strptime(mes_previsao, "%m/%Y")

        total_receitas = self.calcular_total_receitas_mensais()
        total_despesas = self.calcular_total_despesas_mensais()

        meses_passados = (mes_previsao.year - mes_atual.year) * 12 + (mes_previsao.month - mes_atual.month)

        receita_total_ate_previsao = total_receitas * meses_passados
        despesa_total_ate_previsao = total_despesas * meses_passados
        saldo_ate_previsao = receita_total_ate_previsao - despesa_total_ate_previsao

        return {
            "receita_total_ate_previsao": receita_total_ate_previsao,
            "despesa_total_ate_previsao": despesa_total_ate_previsao,
            "saldo_ate_previsao": saldo_ate_previsao
        }

    def mostrar_resumo_mensal(self):
        total_receitas = self.calcular_total_receitas_mensais()
        total_despesas = self.calcular_total_despesas_mensais()
        quantidade_transacoes = len(self.listar_transacoes_mensais())
        saldo = self.calcular_saldo_mensal()

        return {
            "receitas": total_receitas,
            "despesas": total_despesas,
            "quantidade_transacoes": quantidade_transacoes,
            "saldo": saldo
        }