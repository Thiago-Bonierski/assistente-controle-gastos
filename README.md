# Assistente de Controle de Gastos

Sistema de controle financeiro pessoal desenvolvido em Python, com persistência de dados em SQLite.

O projeto nasceu como um estudo prático para criar uma aplicação capaz de registrar, organizar e analisar receitas, despesas e transações mensais. A versão atual funciona pelo terminal e serve como base para futuras evoluções, como API, interface web, dashboard financeiro e assistente com IA.

---

## Objetivo

O objetivo do projeto é construir, aos poucos, um sistema financeiro pessoal completo.

Nesta primeira fase, o foco está em criar o núcleo do sistema:

- Cadastro de transações
- Persistência em banco de dados
- Cálculo de receitas e despesas
- Resumos financeiros
- Filtros
- Rankings por categoria
- Controle de transações mensais

Futuramente, o projeto será evoluído para uma aplicação mais completa, com interface visual e recursos inteligentes de análise financeira.

---

## Status do projeto

**Versão atual:** base funcional em terminal.

Atualmente, o sistema já possui:

- Estrutura com classes
- Separação entre controle, banco de dados e entidades
- Banco SQLite
- Transações comuns
- Transações mensais
- Resumos e filtros financeiros

Esta versão ainda não representa o produto final, mas sim a fundação do sistema.

---

## Funcionalidades atuais

### Transações comuns

O sistema permite gerenciar transações financeiras que já aconteceram.

Funcionalidades disponíveis:

- Adicionar transação
- Listar transações
- Excluir transação
- Listar receitas
- Listar despesas
- Filtrar por categoria
- Filtrar por forma de pagamento
- Filtrar por período
- Mostrar resumo financeiro
- Calcular saldo
- Ranking de categorias de despesas
- Ranking de categorias de receitas

Cada transação comum possui:

- Tipo
- Categoria
- Valor
- Data
- Descrição
- Forma de pagamento
- Status ativo/inativo

---

### Transações mensais

O sistema também permite cadastrar transações recorrentes, como salário, aluguel, internet, academia, assinaturas e outros compromissos mensais.

Funcionalidades disponíveis:

- Adicionar transação mensal
- Listar transações mensais
- Excluir transação mensal
- Listar receitas mensais
- Listar despesas mensais
- Filtrar mensal por categoria
- Filtrar mensal por forma de pagamento
- Calcular previsão mensal
- Mostrar resumo mensal

Cada transação mensal possui:

- Tipo
- Categoria
- Valor
- Dia de vencimento
- Data final
- Descrição
- Forma de pagamento
- Status ativo/inativo

---

## Banco de dados

O projeto utiliza SQLite para persistência dos dados.

Atualmente existem duas tabelas principais:

```txt
transacoes
transacoes_mensais
```

A tabela `transacoes` armazena receitas e despesas comuns.

A tabela `transacoes_mensais` armazena receitas e despesas recorrentes.

O sistema também utiliza exclusão lógica por meio do campo `ativa`, permitindo marcar uma transação como inativa sem removê-la definitivamente do banco.

***

## Tecnologias utilizadas

* Python
* SQLite
* Programação Orientada a Objetos
* Git/GitHub

***

## Estrutura do projeto

```txt
assistente-controle-gastos/
│
├── main.py
├── database.py
├── controle_transacao.py
├── controle_transacao_mensal.py
├── transacao.py
├── transacao_mensal.py
├── .gitignore
└── README.md
```

### Descrição dos arquivos

```txt
main.py
```

Arquivo principal da aplicação. Responsável pelo menu no terminal e interação com o usuário.

```txt
database.py
```

Responsável pela conexão com o SQLite, criação das tabelas e operações no banco de dados.

```txt
controle_transacao.py
```

Contém as regras de negócio das transações comuns.

```txt
controle_transacao_mensal.py
```

Contém as regras de negócio das transações mensais.

```txt
transacao.py
```

Classe que representa uma transação comum.

```txt
transacao_mensal.py
```

Classe que representa uma transação mensal/recorrente.

***

## Como executar o projeto

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

Acesse a pasta do projeto:

```bash
cd seu-repositorio
```

Execute o arquivo principal:

```bash
python main.py
```

***

## Exemplo de uso

Ao executar o sistema, o usuário acessa um menu no terminal com opções como:

```txt
1. Adicionar transação
2. Listar transações
3. Excluir transação
4. Mostrar resumo financeiro
5. Listar receitas
6. Listar despesas
7. Filtrar por categoria
8. Filtrar por forma de pagamento
9. Filtrar por data
10. Ranking de categorias de despesas
11. Ranking de categorias de receitas
```

Também existem opções para transações mensais:

```txt
1.1. Adicionar transação mensal
1.2. Listar transações mensais
1.3. Excluir transação mensal
1.4. Listar receitas mensais
1.5. Listar despesas mensais
1.6. Filtrar mensal por categoria
1.7. Filtrar mensal por forma de pagamento
1.8. Previsão mensal
1.9. Mostrar resumo mensal
```

***

## Próximas melhorias planejadas

### Refatoração

* Melhorar a organização do `main.py`
* Criar funções auxiliares para exibição de dados
* Reduzir repetição de código
* Padronizar retornos dos métodos
* Melhorar tratamento de erros e validações

### API

A próxima grande etapa será transformar o sistema em uma API usando FastAPI.

Rotas planejadas:

```txt
GET /transacoes
POST /transacoes
DELETE /transacoes/{id}

GET /transacoes-mensais
POST /transacoes-mensais
DELETE /transacoes-mensais/{id}

GET /resumo
GET /ranking/despesas
GET /ranking/receitas
```

### Interface Web

Após a API, o projeto será evoluído para uma interface web com:

* Formulário de cadastro de transações
* Listagem de dados
* Filtros
* Cards de resumo financeiro
* Dashboard inicial

### Dashboard financeiro

Funcionalidades planejadas:

* Gráfico de despesas por categoria
* Gráfico de receitas por categoria
* Evolução mensal
* Comparação entre meses
* Saldo atual
* Previsão mensal
* Indicadores financeiros

### Assistente com IA

No futuro, o projeto terá um assistente com inteligência artificial para ajudar na análise dos dados financeiros.

A ideia é que o assistente consiga:

* Identificar categorias com excesso de gastos
* Analisar padrões de consumo
* Comparar receitas e despesas
* Sugerir pontos de economia
* Explicar a situação financeira atual
* Apoiar decisões de organização financeira pessoal

O assistente será usado como uma ferramenta educativa e de apoio, não como consultoria financeira profissional.

***

## Visão final do projeto

A visão final é transformar este sistema em uma plataforma de controle financeiro pessoal com:

* Backend em Python
* API
* Banco de dados
* Interface web
* Dashboard visual
* Relatórios financeiros
* Assistente com IA
* Possível versão desktop
* Possível versão mobile

***

## Aprendizados envolvidos

Este projeto está sendo desenvolvido com foco em aprendizado prático.

Principais conceitos trabalhados:

* Programação em Python
* Orientação a objetos
* SQLite
* CRUD
* Separação de responsabilidades
* Organização de projeto
* Persistência de dados
* Regras de negócio
* Preparação para API e frontend

***

## Autor

Desenvolvido por **Thiago Henrique Bonierski** como projeto pessoal de estudo e portfólio.

***

## Licença

Este projeto ainda não possui uma licença definida.