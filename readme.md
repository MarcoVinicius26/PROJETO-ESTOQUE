# Sistema de Controle de Estoque (CLI)

Sistema de gerenciamento de estoque desenvolvido em  *Python* para linha de comando, com operações completas de *CRUD*, regras de integridade de dados, relatórios gerenciais e persistência automática em arquivo *JSON*.

## Funcionalidades

- Cadastro de Produtos: Adiciona novos itens ao inventário com validação contra nomes duplicados (ignorando diferenças entre maiúsculas, minúsculas e espaços extras).
- Listagem Tabular: Exibe todos os produtos cadastrados em tabela alinhada no terminal com nome, preço unitário e quantidade.
- Busca Flexível: Localiza produtos pelo nome de forma insensível a letras maiúsculas/minúsculas e espaços nas pontas (`.strip().lower()`).
- Movimentação de Estoque (Entrada/Saída): Atualiza o saldo de unidades com trava de regra de negócio que impede saldo negativo.
- Remoção de Produtos: Exclui itens do cadastro e atualiza o armazenamento imediatamente.
- Relatório Gerencial: Calcula o total de produtos distintos, a soma total de unidades, o valor financeiro total do estoque e alerta itens com estoque baixo (abaixo de 5 unidades).
- Persistência em JSON: Salva e carrega automaticamente os dados no arquivo `estoque.json`, mantendo o histórico entre execuções.
- Tratamento de Erros: Valida entradas numéricas com `try/except ValueError` para evitar interrupções inesperadas durante o uso.

## Tecnologias Utilizadas

- Python 3
- Biblioteca padrão `json` (sem dependências externas)

## Estrutura do Projeto

```text
projeto-estoque/
├── estoque.py      # Código principal com funções de negócio e menu interativo
├── estoque.json    # Base de dados gerada automaticamente na primeira operação
└── README.md       # Documentação do projeto
```

## Como Executar

1. Clone este repositório ou baixe os arquivos para sua máquina:
   ```bash
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
   ```
2. Acesse a pasta do projeto pelo terminal:
   ```bash
   cd seu-repositorio
   ```
3. Execute o script principal:
   ```bash
   python estoque.py
   ```

## Menu Interativo

```text
1 - Exibir relatório completo
2 - Cadastrar novo produto
3 - Buscar produto
4 - Atualizar quantidade (entrada/saída)
5 - Remover produto
6 - Listar todos os produtos
0 - Sair
```
