# API REST de Gestão de Tarefas (FastAPI)

API RESTful para gerenciamento de tarefas desenvolvida em Python com **FastAPI**, validação de dados com **Pydantic** e persistência local em **JSON**.

## Endpoints
- `GET /`: Verifica o status da API.
- `POST /tarefas`: Cria uma nova tarefa (`201 Created`).
- `GET /tarefas`: Lista as tarefas cadastradas (`200 OK`).
- `PATCH /tarefas/{id}/concluir`: Marca uma tarefa como concluída (`200 OK` / `404`).
- `DELETE /tarefas/{id}`: Remove uma tarefa pelo ID (`204 No Content` / `404`).

## Como rodar
```bash
python -m pip install fastapi uvicorn
python -m uvicorn main:app --reload
