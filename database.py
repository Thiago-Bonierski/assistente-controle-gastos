import sqlite3


def iniciar_banco():
    criar_tabela_transacoes()
    criar_tabela_transacoes_mensais()


def conexao_banco():
    conn = sqlite3.connect("controle_gastos.db")
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela_transacoes():
    conexao = conexao_banco()
    cursor = conexao.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transacoes (
            id_transacao INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT,
            categoria TEXT,
            valor REAL,
            data TEXT,
            descricao TEXT,
            forma_pagamento TEXT,
            ativa INTEGER DEFAULT 1
        )
    ''')

    conexao.commit()
    conexao.close()


def criar_tabela_transacoes_mensais():
    conexao = conexao_banco()
    cursor = conexao.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transacoes_mensais (
            id_transacao_mensal INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT,
            categoria TEXT,
            valor REAL,
            dia_vencimento INTEGER,
            data_fim TEXT,
            descricao TEXT,
            forma_pagamento TEXT,
            ativa INTEGER DEFAULT 1
        )
    ''')

    conexao.commit()
    conexao.close()


def adicionar_transacao(transacao):
    conexao = conexao_banco()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO transacoes (tipo, categoria, valor, data, descricao, forma_pagamento, ativa)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (transacao.tipo, transacao.categoria, transacao.valor, transacao.data, transacao.descricao, transacao.forma_pagamento, transacao.ativa))
    conexao.commit()
    conexao.close()

def adicionar_transacao_mensal(transacao):
    conexao = conexao_banco()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO transacoes_mensais (tipo, categoria, valor, dia_vencimento, data_fim, descricao, forma_pagamento, ativa)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (transacao.tipo, transacao.categoria, transacao.valor, transacao.dia_vencimento, transacao.data_fim, transacao.descricao, transacao.forma_pagamento, transacao.ativa))
    conexao.commit()
    conexao.close()

def listar_transacoes(tabela, tipo=None, categoria=None, forma_pagamento=None, data_inicio=None, data_fim=None):
    conexao = conexao_banco()
    cursor = conexao.cursor()
    if tipo:
        cursor.execute('SELECT * FROM {} WHERE tipo = ?'.format(tabela), (tipo,))
    elif categoria:
        cursor.execute('SELECT * FROM {} WHERE categoria = ?'.format(tabela), (categoria,))
    elif forma_pagamento:
        cursor.execute('SELECT * FROM {} WHERE forma_pagamento = ?'.format(tabela), (forma_pagamento,))
    elif data_inicio and data_fim:
        cursor.execute('SELECT * FROM {} WHERE data >= ? AND data <= ?'.format(tabela), (data_inicio, data_fim))
    else:
        cursor.execute('SELECT * FROM {}'.format(tabela))
    transacoes = cursor.fetchall()
    conexao.close()
    return [dict(transacao) for transacao in transacoes]


def excluir_transacao(tabela, id_transacao=None, id_transacao_mensal=None):
    conexao = conexao_banco()
    cursor = conexao.cursor()
    if id_transacao is not None:
        cursor.execute('DELETE FROM {} WHERE id_transacao = ?'.format(tabela), (id_transacao,))
    elif id_transacao_mensal is not None:
        cursor.execute('DELETE FROM {} WHERE id_transacao_mensal = ?'.format(tabela), (id_transacao_mensal,))
    conexao.commit()
    conexao.close()