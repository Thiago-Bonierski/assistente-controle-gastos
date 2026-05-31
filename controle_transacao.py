from transacao import Transacao
import database
import datetime

class Controle:
    def __init__(self):
        database.iniciar_banco()

    def adicionar_transacao(self, tipo, categoria, valor, data, descricao, forma_pagamento):
        transacao = Transacao(None, tipo, categoria, valor, data, descricao, forma_pagamento, ativa=True)
        database.adicionar_transacao(transacao,"transacoes")


    def listar_transacoes(self):
        return database.listar_transacoes("transacoes")


    def excluir_transacao(self, input_id):
        database.excluir_transacao("transacoes", id_transacao=input_id)


    def calcular_total_receitas(self):
        transacoes = self.listar_transacoes()
        total_receitas = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        return total_receitas

    def calcular_total_despesas(self):
        transacoes = self.listar_transacoes()
        total_despesas = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        return total_despesas

    def calcular_saldo(self):
        saldo = self.calcular_total_receitas() - self.calcular_total_despesas()
        return saldo
    

    def listar_receitas(self):
        transacoes = self.listar_transacoes()
        total_receitas = sum(transacao["valor"] for transacao in transacoes if transacao["tipo"] == "receita" and transacao["ativa"] == 1)
        return {
            "transacoes": [t for t in transacoes if t["tipo"] == "receita" and t["ativa"] == 1],
            "total": total_receitas
        }

    def listar_despesas(self):
        transacoes = self.listar_transacoes()
        total_despesas = sum(transacao["valor"] for transacao in transacoes if transacao["tipo"] == "despesa" and transacao["ativa"] == 1)
        return {
            "transacoes": [t for t in transacoes if t["tipo"] == "despesa" and t["ativa"] == 1],
            "total": total_despesas
        }

    def filtrar_categoria(self, categoria_filtro):
        transacoes = [t for t in self.listar_transacoes() if t["categoria"] == categoria_filtro]
        receitas_categoria = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        despesas_categoria = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        saldo_categoria = receitas_categoria - despesas_categoria

        return {
            "transacoes": [t for t in transacoes if t["ativa"] == 1 and t["categoria"] == categoria_filtro],
            "receitas": receitas_categoria,
            "despesas": despesas_categoria,
            "saldo": saldo_categoria
        }

    def filtrar_pagamento(self, forma_pagamento_filtro):
        transacoes = [t for t in self.listar_transacoes() if t["forma_pagamento"] == forma_pagamento_filtro]
        receitas_pagamento = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        despesas_pagamento = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        saldo_pagamento = receitas_pagamento - despesas_pagamento

        return {
            "transacoes": [t for t in transacoes if t["ativa"] == 1 and t["forma_pagamento"] == forma_pagamento_filtro],
            "receitas": receitas_pagamento,
            "despesas": despesas_pagamento,
            "saldo": saldo_pagamento
        }

    def filtrar_data_inicio_fim(self, data_inicio_str, data_fim_str):
        data_inicio = datetime.datetime.strptime(data_inicio_str, "%d/%m/%Y").date()
        data_fim = datetime.datetime.strptime(data_fim_str, "%d/%m/%Y").date()

        transacoes = []
        for t in self.listar_transacoes():
            try:
                data_transacao = datetime.datetime.strptime(t["data"], "%d/%m/%Y").date()
            except (ValueError, TypeError):
                continue
            if data_inicio <= data_transacao <= data_fim:
                transacoes.append(t)

        receitas_periodo = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "receita")
        despesas_periodo = sum(transacao["valor"] for transacao in transacoes if transacao["ativa"] == 1 and transacao["tipo"] == "despesa")
        saldo_periodo = receitas_periodo - despesas_periodo

        return {
            "transacoes": [t for t in transacoes if t["ativa"] == 1],
            "receitas": receitas_periodo,
            "despesas": despesas_periodo,
            "saldo": saldo_periodo
        }


    def mostrar_resumo(self):
        total_receitas = self.calcular_total_receitas()
        total_despesas = self.calcular_total_despesas()
        quantidade_transacoes = len(self.listar_transacoes())
        saldo = self.calcular_saldo()

        return {
            "receitas": total_receitas,
            "despesas": total_despesas,
            "quantidade_transacoes": quantidade_transacoes,
            "saldo": saldo
        }

    def ranking_categorias_despesas(self):
        transacoes = [t for t in self.listar_transacoes() if t["tipo"] == "despesa"]

        categorias = {}
        for transacao in transacoes:
            if transacao["categoria"] and transacao["ativa"] == 1:  # Verificar se a categoria existe e se a transação está ativa
                if transacao["categoria"] in categorias:
                    categorias[transacao["categoria"]] += transacao["valor"]
                else:
                    categorias[transacao["categoria"]] = transacao["valor"]

        # Ordenar categorias pelo valor total
        categorias_ordenadas = sorted(categorias.items(), key=lambda x: x[1], reverse=True)
        total_despesas = sum(categorias.values())

        return {
            "categorias": categorias_ordenadas,
            "total": total_despesas
        }

    def ranking_categorias_receitas(self):
        transacoes = [t for t in self.listar_transacoes() if t["tipo"] == "receita"]

        categorias = {}
        for transacao in transacoes:
            if transacao["categoria"] and transacao["ativa"] == 1:  # Verificar se a categoria existe e se a transação está ativa
                if transacao["categoria"] in categorias:
                    categorias[transacao["categoria"]] += transacao["valor"]
                else:
                    categorias[transacao["categoria"]] = transacao["valor"]

        # Ordenar categorias pelo valor total
        categorias_ordenadas = sorted(categorias.items(), key=lambda x: x[1], reverse=True)
        total_receitas = sum(categorias.values())

        return {
            "categorias": categorias_ordenadas,
            "total": total_receitas
        }