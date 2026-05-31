import springernature_api_client.openaccess as openaccess
from springernature_api_client.utils import results_to_dataframe

from services.config import PAPER_LIMIT, SPRINGER_API_KEY


def _abstract_to_text(abstract):
    if not isinstance(abstract, dict):
        return ""

    paragraphs = abstract.get("p", "")
    if isinstance(paragraphs, list):
        return " ".join(str(paragraph) for paragraph in paragraphs)
    return str(paragraphs)


def fetch_papers(keyword: str) -> list[dict]:
    if not SPRINGER_API_KEY:
        raise ValueError("SPRINGER_API_KEY is missing. Add it to backend/.env or the container environment.")

    client_api = openaccess.OpenAccessAPI(api_key=SPRINGER_API_KEY)
    response = client_api.search(
        q=f"keyword:{keyword}",
        p=PAPER_LIMIT,
        s=1,
        fetch_all=True,
        is_premium=False,
    )

    df = results_to_dataframe(response)
    if df.empty:
        return []

    df["identifier"] = df["identifier"].str.replace("doi:", "", regex=False)

    records = []
    for _, row in df.iterrows():
        doi = str(row.get("identifier", "")).strip()
        abstract = _abstract_to_text(row.get("abstract"))
        if not doi or not abstract:
            continue

        records.append(
            {
                "id": doi,
                "document": abstract,
                "metadata": {
                    "title": str(row.get("title", "Untitled")),
                    "journal": str(row.get("publicationName", "Unknown journal")),
                    "publisher": str(row.get("publisher", "Springer Nature")),
                    "doi": doi,
                },
            }
        )

    return records
