# Calculator API

A small FastAPI project with addition, subtraction, and multiplication endpoints.

## Project structure

```text
.
+-- app/
|   +-- api/
|   |   +-- routes/
|   |       +-- addition.py
|   |       +-- multiplication.py
|   |       +-- subtraction.py
|   +-- schemas/
|   |   +-- addition.py
|   |   +-- multiplication.py
|   |   +-- subtraction.py
|   +-- services/
|   |   +-- addition.py
|   |   +-- multiplication.py
|   |   +-- subtraction.py
|   +-- main.py
+-- requirements.txt
```

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive documentation is available at
`http://127.0.0.1:8000/docs`.

## Run with Docker Compose

Build the image and start the API in the background:

```bash
docker compose up -d --build
```

The API is available at `http://localhost:8030`, and Swagger UI is at
`http://localhost:8030/docs`. Stop the container with:

```bash
docker compose down
```

## Addition

`POST /api/v1/add`

```json
{"a": 12, "b": 8}
```

Response: `{"result": 20}`

## Subtraction

`POST /api/v1/subtract`

The endpoint subtracts `b` from `a`.

```json
{"a": 12, "b": 8}
```

Response: `{"result": 4}`

## Multiplication

`POST /api/v1/multiply`

```json
{"a": 12, "b": 8}
```

Response: `{"result": 96}`
