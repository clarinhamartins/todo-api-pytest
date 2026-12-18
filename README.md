# 🧪 To-Do List API — Testes Automatizados com Pytest

<div align="center">

![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-9.2+-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

**Atividade Prática — Programação para Internet II**  
Suíte de Testes Automatizados com Pytest e `TestClient` (FastAPI) para a API de Gerenciamento de Tarefas

</div>

---

## 👥 Integrantes

| Nome | Participação |
|------|--------------|
| 🎓 Antonio Carlos Gomes | Desenvolvimento da API base e integração do projeto |
| 🎓 Maria Clara Almeida Martins | Desenvolvimento da suíte de testes automatizados com Pytest |
| 🎓 Douglas Leone Cunha Pinheiro | Desenvolvimento da API base e validação de requisitos |

---

## 📚 Contexto Acadêmico

| Campo | Informação |
|-------|------------|
| **Disciplina** | Programação para Internet II |
| **Professor** | Jonathas Jivago |
| **Atividade** | Atividade Prática — Testes Automatizados com Pytest |
| **Modalidade** | Trio |

---

## 🎯 Objetivo

Desenvolver **testes automatizados** para a API REST de gerenciamento de tarefas (*To-Do List*), utilizando o **Pytest** e o **`TestClient` do FastAPI**, garantindo que:

- Todos os endpoints (`POST`, `GET`, `PUT`, `DELETE`) funcionem conforme o esperado
- As regras de negócio (ID automático, status inicial `concluida = false`, datas de criação e atualização) sejam respeitadas
- Os filtros individuais e combinados, além da ordenação (`asc` e `desc`), retornem os resultados corretos
- Requisições inválidas e recursos inexistentes retornem os códigos HTTP e mensagens de erro adequados

---

## 🧪 Cobertura dos Testes

Os testes estão organizados em `tests/conftest.py` e `tests/test_tarefas.py`:

### 1. Fixtures (`tests/conftest.py`)
- `limpar_banco` (`autouse=True`): garante o isolamento entre testes limpando o banco em memória antes e depois de cada execução
- `client`: instância do `TestClient` do FastAPI
- `dados_tarefa_valida`: payload reutilizável para criação de tarefas
- `tarefa_criada`: cria uma tarefa padrão na API para testes unitários
- `tarefas_cadastradas`: popula a API com múltiplas tarefas variadas para testes de listagem, filtros e ordenação

### 2. Cenários Validados (`tests/test_tarefas.py`)

| Grupo | Endpoint(s) | O que é testado |
|-------|-------------|-----------------|
| **Criação** | `POST /tarefas` | Status `201`, campos obrigatórios, ID sequencial automático, `concluida = false`, timestamps automáticos, múltiplas tags e rejeição sem título (`422`) |
| **Consulta** | `GET /tarefas`, `GET /tarefas/{id}` | Listagem vazia, listagem completa, quantidade e campos retornados, busca por ID e erro `404` para ID inexistente |
| **Atualização** | `PUT /tarefas/{id}` | Alteração de título e descrição, mudança para `concluida = true`, atualização de tags, preservação de `data_criacao`, atualização de `data_atualizacao` e erro `404` |
| **Exclusão** | `DELETE /tarefas/{id}` | Exclusão de tarefa existente, remoção da listagem, `404` ao consultar após excluir e `404` para ID inexistente |
| **Filtros** | `GET /tarefas?...` | `concluida=true`, `concluida=false`, `tag=python`, `titulo=python` (casos com e sem resultados), combinação de filtros e filtro + ordenação |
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

### Executar a API localmente (opcional)

```bash
uv run fastapi dev src/main.py
```

A API estará disponível em **http://127.0.0.1:8000** (e a documentação interativa em `/docs`).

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
├── README.md                # Documentação do projeto
└── uv.lock                  # Lockfile de dependências do uv
```

---

<div align="center">

Desenvolvido para fins acadêmicos — **Programação para Internet II**

</div>
