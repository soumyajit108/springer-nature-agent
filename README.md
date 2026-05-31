# Springer Nature Research Agent

Full-stack project generated from `pipeline.pdf` and the original `springer_nature_agent.py`.

## Structure

```text
springer-research-agent/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env.example
│   └── services/
│       ├── springer_service.py
│       ├── retrieval_service.py
│       ├── llm_service.py
│       └── research_pipeline.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   └── services/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
└── docker-compose.yml
```

## Backend

Create `backend/.env` from `backend/.env.example` and set your Springer API key.

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs will be available at `http://localhost:8000/docs`.

## Frontend

```bash
cd frontend
npm install
npm run dev
```

The Vite app will run at `http://localhost:5173`.

## Full Stack With Docker

```bash
docker compose up --build
```

Frontend: `http://localhost:3000`

Backend: `http://localhost:8000`

## API Contract

Request:

```json
{
  "keyword": "machine learning",
  "question": "What are the main findings?"
}
```

Response:

```json
{
  "answer": "Generated answer from the LLM",
  "context": "Retrieved context from PDFs",
  "papers": [
    {
      "title": "Paper title",
      "journal": "Nature",
      "publisher": "Springer",
      "doi": "10.xxxx/example"
    }
  ]
}
```
