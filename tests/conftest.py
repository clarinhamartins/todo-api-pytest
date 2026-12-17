import time
import pytest
from fastapi.testclient import TestClient

from src.main import app, reset_db


@pytest.fixture(autouse=True)
def limpar_banco():
    """Garante isolamento entre os testes limpando o banco em memória antes e depois."""
    reset_db()
    yield
    reset_db()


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
    """Cria uma tarefa na API e retorna o JSON da tarefa criada."""
    response = client.post("/tarefas", json=dados_tarefa_valida)
    assert response.status_code == 201
    return response.json()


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
        criadas.append(resp.json())

    # Marca a primeira e a terceira tarefas como concluídas (em momentos distintos)
    time.sleep(0.01)
    resp_upd_1 = client.put(f"/tarefas/{criadas[0]['id']}", json={"concluida": True})
    assert resp_upd_1.status_code == 200
    criadas[0] = resp_upd_1.json()

    time.sleep(0.01)
    resp_upd_3 = client.put(f"/tarefas/{criadas[2]['id']}", json={"concluida": True})
    assert resp_upd_3.status_code == 200
    criadas[2] = resp_upd_3.json()

    return criadas
