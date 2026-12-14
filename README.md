# Addition API

A small FastAPI project that supports addition only.

## Project structure

```text
.
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── addition.py
│   ├── schemas/
│   │   └── addition.py
│   ├── services/
│   │   └── addition.py
│   └── main.py
└── requirements.txt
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

## Addition endpoint

`POST /api/v1/add`

Request JSON:

```json
{
  "a": 12,
  "b": 8
}
```

Response JSON:

```json
{
  "result": 20
}
```
