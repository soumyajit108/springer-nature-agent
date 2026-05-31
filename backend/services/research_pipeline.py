from schemas import ResearchResponse
from services.llm_service import generate_answer
from services.retrieval_service import (
    chunk_text,
    collect_full_text,
    find_relevant_papers,
    get_collection,
    retrieve_context,
    store_chunks,
    upsert_records,
)
from services.springer_service import fetch_papers


def run_research_pipeline(keyword: str, question: str) -> ResearchResponse:
    records = fetch_papers(keyword)
    if not records:
        raise ValueError("No Springer Nature papers were found for this keyword.")

    collection = get_collection("research_papers")
    upsert_records(collection, records)

    dois, paper_metadatas = find_relevant_papers(collection, question)
    full_text = collect_full_text(dois)
    chunks = chunk_text(full_text)
    store_chunks(collection, chunks)

    context = retrieve_context(collection, question)
    answer = generate_answer(context, question)

    return ResearchResponse(
        answer=answer,
        context=context,
        papers=[
            {
                "title": metadata.get("title", "Untitled"),
                "journal": metadata.get("journal", "Unknown journal"),
                "publisher": metadata.get("publisher", "Springer Nature"),
                "doi": metadata.get("doi", doi),
            }
            for doi, metadata in zip(dois, paper_metadatas)
        ],
    )
