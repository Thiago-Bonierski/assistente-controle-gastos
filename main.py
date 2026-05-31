from controle_transacao import Controle
from controle_transacao_mensal import Controle_Mensal

def print_transacao(t):
    if 'id_transacao' in t:
        print(f"\nID: {t['id_transacao']}")
    else:
        print(f"\nID: {t['id_transacao_mensal']}")
    print(f"Tipo: {t['tipo']}")
    print(f"Categoria: {t['categoria']}")
    print(f"Valor: R$ {t['valor']:.2f}")
    if 'data' in t:
        print(f"Data: {t['data']}")
    else:
        print(f"Dia Vencimento: {t['dia_vencimento']}")
        print(f"Data Fim: {t['data_fim']}")
    print(f"Descrição: {t['descricao']}")
    print(f"Forma Pagamento: {t['forma_pagamento']}")
    print(f"Ativa: {t['ativa']}")

def main():
    controle = Controle()
    controle_mensal = Controle_Mensal()

    while True:
        print("\nMenu:")
        print("1. Adicionar transação")
        print("2. Listar transações")
        print("3. Excluir transação")
        print("4. Mostrar resumo financeiro")
        print("5. Listar receitas")
        print("6. Listar despesas")
        print("7. Filtrar por categoria")
        print("8. Filtrar por forma de pagamento")
        print("9. Filtrar por data")
        print("10. Ranking de categorias de despesas")
        print("11. Ranking de categorias de receitas")
        print()
        print("1.1. Adicionar transação mensal")
        print("1.2. Listar transações mensais")
        print("1.3. Excluir transação mensal")
        print("1.4. Listar receitas mensais")
        print("1.5. Listar despesas mensais")
        print("1.6. Filtrar mensal por categoria")
        print("1.7. Filtrar mensal por forma de pagamento")
        print("1.8. Previsão mensal")
        print("1.9. Mostrar resumo mensal")
        print()
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            print("\n================================")
            tipo = input("\nDigite o tipo da transação (receita ou despesa): ")
            categoria = input("Digite a categoria da transação: ")
            valor = float(input("Digite o valor da transação: "))
            data = input("Digite a data da transação (dd/mm/aaaa): ")
            descricao = input("Digite uma descrição para a transação: ")
            forma_pagamento = input("Digite a forma de pagamento (dinheiro, cartão, etc.): ")

            controle.adicionar_transacao(tipo, categoria, valor, data, descricao, forma_pagamento)
            print("\nTransação adicionada com sucesso!")
            print("\n================================")

        elif opcao == "2":
            transacoes = controle.listar_transacoes()
            if not transacoes:
                print("\nNenhuma transação encontrada.")
            else:
                print("\n================================")
                print("\nTransações:")
                for transacao in transacoes:
                    print_transacao(transacao)
                print("\n================================")

        elif opcao == "3":
            transacoes = controle.listar_transacoes()
            if len(transacoes) == 0:
                print("\nNenhuma transação encontrada.")
                return
            
            input_id = int(input("\nDigite o ID da transação que deseja excluir: "))
            controle.excluir_transacao(input_id)
            print("\nTransação excluída com sucesso!")

        elif opcao == "4":
            transacoes = controle.listar_transacoes()
            if not transacoes:
                print("\nNenhuma transação encontrada.")
            else:
                resumo = controle.mostrar_resumo()
                print("\n================================")
                print(f"\nTotal de receitas: R$ {resumo['receitas']:.2f}")
                print(f"Total de despesas: R$ {resumo['despesas']:.2f}")
                print(f"Quantidade de transações: {resumo['quantidade_transacoes']}")
                print(f"Saldo atual: R$ {resumo['saldo']:.2f}")
                print("\n================================")

        elif opcao == "5":
            receitas = controle.listar_receitas()

            if len(receitas) == 0:
                print("\nNenhuma transação encontrada.")
                return
            
            print("\n================================")
            print("\nReceitas:")
            for receita in receitas["transacoes"]:
                print_transacao(receita)
            print(f"\nTotal de receitas: R$ {receitas['total']:.2f}")
            print("\n================================")

        elif opcao == "6":
            despesas = controle.listar_despesas()

            if len(despesas) == 0:
                print("\nNenhuma transação encontrada.")
                return
            
            print("\n================================")
            print("\nDespesas:")
            for despesa in despesas["transacoes"]:
                print_transacao(despesa)
            print(f"\nTotal de despesas: R$ {despesas['total']:.2f}")
            print("\n================================")

        elif opcao == "7":
            categoria_filtro = input("\nDigite a categoria para filtrar as transações: ")
            resultado = controle.filtrar_categoria(categoria_filtro)

            transacoes = resultado["transacoes"]
            receitas_categoria = resultado["receitas"]
            despesas_categoria = resultado["despesas"]
            saldo_categoria = resultado["saldo"]

            if not any(t["ativa"] == 1 for t in transacoes):
                print(f"\nNenhuma transação encontrada na categoria '{categoria_filtro}'.")
                return
            
            print("\n================================")
            print(f"\nTransações na categoria '{categoria_filtro}':")
            
            for transacao in transacoes:
                print_transacao(transacao)
            
            print(f"\nTotal de receitas para categoria '{categoria_filtro}': R$ {receitas_categoria:.2f}")
            print(f"Total de despesas para categoria '{categoria_filtro}': R$ {despesas_categoria:.2f}")
            print(f"\nSaldo total para categoria '{categoria_filtro}': R$ {saldo_categoria:.2f}")
            print("\n================================")

        elif opcao == "8":
            forma_pagamento_filtro = input("\nDigite a forma de pagamento para filtrar as transações: ")
            resultado = controle.filtrar_pagamento(forma_pagamento_filtro)

            transacoes = resultado["transacoes"]
            receitas_pagamento = resultado["receitas"]
            despesas_pagamento = resultado["despesas"]
            saldo_pagamento = resultado["saldo"]

            if not any(t["ativa"] == 1 for t in transacoes):
                print(f"\nNenhuma transação encontrada com a forma de pagamento '{forma_pagamento_filtro}'.")
                return

            print("\n================================")
            print(f"\nTransações com a forma de pagamento '{forma_pagamento_filtro}':")

            for transacao in transacoes:
                print_transacao(transacao)

            print(f"\nTotal de receitas para a forma de pagamento '{forma_pagamento_filtro}': R$ {receitas_pagamento:.2f}")
            print(f"Total de despesas para a forma de pagamento '{forma_pagamento_filtro}': R$ {despesas_pagamento:.2f}")
            print(f"\nSaldo total para a forma de pagamento '{forma_pagamento_filtro}': R$ {saldo_pagamento:.2f}")
            print("\n================================")

        elif opcao == "9":
            data_inicio_str = input("\nDigite a data de início (dd/mm/yyyy): ")
            data_fim_str = input("\nDigite a data de fim (dd/mm/yyyy): ")
            resultado = controle.filtrar_data_inicio_fim(data_inicio_str, data_fim_str)

            transacoes = resultado["transacoes"]
            receitas_periodo = resultado["receitas"]
            despesas_periodo = resultado["despesas"]
            saldo_periodo = resultado["saldo"]

            if not any(t["ativa"] == 1 for t in transacoes):
                print(f"\nNenhuma transação encontrada no período de {data_inicio_str} a {data_fim_str}.")
                return

            print("\n================================")
            for transacao in transacoes:
                print_transacao(transacao)

            print(f"\nTotal de receitas no período: R$ {receitas_periodo:.2f}")
            print(f"Total de despesas no período: R$ {despesas_periodo:.2f}")
            print(f"\nSaldo total no período: R$ {saldo_periodo:.2f}")
            print("\n================================")

        elif opcao == "10":
            ranking = controle.ranking_categorias_despesas()

            if not ranking["categorias"]:
                print("\nNenhuma transação encontrada.")
            else:
                print("\n================================")
                print("\nRanking de Categorias de Despesas:")
                for categoria, valor in ranking["categorias"]:
                    print(f"{categoria}: R$ {valor:.2f}")
                print("\nTotal: R$ {:.2f}".format(ranking["total"]))
                print("\n================================")

        elif opcao == "11":
            ranking = controle.ranking_categorias_receitas()

            if not ranking["categorias"]:
                print("\nNenhuma transação encontrada.")
            else:
                print("\n================================")
                print("\nRanking de Categorias de Receitas:")

                for categoria, valor in ranking["categorias"]:
                    print(f"{categoria}: R$ {valor:.2f}")

                print("\nTotal: R$ {:.2f}".format(ranking["total"]))
                print("\n================================")

        elif opcao == "1.1":
            print("\n================================")
            tipo = input("\nDigite o tipo da transação (receita ou despesa): ")
            categoria = input("Digite a categoria da transação: ")
            valor = float(input("Digite o valor da transação: "))
            dia_vencimento = input("Digite o dia de vencimento (DD): ")
            data_fim = input("Digite a data de fim (DD/MM/AAAA): ")
            descricao = input("Digite uma descrição para a transação: ")
            forma_pagamento = input("Digite a forma de pagamento (dinheiro, cartão, etc.): ")

            controle_mensal.adicionar_transacao_mensal(tipo, categoria, valor, dia_vencimento, data_fim, descricao, forma_pagamento)
            print("\nTransação mensal adicionada com sucesso!")
            print("\n================================")

        elif opcao == "1.2":
            transacoes = controle_mensal.listar_transacoes_mensais()
            if not transacoes:
                print("\nNenhuma transação mensal encontrada.")
            else:
                print("\n================================")
                print("\nTransações mensais:")
                for transacao in transacoes:
                    print_transacao(transacao)
                print("\n================================")

        elif opcao == "1.3":
            transacoes = controle_mensal.listar_transacoes_mensais()
            if len(transacoes) == 0:
                print("\nNenhuma transação mensal encontrada.")
                return
            
            input_id = int(input("\nDigite o ID da transação mensal que deseja excluir: "))
            controle_mensal.excluir_transacao_mensal(input_id)

        elif opcao == "1.4":
            receitas = controle_mensal.listar_receitas_mensais()

            if len(receitas) == 0:
                print("\nNenhuma receita mensal encontrada.")
                return
            
            print("\n================================")
            print("\nReceitas mensais:")
            for receita in receitas["transacoes"]:
                print_transacao(receita)
            print(f"\nTotal de receitas mensais: R$ {receitas['total']:.2f}")
            print("\n================================")

        elif opcao == "1.5":
            despesas = controle_mensal.listar_despesas_mensais()

            if len(despesas) == 0:
                print("\nNenhuma despesa mensal encontrada.")
                return
            
            print("\n================================")
            print("\nDespesas mensais:")
            for despesa in despesas["transacoes"]:
                print_transacao(despesa)
            print(f"\nTotal de despesas mensais: R$ {despesas['total']:.2f}")
            print("\n================================")

        elif opcao == "1.6":
            categoria_filtro = input("\nDigite a categoria para filtrar as transações mensais: ")
            resultado = controle_mensal.filtrar_categoria_mensal(categoria_filtro)

            transacoes = resultado["transacoes"]
            receitas_categoria = resultado["receitas"]
            despesas_categoria = resultado["despesas"]
            saldo_categoria = resultado["saldo"]

            print(f"\nTransações na categoria '{categoria_filtro}':")
            for transacao in transacoes:
                print_transacao(transacao)

            print(f"\nReceitas na categoria '{categoria_filtro}': {receitas_categoria:.2f}")
            print(f"Despesas na categoria '{categoria_filtro}': {despesas_categoria:.2f}")
            print(f"Saldo na categoria '{categoria_filtro}': {saldo_categoria:.2f}")

        elif opcao == "1.7":
            pagamento_filtro = input("\nDigite a forma de pagamento para filtrar as transações mensais: ")
            resultado = controle_mensal.filtrar_pagamento_mensal(pagamento_filtro)

            transacoes = resultado["transacoes"]
            receitas_pagamento = resultado["receitas"]
            despesas_pagamento = resultado["despesas"]
            saldo_pagamento = resultado["saldo"]

            print(f"\nTransações com a forma de pagamento '{pagamento_filtro}':")
            for transacao in transacoes:
                print_transacao(transacao)

            print(f"\nReceitas com a forma de pagamento '{pagamento_filtro}': {receitas_pagamento:.2f}")
            print(f"Despesas com a forma de pagamento '{pagamento_filtro}': {despesas_pagamento:.2f}")
            print(f"Saldo com a forma de pagamento '{pagamento_filtro}': {saldo_pagamento:.2f}")

        elif opcao == "1.8":
            mes_previsao = input("\nDigite o mês para previsão (mm/yyyy): ")
            previsao = controle_mensal.previsao_mensal(mes_previsao)
            print(f"\nReceita prevista: R$ {previsao['receita_total_ate_previsao']:.2f}")
            print(f"Despesa prevista: R$ {previsao['despesa_total_ate_previsao']:.2f}")
            print(f"Saldo previsto: R$ {previsao['saldo_ate_previsao']:.2f}")

        elif opcao == "1.9":
            resumo = controle_mensal.mostrar_resumo_mensal()
            print("\n================================")
            print(f"\nTotal de Receitas mensais: R$ {resumo['receitas']:.2f}")
            print(f"Total de Despesas mensais: R$ {resumo['despesas']:.2f}")
            print(f"Quantidade de Transações mensais: {resumo['quantidade_transacoes']}")
            print(f"Saldo mensal Atual: R$ {resumo['saldo']:.2f}")
            print("\n================================")

        elif opcao == "0":
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")

main()