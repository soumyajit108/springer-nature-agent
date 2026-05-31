from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

SPRINGER_API_KEY = os.getenv("ecef10a373a6fb3a04c3979200ccdb5d")
from schemas import ResearchRequest, ResearchResponse
from services.research_pipeline import run_research_pipeline

app = FastAPI(title="Springer Nature Research Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/research", response_model=ResearchResponse)
def research(request: ResearchRequest):
    try:
        return run_research_pipeline(request.keyword, request.question)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Research pipeline failed: {exc}") from exc
