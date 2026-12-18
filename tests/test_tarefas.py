import time
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

CAMPOS_OBRIGATORIOS = {
    "id",
    "titulo",
    "descricao",
    "concluida",
    "tags",
    "data_criacao",
    "data_atualizacao",
}


# =====================================================================
# 3.1. Testes de criação de tarefas (POST /tarefas)
# =====================================================================


def test_criar_tarefa_com_dados_validos(client: TestClient, dados_tarefa_valida: dict):
    response = client.post("/tarefas", json=dados_tarefa_valida)
    assert response.status_code == 201

    body = response.json()
    assert "tarefa" in body
    dados = body["tarefa"]

    assert CAMPOS_OBRIGATORIOS.issubset(dados.keys())
    assert isinstance(dados["id"], int)
    assert dados["titulo"] == dados_tarefa_valida["titulo"]
    assert dados["descricao"] == dados_tarefa_valida["descricao"]
    assert dados["concluida"] is False
    assert dados["tags"] == dados_tarefa_valida["tags"]
    assert dados["data_criacao"] is not None
    assert dados["data_atualizacao"] is not None


def test_criar_tarefa_gera_id_automatico_sequencial(client: TestClient):
    resp1 = client.post(
        "/tarefas",
        json={"titulo": "Primeira tarefa", "descricao": "Desc 1", "tags": []},
    )
    resp2 = client.post(
        "/tarefas",
        json={"titulo": "Segunda tarefa", "descricao": "Desc 2", "tags": []},
    )

    assert resp1.status_code == 201
    assert resp2.status_code == 201
    id1 = resp1.json()["tarefa"]["id"]
    id2 = resp2.json()["tarefa"]["id"]
    assert id1 != id2
    assert id2 > id1


def test_criar_tarefa_inicia_nao_concluida(client: TestClient):
    response = client.post(
        "/tarefas",
        json={"titulo": "Tarefa pendente", "descricao": "Desc", "tags": []},
    )
    assert response.status_code == 201
    assert response.json()["tarefa"]["concluida"] is False


def test_criar_tarefa_com_varias_tags(client: TestClient):
    tags = ["python", "pytest", "api", "backend"]
    response = client.post(
        "/tarefas",
        json={
            "titulo": "Tarefa com múltiplas tags",
            "descricao": "Testando tags",
            "tags": tags,
        },
    )
    assert response.status_code == 201
    assert response.json()["tarefa"]["tags"] == tags


def test_criar_tarefa_sem_titulo_retorna_erro(client: TestClient):
    response = client.post(
        "/tarefas",
        json={"descricao": "Sem título", "tags": ["teste"]},
    )
    assert response.status_code == 422
    assert "detail" in response.json()


# =====================================================================
# 3.2. Testes de consulta de tarefas (GET /tarefas e GET /tarefas/{id})
# =====================================================================


def test_listar_tarefas_vazia_quando_nao_ha_cadastro(client: TestClient):
    response = client.get("/tarefas")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 0
    assert body["tarefas"] == []


