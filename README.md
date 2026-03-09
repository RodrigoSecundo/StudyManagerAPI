# StudyManager API

API RESTful para gerenciamento de usuários, cursos e matrículas usando **FastAPI + SQLAlchemy**, com foco em Arquitetura Limpa, Clean Code e tratamento consistente de erros.

## Estrutura de Pastas

```text
app/
├── controllers/
│   ├── course_controller.py
│   ├── enrollment_controller.py
│   └── user_controller.py
├── core/
│   ├── exceptions.py
│   └── responses.py
├── entities/
│   ├── course.py
│   ├── enrollment.py
│   └── user.py
├── infrastructure/
│   └── database.py
├── repositories/
│   ├── course_repository.py
│   ├── enrollment_repository.py
│   └── user_repository.py
├── schemas/
│   ├── course.py
│   ├── enrollment.py
│   └── user.py
├── usecases/
│   ├── course_usecase.py
│   ├── enrollment_usecase.py
│   └── user_usecase.py
└── main.py
```

A organização separa claramente responsabilidades: `controllers` lidam apenas com HTTP, `usecases` concentram regras de negócio, `repositories` abstraem acesso a dados, `entities` representam o domínio/modelos ORM e `infrastructure` centraliza a configuração técnica de banco e sessão; isso reduz acoplamento, facilita testes e manutenção, e evita lógica de negócio em camadas de interface.

### Clean Code

O projeto adota nomes de métodos e variáveis prioritariamente em português, claros e significativos, com padrão `snake_case` (underlines), para manter legibilidade e consistência entre camadas.

## Como Executar

1. Criar ambiente virtual.
2. Instalar dependências:

```bash
pip install -r requirements.txt
```

3. Executar a aplicação:

```bash
uvicorn app.main:app --reload
```

4. Padrão: http://127.0.0.1:8000/`

## Endpoints

### Usuários
- `POST /users`
- `GET /users`
- `GET /users/{id}`
- `PUT /users/{id}`
- `DELETE /users/{id}`

### Cursos
- `POST /courses`
- `GET /courses`
- `GET /courses/{id}`
- `PUT /courses/{id}`
- `DELETE /courses/{id}`

### Matrículas
- `POST /enrollments`
- `GET /users/{id}/courses`

## Padrão de Resposta

### Sucesso

```json
{
  "success": true,
  "message": "Usuário criado com sucesso",
  "data": {
    "id": 1,
    "name": "Ana",
    "email": "ana@email.com",
    "created_at": "2026-03-09T12:00:00"
  }
}
```

### Erro

```json
{
  "success": false,
  "message": "Usuário não encontrado",
  "data": null
}
```
