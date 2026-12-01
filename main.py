import json
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Gestão de Tarefas")

# Define exatamente a mesma pasta onde o main.py está salvo
PASTA_ATUAL = Path(__file__).parent
ARQUIVO_DADOS = PASTA_ATUAL / "tarefas.json"

class TarefaCriar(BaseModel):
    titulo: str
    descricao: str | None = None
    prioridade: int = 1

class TarefaResposta(TarefaCriar):
    id: int
    concluida: bool = False

def carregar_tarefas() -> list[dict]:
    if not ARQUIVO_DADOS.exists():
        return []
    with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_tarefas(tarefas: list[dict]) -> None:
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

@app.get("/")
def status():
    return {"status": "online"}

@app.post("/tarefas", response_model=TarefaResposta, status_code=201)
def criar_tarefa(dados: TarefaCriar):
    tarefas = carregar_tarefas()
    novo_id = max((t["id"] for t in tarefas), default=0) + 1
    nova = {
        "id": novo_id,
        "titulo": dados.titulo,
        "descricao": dados.descricao,
        "prioridade": dados.prioridade,
        "concluida": False
    }
    tarefas.append(nova)
    salvar_tarefas(tarefas)
    return nova

@app.get("/tarefas", response_model=list[TarefaResposta])
def listar_tarefas():
    return carregar_tarefas()

@app.patch("/tarefas/{tarefa_id}/concluir", response_model=TarefaResposta)
def concluir_tarefa(tarefa_id: int):
    tarefas = carregar_tarefas()
    for t in tarefas:
        if t["id"] == tarefa_id:
            t["concluida"] = True
            salvar_tarefas(tarefas)
            return t
    raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

@app.delete("/tarefas/{tarefa_id}", status_code=204)
def deletar_tarefa(tarefa_id: int):
    tarefas = carregar_tarefas()
    for i, t in enumerate(tarefas):
        if t["id"] == tarefa_id:
            tarefas.pop(i)
            salvar_tarefas(tarefas)
            return
    raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