def test_listar_todas_tarefas_cadastradas(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas")
    assert response.status_code == 200

    body = response.json()
    dados = body["tarefas"]
    assert body["total"] == len(tarefas_cadastradas)
    assert len(dados) == len(tarefas_cadastradas)
    for tarefa in dados:
        assert CAMPOS_OBRIGATORIOS.issubset(tarefa.keys())


def test_consultar_tarefa_existente(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.get(f"/tarefas/{tarefa_id}")
    assert response.status_code == 200

    dados = response.json()
    assert dados["id"] == tarefa_id
    assert dados["titulo"] == tarefa_criada["titulo"]
    assert dados["descricao"] == tarefa_criada["descricao"]
    assert dados["tags"] == tarefa_criada["tags"]


def test_consultar_tarefa_inexistente(client: TestClient):
    response = client.get("/tarefas/9999")
    assert response.status_code == 404
    assert "detail" in response.json()


# =====================================================================
# 3.3. Testes de atualização de tarefas (PUT /tarefas/{id})
# =====================================================================


def test_atualizar_titulo_e_descricao(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    payload = {
        "titulo": "Título atualizado",
        "descricao": "Nova descrição da tarefa",
        "concluida": tarefa_criada["concluida"],
        "tags": tarefa_criada["tags"],
    }
    response = client.put(f"/tarefas/{tarefa_id}", json=payload)
    assert response.status_code == 200

    dados = response.json()["tarefa"]
    assert dados["titulo"] == payload["titulo"]
    assert dados["descricao"] == payload["descricao"]


def test_atualizar_estado_para_concluida(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    payload = {
        "titulo": tarefa_criada["titulo"],
        "descricao": tarefa_criada["descricao"],
        "concluida": True,
        "tags": tarefa_criada["tags"],
    }
    response = client.put(f"/tarefas/{tarefa_id}", json=payload)
    assert response.status_code == 200
    assert response.json()["tarefa"]["concluida"] is True


def test_atualizar_tags_da_tarefa(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    novas_tags = ["urgente", "revisao"]
    payload = {
        "titulo": tarefa_criada["titulo"],
        "descricao": tarefa_criada["descricao"],
        "concluida": tarefa_criada["concluida"],
        "tags": novas_tags,
    }
    response = client.put(f"/tarefas/{tarefa_id}", json=payload)
    assert response.status_code == 200
    assert response.json()["tarefa"]["tags"] == novas_tags


def test_atualizar_data_atualizacao_e_preservar_data_criacao(
    client: TestClient, tarefa_criada: dict
):
    tarefa_id = tarefa_criada["id"]
    time.sleep(0.02)

    payload = {
        "titulo": "Alterada",
        "descricao": tarefa_criada["descricao"],
        "concluida": tarefa_criada["concluida"],
        "tags": tarefa_criada["tags"],
    }
    response = client.put(f"/tarefas/{tarefa_id}", json=payload)
    assert response.status_code == 200

    dados = response.json()["tarefa"]
    assert dados["data_criacao"] == tarefa_criada["data_criacao"]
    assert dados["data_atualizacao"] != tarefa_criada["data_atualizacao"]


def test_atualizar_tarefa_inexistente(client: TestClient):
    response = client.put(
        "/tarefas/9999",
        json={
            "titulo": "Não existe",
            "descricao": "Desc",
            "concluida": False,
            "tags": [],
        },
    )
    assert response.status_code == 404
    assert "detail" in response.json()


# =====================================================================
# 3.4. Testes de exclusão de tarefas (DELETE /tarefas/{id})
# =====================================================================


def test_excluir_tarefa_existente(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]

    resp_delete = client.delete(f"/tarefas/{tarefa_id}")
    assert resp_delete.status_code == 200
    assert "mensagem" in resp_delete.json()

    resp_lista = client.get("/tarefas")
    assert resp_lista.status_code == 200
    assert all(t["id"] != tarefa_id for t in resp_lista.json()["tarefas"])

    resp_get = client.get(f"/tarefas/{tarefa_id}")
    assert resp_get.status_code == 404


def test_excluir_tarefa_inexistente(client: TestClient):
    response = client.delete("/tarefas/9999")
    assert response.status_code == 404
    assert "detail" in response.json()


# =====================================================================
# 4. Testes de filtros e combinação de filtros (GET /tarefas)
# =====================================================================


def test_filtrar_tarefas_concluidas(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?concluida=true")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 2
    assert all(t["concluida"] is True for t in dados)


def test_filtrar_tarefas_pendentes(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?concluida=false")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 2
    assert all(t["concluida"] is False for t in dados)


def test_filtrar_tarefas_por_concluida_sem_resultados(client: TestClient, tarefa_criada: dict):
    response = client.get("/tarefas?concluida=true")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_filtrar_tarefas_pendentes_sem_resultados(client: TestClient, tarefa_criada: dict):
    client.put(
        f"/tarefas/{tarefa_criada['id']}",
        json={
            "titulo": tarefa_criada["titulo"],
            "descricao": tarefa_criada["descricao"],
            "concluida": True,
            "tags": tarefa_criada["tags"],
        },
    )
    response = client.get("/tarefas?concluida=false")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_filtrar_tarefas_por_tag(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?tag=python")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 2
    assert all("python" in t["tags"] for t in dados)


def test_filtrar_tarefas_por_tag_sem_resultados(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?tag=inexistente")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_filtrar_tarefas_por_titulo(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?titulo=python")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 1
    assert "python" in dados[0]["titulo"].lower()


def test_filtrar_tarefas_por_titulo_sem_resultados(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?titulo=naoexiste")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_combinar_filtros_pendente_e_tag(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?concluida=false&tag=python")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 1
    assert all(t["concluida"] is False and "python" in t["tags"] for t in dados)


def test_combinar_filtros_com_ordenacao(client: TestClient, tarefas_cadastradas: list[dict]):
    time.sleep(0.01)
    client.post(
        "/tarefas",
        json={
            "titulo": "Testar filtros em Python",
            "descricao": "Mais uma pendente",
            "tags": ["python"],
        },
    )

    response = client.get("/tarefas?concluida=false&tag=python&ordenar_por=data_criacao&ordem=desc")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == 2
    assert all(t["concluida"] is False and "python" in t["tags"] for t in dados)
    assert dados[0]["data_criacao"] >= dados[1]["data_criacao"]


# =====================================================================
# Testes de paginação (GET /tarefas?pagina=...&limite=...)
# =====================================================================


def test_paginacao_primeira_pagina(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?pagina=1&limite=2&ordenar_por=id&ordem=asc")
    assert response.status_code == 200
    body = response.json()
    assert body["pagina"] == 1
    assert body["limite"] == 2
    assert body["total"] == len(tarefas_cadastradas)
    assert [t["id"] for t in body["tarefas"]] == [t["id"] for t in tarefas_cadastradas[:2]]


def test_paginacao_segunda_pagina(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?pagina=2&limite=3&ordenar_por=id&ordem=asc")
    assert response.status_code == 200
    body = response.json()
    assert body["pagina"] == 2
    assert body["total"] == len(tarefas_cadastradas)
    assert [t["id"] for t in body["tarefas"]] == [t["id"] for t in tarefas_cadastradas[3:]]


def test_paginacao_pagina_alem_do_total_retorna_vazia(
    client: TestClient, tarefas_cadastradas: list[dict]
):
    response = client.get("/tarefas?pagina=10&limite=10")
    assert response.status_code == 200
    body = response.json()
    assert body["tarefas"] == []
    assert body["total"] == len(tarefas_cadastradas)


@pytest.mark.parametrize("query", ["pagina=0", "limite=0", "limite=101"])
def test_paginacao_parametros_invalidos(client: TestClient, query: str):
    response = client.get(f"/tarefas?{query}")
    assert response.status_code == 422
    assert "detail" in response.json()


# =====================================================================
# Testes de consulta por período (GET /tarefas?data_inicio=...&data_fim=...)
# =====================================================================


def test_filtrar_por_periodo_com_resultados(client: TestClient, tarefas_cadastradas: list[dict]):
    hoje = date.today()
    inicio = hoje - timedelta(days=1)
    fim = hoje + timedelta(days=1)
    response = client.get(f"/tarefas?data_inicio={inicio}&data_fim={fim}")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == len(tarefas_cadastradas)
    for t in dados:
        assert inicio.isoformat() <= t["data_criacao"][:10] <= fim.isoformat()


def test_filtrar_por_periodo_sem_resultados(client: TestClient, tarefas_cadastradas: list[dict]):
    response = client.get("/tarefas?data_inicio=2000-01-01&data_fim=2000-12-31")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_filtrar_por_data_inicio_futura_sem_resultados(
    client: TestClient, tarefas_cadastradas: list[dict]
):
    amanha = date.today() + timedelta(days=1)
    response = client.get(f"/tarefas?data_inicio={amanha}")
    assert response.status_code == 200
    assert response.json()["tarefas"] == []


def test_filtrar_por_periodo_data_invalida(client: TestClient):
    response = client.get("/tarefas?data_inicio=nao-e-data")
    assert response.status_code == 422
    assert "detail" in response.json()


# =====================================================================
# 5. Testes de ordenação (GET /tarefas?ordenar_por=...&ordem=...)
# =====================================================================


@pytest.mark.parametrize(
    "campo,ordem",
    [
        ("data_criacao", "asc"),
        ("data_criacao", "desc"),
        ("data_atualizacao", "asc"),
        ("data_atualizacao", "desc"),
        ("titulo", "asc"),
        ("titulo", "desc"),
        ("id", "asc"),
        ("id", "desc"),
    ],
)
def test_ordenar_tarefas(
    client: TestClient, tarefas_cadastradas: list[dict], campo: str, ordem: str
):
    response = client.get(f"/tarefas?ordenar_por={campo}&ordem={ordem}")
    assert response.status_code == 200
    dados = response.json()["tarefas"]
    assert len(dados) == len(tarefas_cadastradas)

    valores = [t[campo] for t in dados]
    esperado = sorted(valores, reverse=(ordem == "desc"))
    assert valores == esperado


# =====================================================================
# 6. Testes de validação e tratamento de erros
# =====================================================================


def test_erro_tipo_invalido_campo_concluida_na_atualizacao(
    client: TestClient, tarefa_criada: dict
):
    tarefa_id = tarefa_criada["id"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": tarefa_criada["titulo"],
            "descricao": tarefa_criada["descricao"],
            "concluida": "texto_invalido",
            "tags": tarefa_criada["tags"],
        },
    )
    assert response.status_code == 422
    assert "detail" in response.json()


def test_erro_tipo_invalido_filtro_concluida(client: TestClient):
    response = client.get("/tarefas?concluida=talvez")
    assert response.status_code == 422
    assert "detail" in response.json()


def test_erro_parametro_ordenacao_invalido(client: TestClient):
    resp_campo = client.get("/tarefas?ordenar_por=campo_inexistente")
    assert resp_campo.status_code == 422
    assert "detail" in resp_campo.json()

    resp_ordem = client.get("/tarefas?ordenar_por=id&ordem=aleatoria")
    assert resp_ordem.status_code == 422
    assert "detail" in resp_ordem.json()
