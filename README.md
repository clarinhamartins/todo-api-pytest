# 📋 To-Do List API & Testes Automatizados com Pytest

<div align="center">

![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-9.2+-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

**Atividades Práticas — Programação para Internet II**  
Desenvolvimento da API REST de Gerenciamento de Tarefas (*To-Do List*) e Suíte de Testes Automatizados com Pytest

</div>

---

## 👥 Integrantes

| Nome | Participação |
|------|--------------|
| 🎓 Antonio Carlos Gomes | Desenvolvimento da API base e integração do projeto |
| 🎓 Maria Clara Almeida Martins | Desenvolvimento da API base e suíte de testes automatizados com Pytest |
| 🎓 Douglas Leone Cunha Pinheiro | Desenvolvimento da API base e validação de requisitos |

---

## 📚 Contexto Acadêmico

| Campo | Informação |
|-------|------------|
| **Disciplina** | Programação para Internet II |
| **Professor** | Jonathas Jivago |
| **Atividades** | 1. Desenvolvimento de API REST (To-Do List)<br>2. Testes Automatizados com Pytest |
| **Modalidade** | Trio |

---

## 🎯 Objetivos

1. **Parte 1 — API REST (FastAPI):** construir uma API para gerenciamento de tarefas (*To-Do List*), aplicando métodos HTTP (`GET`, `POST`, `PUT`, `DELETE`), parâmetros de rota, *Query Parameters*, filtragem, ordenação, paginação e consulta por período.
2. **Parte 2 — Testes Automatizados (Pytest):** desenvolver testes automatizados utilizando **Pytest** e o **`TestClient`** do FastAPI para validar endpoints, regras de negócio, filtros, ordenação e tratamento de erros.

---

## 🗂️ Parte 1 — Modelo de Dados e Endpoints da API

### Modelo de uma Tarefa

```json
{
    "id": 1,
    "titulo": "Estudar FastAPI",
    "descricao": "Revisar criação de APIs REST",
    "concluida": false,
    "tags": ["python", "fastapi", "backend"],
    "data_criacao": "2026-09-09T08:30:00",
    "data_atualizacao": "2026-09-09T08:30:00"
}
```

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | `int` | Identificador único, gerado automaticamente |
| `titulo` | `string` | Título da tarefa |
| `descricao` | `string` | Descrição detalhada da tarefa |
| `concluida` | `boolean` | Status de conclusão (`false` na criação) |
| `tags` | `list[string]` | Etiquetas associadas à tarefa |
| `data_criacao` | `datetime` | Data/hora de criação — preenchida automaticamente |
| `data_atualizacao` | `datetime` | Data/hora da última atualização — atualizada automaticamente |

### Endpoints Obrigatórios

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/tarefas` | Cria uma nova tarefa (`201 Created`), gerando `id`, `concluida=false`, `data_criacao` e `data_atualizacao` |
| `GET` | `/tarefas` | Lista tarefas com paginação, filtros, ordenação e período |
| `GET` | `/tarefas/{id}` | Consulta uma tarefa pelo ID (`200 OK` ou `404 Not Found`) |
| `PUT` | `/tarefas/{id}` | Atualiza os dados da tarefa e renova `data_atualizacao` (`200 OK` ou `404 Not Found`) |
| `DELETE` | `/tarefas/{id}` | Remove uma tarefa pelo ID (`204 No Content` ou `404 Not Found`) |

### Query Parameters (`GET /tarefas`)

| Categoria | Parâmetro | Descrição | Exemplo |
|-----------|-----------|-----------|---------|
| **Filtro** | `concluida` | Filtra por status (`true` / `false`) | `?concluida=false` |
| **Filtro** | `tag` | Filtra por etiqueta associada | `?tag=python` |
| **Filtro** | `titulo` | Busca parcial no título | `?titulo=python` |
| **Período** | `data_inicio` / `data_fim` | Filtra tarefas criadas no intervalo (`YYYY-MM-DD`) | `?data_inicio=2026-09-01&data_fim=2026-09-09` |
| **Ordenação** | `ordenar_por` | Campo: `id`, `titulo`, `data_criacao`, `data_atualizacao` | `?ordenar_por=data_criacao` |
| **Ordenação** | `ordem` | Direção: `asc` ou `desc` | `&ordem=desc` |
| **Paginação** | `pagina` / `limite` | Página desejada e máximo de itens por página | `?pagina=1&limite=10` |

---

## 🧪 Parte 2 — Testes Automatizados com Pytest

Os testes estão organizados em `tests/conftest.py` e `tests/test_tarefas.py`, utilizando o `TestClient` do FastAPI sem necessidade de iniciar um servidor externo.

### Fixtures (`tests/conftest.py`)
- `limpar_banco` (`autouse=True`): limpa o banco em memória antes e depois de cada teste para garantir isolamento
- `client`: instância do `TestClient` do FastAPI
- `dados_tarefa_valida`: payload reutilizável para criação de tarefas
- `tarefa_criada`: cria uma tarefa padrão na API para uso nos testes
- `tarefas_cadastradas`: popula a API com múltiplas tarefas variadas para testes de listagem, filtros e ordenação

### Cenários Validados (`tests/test_tarefas.py`)

| Grupo | Endpoint(s) | O que é testado |
|-------|-------------|-----------------|
| **Criação** | `POST /tarefas` | Status `201`, campos obrigatórios, ID sequencial automático, `concluida = false`, timestamps automáticos, múltiplas tags e erro `422` sem título |
| **Consulta** | `GET /tarefas`, `GET /tarefas/{id}` | Listagem vazia, listagem completa, quantidade e campos retornados, busca por ID e `404` para ID inexistente |
| **Atualização** | `PUT /tarefas/{id}` | Alteração de título/descrição, mudança para `concluida = true`, atualização de tags, preservação de `data_criacao`, atualização de `data_atualizacao` e `404` |
| **Exclusão** | `DELETE /tarefas/{id}` | Exclusão de tarefa existente, remoção da listagem, `404` ao consultar após excluir e `404` para ID inexistente |
| **Filtros** | `GET /tarefas?...` | `concluida=true`, `concluida=false`, `tag=python`, `titulo=python` (com e sem resultados), paginação, consulta por período, combinação de filtros e filtro + ordenação |
| **Ordenação** | `GET /tarefas?ordenar_por=...&ordem=...` | Ordenação `asc` e `desc` por `data_criacao`, `data_atualizacao`, `titulo` e `id` |
| **Erros e Validação** | Todos | Tipo inválido no campo `concluida` (`422`), filtro booleano inválido (`422`) e parâmetros de ordenação inválidos (`422`) |

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| [Python 3.14+](https://www.python.org/) | Linguagem de programação |
| [FastAPI](https://fastapi.tiangolo.com/) | Framework para construção da API REST |
| [Pydantic](https://docs.pydantic.dev/) | Validação e serialização dos dados |
| [Pytest](https://docs.pytest.org/) | Framework de testes automatizados |
| [HTTPX](https://www.python-httpx.org/) | Cliente HTTP utilizado pelo `TestClient` do FastAPI |
| [uv](https://docs.astral.sh/uv/) | Gerenciador de pacotes e ambientes virtuais |

---

## ⚙️ Como Executar o Projeto

### Pré-requisitos

- Python 3.14 ou superior instalado
- `uv` instalado no terminal

### Instalação das dependências

```bash
git clone https://github.com/clarinhamartins/todo-api-pytest.git
cd todo-api-pytest
uv sync
```

### Executar os testes automatizados

```bash
uv run pytest -v
```

### Executar a API localmente

```bash
uv run fastapi dev src/main.py
```

A API estará disponível em **http://127.0.0.1:8000** (documentação interativa em `/docs` e `/redoc`).

---

## 📁 Estrutura do Projeto

```text
todo-api-pytest/
├── src/
│   ├── main.py              # Rotas e lógica da API To-Do List
│   └── schemas.py           # Modelos Pydantic (schemas de entrada e saída)
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Fixtures do Pytest (TestClient e massa de dados)
│   └── test_tarefas.py      # Suíte de testes automatizados dos endpoints
├── .gitignore               # Arquivos ignorados pelo Git
├── pyproject.toml           # Dependências e configuração do Pytest
├── README.md                # Documentação unificada das duas atividades
└── uv.lock                  # Lockfile de dependências do uv
```

---

<div align="center">

Desenvolvido para fins acadêmicos — **Programação para Internet II**

</div>
