from datetime import datetime, timezone
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field, field_validator


app = FastAPI(title="API To-Do List", version="0.1.0")


class TarefaCreate(BaseModel):
    titulo: str = Field(..., min_length=1, description="Título da tarefa")
    descricao: Optional[str] = Field(default=None, description="Descrição da tarefa")
    tags: list[str] = Field(default_factory=list, description="Lista de tags")

    @field_validator("titulo")
    @classmethod
    def validar_titulo_nao_vazio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("O título não pode ser vazio ou conter apenas espaços.")
        return valor


class TarefaUpdate(BaseModel):
    titulo: Optional[str] = Field(default=None, min_length=1)
    descricao: Optional[str] = None
    concluida: Optional[bool] = None
    tags: Optional[list[str]] = None

    @field_validator("titulo")
    @classmethod
    def validar_titulo_nao_vazio(cls, valor: Optional[str]) -> Optional[str]:
        if valor is not None and not valor.strip():
            raise ValueError("O título não pode ser vazio ou conter apenas espaços.")
        return valor


class TarefaOut(BaseModel):
    id: int
    titulo: str
    descricao: Optional[str]
    concluida: bool
    tags: list[str]
    data_criacao: datetime
    data_atualizacao: datetime


# Armazenamento em memória para a atividade
tarefas_db: dict[int, TarefaOut] = {}
_proximo_id: int = 1


def reset_db() -> None:
    """Limpa o banco em memória e reinicia o contador de IDs (usado nos testes)."""
    global _proximo_id
    tarefas_db.clear()
    _proximo_id = 1


@app.post("/tarefas", response_model=TarefaOut, status_code=status.HTTP_201_CREATED)
def criar_tarefa(payload: TarefaCreate) -> TarefaOut:
    global _proximo_id
    agora = datetime.now(timezone.utc)
    tarefa = TarefaOut(
        id=_proximo_id,
        titulo=payload.titulo,
        descricao=payload.descricao,
        concluida=False,
        tags=list(payload.tags),
        data_criacao=agora,
        data_atualizacao=agora,
    )
    tarefas_db[_proximo_id] = tarefa
    _proximo_id += 1
    return tarefa


@app.get("/tarefas", response_model=list[TarefaOut])
def listar_tarefas(
    concluida: Optional[bool] = Query(default=None),
    tag: Optional[str] = Query(default=None),
    titulo: Optional[str] = Query(default=None),
    ordenar_por: Optional[
        Literal["id", "titulo", "data_criacao", "data_atualizacao"]
    ] = Query(default=None),
    ordem: Literal["asc", "desc"] = Query(default="asc"),
) -> list[TarefaOut]:
    resultado = list(tarefas_db.values())

    if concluida is not None:
        resultado = [t for t in resultado if t.concluida is concluida]

    if tag is not None:
        tag_lower = tag.lower()
        resultado = [t for t in resultado if any(tg.lower() == tag_lower for tg in t.tags)]

    if titulo is not None:
        titulo_lower = titulo.lower()
        resultado = [t for t in resultado if titulo_lower in t.titulo.lower()]

    if ordenar_por is not None:
        reverso = ordem == "desc"
        if ordenar_por == "titulo":
            resultado.sort(key=lambda t: t.titulo.lower(), reverse=reverso)
        else:
            resultado.sort(key=lambda t: getattr(t, ordenar_por), reverse=reverso)

    return resultado


@app.get("/tarefas/{tarefa_id}", response_model=TarefaOut)
def consultar_tarefa(tarefa_id: int) -> TarefaOut:
    tarefa = tarefas_db.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada.",
        )
    return tarefa


@app.put("/tarefas/{tarefa_id}", response_model=TarefaOut)
def atualizar_tarefa(tarefa_id: int, payload: TarefaUpdate) -> TarefaOut:
    tarefa = tarefas_db.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada.",
        )

    dados_atualizados = payload.model_dump(exclude_unset=True)
    nova_tarefa = tarefa.model_copy(
        update={
            **dados_atualizados,
            "data_atualizacao": datetime.now(timezone.utc),
        }
    )
    tarefas_db[tarefa_id] = nova_tarefa
    return nova_tarefa


@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_tarefa(tarefa_id: int) -> None:
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada.",
        )
    del tarefas_db[tarefa_id]
