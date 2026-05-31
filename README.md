# Assistente de Controle de Gastos

Projeto pessoal desenvolvido em Python com o objetivo de construir, aos poucos, um sistema completo de controle financeiro pessoal.

A ideia principal do projeto é evoluir de uma base simples no terminal para uma aplicação mais completa, com banco de dados, interface web, dashboard financeiro, relatórios, aplicativo desktop/mobile e futuramente um assistente com inteligência artificial para análise e recomendações financeiras.

## Objetivo do projeto

O objetivo deste projeto é criar uma ferramenta de controle financeiro que permita ao usuário registrar receitas, despesas e transações recorrentes, visualizar sua situação financeira atual e receber análises sobre seus gastos.

Além disso, o projeto também tem como foco o aprendizado prático de desenvolvimento de software, passando por conceitos como:

- Programação orientada a objetos
- Organização de código
- Banco de dados SQLite
- CRUD
- Regras de negócio
- Separação de responsabilidades
- APIs
- Interface web
- Dashboards
- Futuramente, integração com IA

## Estado atual do projeto

A versão atual é uma base funcional em Python, executada via terminal, com persistência em banco de dados SQLite.

Nesta etapa, o foco foi criar o núcleo do sistema financeiro, incluindo o cadastro e gerenciamento de transações comuns e transações mensais.

## Funcionalidades atuais

### Transações comuns

- Adicionar transação
- Listar transações
- Excluir transação
- Listar receitas
- Listar despesas
- Filtrar por categoria
- Filtrar por forma de pagamento
- Filtrar por período/data
- Mostrar resumo financeiro
- Calcular total de receitas
- Calcular total de despesas
- Calcular saldo
- Ranking de categorias de despesas
- Ranking de categorias de receitas

### Transações mensais

- Adicionar transação mensal
- Listar transações mensais
- Excluir transação mensal
- Listar receitas mensais
- Listar despesas mensais
- Filtrar mensal por categoria
- Filtrar mensal por forma de pagamento
- Calcular previsão mensal
- Mostrar resumo mensal

### Banco de dados

- Persistência com SQLite
- Tabela para transações comuns
- Tabela para transações mensais
- Exclusão lógica usando campo `ativa`
- Retorno dos dados em formato de dicionário para facilitar a futura criação de API

## Tecnologias utilizadas

- Python
- SQLite
- Programação orientada a objetos

## Estrutura atual do projeto

```txt
assistente-controle-gastos/
│
├── main.py
├── database.py
├── controle_transacao.py
├── controle_transacao_mensal.py
├── transacao.py
├── transacao_mensal.py
└── controle_gastos.db