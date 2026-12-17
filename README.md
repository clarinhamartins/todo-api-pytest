# Testes Automatizados com Pytest — API To-Do List (FastAPI)

Continuação do projeto **To-Do List API** (`todo-list-api-jivago`), com a implementação da suíte de testes automatizados utilizando **Pytest** e o **TestClient** do **FastAPI**.

---

## Informações Acadêmicas

- **Aluna:** Maria Clara Almeida Martins
- **Professor:** Jonathas Jivago
- **Disciplina:** Programação para Internet II

---

## Tecnologias Utilizadas

- **Python 3.14+**
- **FastAPI**
- **Pydantic**
- **Pytest**
- **HTTPX** (`TestClient`)
- **uv** (gerenciamento de dependências e ambiente virtual)

---

## Estrutura do Projeto

```text
todo-api-pytest/
├── main.py
├── schemas.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_tarefas.py
├── .gitignore
├── pyproject.toml
├── README.md
└── uv.lock
```

---

## Como Executar

### 1. Instalar as dependências

```bash
uv sync
```

### 2. Executar os testes automatizados

```bash
uv run pytest -v
```

### 3. Executar a API localmente (opcional)

```bash
uv run fastapi dev main.py
```

---

## Endpoints da API

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `POST` | `/tarefas` | Cria uma nova tarefa (`201 Created`) |
| `GET` | `/tarefas` | Lista tarefas com paginação, filtros (`concluida`, `tag`, `titulo`, `data_inicio`, `data_fim`) e ordenação (`ordenar_por`, `ordem`) |
| `GET` | `/tarefas/{id}` | Consulta uma tarefa pelo ID (`200 OK` ou `404 Not Found`) |
| `PUT` | `/tarefas/{id}` | Atualiza título, descrição, status de conclusão e tags (`200 OK` ou `404 Not Found`) |
| `DELETE` | `/tarefas/{id}` | Remove uma tarefa existente (`200 OK` ou `404 Not Found`) |

---

## Cobertura dos Testes

Os testes estão organizados em `tests/conftest.py` (fixtures reutilizáveis e isolamento do banco em memória) e `tests/test_tarefas.py`:

- **Criação (`POST /tarefas`):** dados válidos, geração automática de ID, estado inicial `concluida = false`, timestamps automáticos, múltiplas tags e rejeição de tarefa sem título.
- **Consulta (`GET /tarefas` e `GET /tarefas/{id}`):** listagem vazia, listagem completa, validação dos campos obrigatórios, consulta por ID e retorno `404` para ID inexistente.
- **Atualização (`PUT /tarefas/{id}`):** atualização de título/descrição, conclusão da tarefa, atualização de tags, preservação de `data_criacao`, atualização de `data_atualizacao` e erro `404`.
- **Exclusão (`DELETE /tarefas/{id}`):** remoção da tarefa, verificação na listagem, retorno `404` após exclusão e tentativa de exclusão inexistente.
- **Filtros e Ordenação (`GET /tarefas`):** filtros por `concluida`, `tag`, `titulo` (com e sem resultados), combinação de filtros com ordenação e ordenação `asc`/`desc` por `data_criacao`, `data_atualizacao`, `titulo` e `id`.
- **Validação e Erros:** tipos inválidos em `concluida` e parâmetros de ordenação inválidos (`422 Unprocessable Entity`).
