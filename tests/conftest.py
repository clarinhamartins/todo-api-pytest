import time
import pytest
from fastapi.testclient import TestClient

from main import app, banco


@pytest.fixture(autouse=True)
def limpar_banco():
    """Garante isolamento entre os testes limpando o banco em memória antes e depois."""
    banco.clear()
    yield
    banco.clear()


@pytest.fixture
def client() -> TestClient:
    """Instância do TestClient do FastAPI para requisições HTTP em memória."""
    return TestClient(app)


@pytest.fixture
def dados_tarefa_valida() -> dict:
    """Payload padrão reutilizável para criação de tarefa válida."""
    return {
        "titulo": "Estudar Pytest com FastAPI",
        "descricao": "Implementar testes automatizados para a API de tarefas",
        "tags": ["python", "pytest", "fastapi"],
    }


@pytest.fixture
def tarefa_criada(client: TestClient, dados_tarefa_valida: dict) -> dict:
    """Cria uma tarefa na API e retorna o objeto da tarefa criada."""
    response = client.post("/tarefas", json=dados_tarefa_valida)
    assert response.status_code == 201
    return response.json()["tarefa"]


@pytest.fixture
def tarefas_cadastradas(client: TestClient) -> list[dict]:
    """Popula a API com um conjunto variado de tarefas para testes de consulta, filtro e ordenação."""
    payloads = [
        {
            "titulo": "Aprender Python básico",
            "descricao": "Revisar tipos e funções",
            "tags": ["python", "estudos"],
        },
        {
            "titulo": "Configurar FastAPI e Pytest",
            "descricao": "Criar fixtures no conftest.py",
            "tags": ["python", "fastapi", "testes"],
        },
        {
            "titulo": "Comprar café",
            "descricao": "Passar no mercado",
            "tags": ["casa"],
        },
        {
            "titulo": "Documentar endpoints REST",
            "descricao": "Escrever README do projeto",
            "tags": ["docs", "fastapi"],
        },
    ]

    criadas = []
    for item in payloads:
        time.sleep(0.01)  # Garante timestamps distintos para ordenação determinística
        resp = client.post("/tarefas", json=item)
        assert resp.status_code == 201
        criadas.append(resp.json()["tarefa"])

    # Marca a primeira e a terceira tarefas como concluídas (em momentos distintos)
    for idx in (0, 2):
        time.sleep(0.01)
        t = criadas[idx]
        resp_upd = client.put(
            f"/tarefas/{t['id']}",
            json={
                "titulo": t["titulo"],
                "descricao": t["descricao"],
                "concluida": True,
                "tags": t["tags"],
            },
        )
        assert resp_upd.status_code == 200
        criadas[idx] = resp_upd.json()["tarefa"]

    return criadas
