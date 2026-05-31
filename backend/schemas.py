from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    keyword: str = Field(..., min_length=2, examples=["machine learning"])
    question: str = Field(..., min_length=3, examples=["What are the main findings?"])


class Paper(BaseModel):
    title: str
    journal: str
    publisher: str
    doi: str


class ResearchResponse(BaseModel):
    answer: str
    context: str
    papers: list[Paper]
