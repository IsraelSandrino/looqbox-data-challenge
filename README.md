# Looqbox Data Challenge

Projeto desenvolvido para resolver o desafio técnico da Looqbox usando MySQL, Python, pandas, numpy, seaborn, matplotlib e SQLAlchemy.

O objetivo deste repositório foi organizar toda a resolução em um fluxo claro, reproduzivel e fácil de apresentar no GitHub: exploração do banco, escrita das queries, criação de funções reutilizaveis, geração das visualizações e consolidação final do material.

## Visão geral

O desafio foi executado em etapas:

1. Criação de um notebook inicial apenas como estrutura de organização.
2. Exploração do banco de dados via DBeaver.
3. Resolução das 3 questões SQL.
4. Criação de uma função dinâmica em Python para consulta flexivel da tabela `data_product_sales`.
5. Recriação da tabela visual pedida na seção 5 usando as queries prontas do desafio.
6. Construção de uma visualização autoral com a tabela `IMDB_movies`.
7. Consolidação dos resultados para entrega final.

## Estrutura do projeto

```text
.
├── README.md
├── requirements.txt
├── .env
├── .gitignore
├── description-challenge.md
├── notebooks/
│   ├── looqbox_data_challenge_starter.ipynb
│   └── looqbox_data_challenge.ipynb
├── sql/
│   ├── answer_3_questions.sql
│   └── recreate_table.sql
├── scripts/
│   ├── sql_1.py
│   ├── sql_2.py
│   ├── sql_3.py
│   ├── dynamic_function.py
│   ├── recreate_table.py
│   ├── authoral_visualization.py
│   └── utils/
│       └── db_connection.py
└── assets/
    ├── table_visualization.png
    └── authoral_visualization.png
```

## Stack utilizada

- MySQL
- Python
- pandas
- numpy
- SQLAlchemy
- python-dotenv
- seaborn
- matplotlib
- Jupyter Notebook

## Pré-requisitos

Antes de executar o projeto, configure o arquivo `.env` com as credenciais do banco de dados:

- `IP`
- `USER`
- `PASSWORD`
- `SCHEMA`

O projeto foi estruturado para ler essas variáveis e montar a conexão com o banco diretamente no código Python.

## Ordem de execução do desafio

### 1. Criação do notebook base

O ponto de partida foi o arquivo [looqbox_data_challenge_starter.ipynb](notebooks/looqbox_data_challenge_starter.ipynb), criado apenas como um esqueleto de organização do desafio utilizando `ChatGPT`.

Esse notebook não continha a solução em si. Ele serviu para separar o trabalho por seções e manter a sequência do desafio clara desde o início.

### 2. Exploração do banco no DBeaver

Depois do notebook inicial, a base de dados foi conectada ao DBeaver para facilitar a exploração das tabelas e o entendimento do schema.

Essa etapa foi importante para:

- identificar as tabelas principais;
- validar relacionamentos entre elas;
- entender quais colunas seriam relevantes para cada seção;
- escrever as queries SQL com mais segurança.

### 3. Conexao reutilizavel com o banco

Para evitar repetição de código, foi criada a função de conexão em [db_connection.py](scripts/utils/db_connection.py).

Esse arquivo centraliza a leitura das credenciais do `.env` e a criação do engine com SQLAlchemy, permitindo reaproveitamento em todos os scripts do projeto.

### 4. Resolução das 3 questões SQL

Com a estrutura do banco compreendida, as três perguntas SQL do desafio foram resolvidas em sequência:

- Seção 1: 10 produtos mais caros da empresa;
- Seção 2: seções dos departamentos `BEBIDAS` e `PADARIA`;
- Seção 3: total de vendas por Business Area no primeiro trimestre de 2019.

As queries foram reunidas no arquivo [answer_3_questions.sql](sql/answer_3_questions.sql) e depois distribuídas também em scripts Python reutilizaveis:

- [sql_1.py](scripts/sql_1.py)
- [sql_2.py](scripts/sql_2.py)
- [sql_3.py](scripts/sql_3.py)

### 5. Função dinâmica da Seção 4

A resolução da seção 4 foi implementada em [dynamic_function.py](scripts/dynamic_function.py).

Essa função foi criada para consultar a tabela `data_product_sales` de forma flexivel, aceitando:

- `product_code`
- `store_code`
- `date`

Principais características:

- aplica filtros apenas quando os parâmetros são informados;
- valida se os campos numéricos são inteiros;
- valida o formato da data no padrão `YYYY-MM-DD`;
- garante que a data inicial não seja maior que a final;
- sempre retorna um `DataFrame`, mesmo quando o resultado fica vazio.

O script também inclui testes de exemplo para demonstrar o comportamento da função em diferentes cenários.

### 6. Visualização baseada nas queries prontas

A seção 5 foi construída a partir das queries prontas fornecidas no desafio.

Antes de codificar a solução final em Python, a estrutura da tabela foi reconstruída para entender a origem dos dados e o cálculo do indicador solicitado.

O fluxo principal ficou assim:

1. leitura das queries prontas;
2. junção das tabelas `data_store_cad` e `data_store_sales`;
3. filtro do período entre `2019-10-01` e `2019-12-31`;
4. cálculo do `TM` como `SUM(SALES_VALUE) / SUM(SALES_QTY)`;
5. montagem da tabela final com as colunas `Loja`, `Categoria` e `TM`;
6. renderização do visual com `seaborn` e `matplotlib`.

O código está em [recreate_table.py](scripts/recreate_table.py) e a referência em SQL está em [recreate_table.sql](sql/recreate_table.sql).

O resultado visual também está disponível em [table_visualization.png](assets/table_visualization.png).

### 7. Visualização autoral com `IMDB_movies`

Por fim, foi criada uma visualização autoral usando a tabela `IMDB_movies` em [authoral_visualization.py](scripts/authoral_visualization.py).

A escolha foi um gráfico de dispersão com bolhas por gênero, usando:

- eixo X: nota média;
- eixo Y: receita mediana;
- tamanho da bolha: quantidade de filmes no gênero.

Essa abordagem permite comparar, em um único visual:

- quais gêneros têm melhor avaliação média;
- quais gêneros têm maior retorno financeiro mediano;
- quais gêneros aparecem com mais frequência na base.

O visual final foi salvo em [authoral_visualization.png](assets/authoral_visualization.png).

## Como executar o projeto

Clique em [Looqbox Data Challenge](https://github.com/looqbox/data-challenge) para ir até ao `github` com o desafio.

1. Crie e ative um ambiente virtual, se desejar.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure o arquivo `.env` com as credenciais do banco.
4. Execute os scripts conforme a necessidade:

```bash
python scripts/sql_1.py
python scripts/sql_2.py
python scripts/sql_3.py
python scripts/dynamic_function.py
python scripts/recreate_table.py
python scripts/authoral_visualization.py
```

5. Abra os notebooks em [notebooks/looqbox_data_challenge_starter.ipynb](notebooks/looqbox_data_challenge_starter.ipynb) e [notebooks/looqbox_data_challenge.ipynb](notebooks/looqbox_data_challenge.ipynb) para acompanhar a execução em formato mais narrativo.

## Entrega

O projeto foi estruturado para atender ao formato pedido no desafio:

- código SQL e Python organizado por seção;
- resultado reproduzivel a partir do banco de dados;
- visualizações geradas em Python;
- material pronto para consolidação em PDF, com código e resultados.
