
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of",
    "to", "in", "for", "how", "what", "should",
    "be", "are", "do", "does", "with", "on",
    "this", "that", "it", "when", "can"
}


def load_documents():
    """Load text documents and extract their actual source IDs."""

    documents = []

    for file_path in DATA_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        match = re.search(
            r"^\s*DOCUMENT ID:\s*(\S+)",
            text,
            re.IGNORECASE | re.MULTILINE
        )

        source_id = match.group(1) if match else file_path.stem

        documents.append({
            "source_id": source_id,
            "file_name": file_path.name,
            "text": text
              })

    return documents


def split_into_chunks(text, chunk_size=500):
    """Split text into smaller overlapping chunks."""

    words = text.split()
    chunks = []

    step = chunk_size - 50

    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


def retrieve_relevant_chunks(question, top_k=3):
    """Retrieve text chunks using keyword matching."""

    documents = load_documents()

    query_words = {
        word
        for word in re.findall(r"\w+", question.lower())
        if word not in STOP_WORDS
    }

    if not query_words:
        return []

    results = []

    for document in documents:
        chunks = split_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):

            chunk_words = {
                word
                for word in re.findall(r"\w+", chunk.lower())
                if word not in STOP_WORDS
            }

            score = len(query_words.intersection(chunk_words))

            if score > 0:
                results.append({
                    "source_id": document["source_id"],
                    "file_name": document["file_name"],
                    "chunk_id": index,
                    "text": chunk,
                    "score": score
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


def retrieve_with_confidence(question, top_k=3, min_score=3):
    """Retrieve evidence and flag weak or missing results."""

    results = retrieve_relevant_chunks(question, top_k)

    if not results:
        return {
            "status": "no_evidence",
            "confidence": 0.0,
            "results": [],
            "message": "No supporting evidence was found."
        }

    best_score = results[0]["score"]

    if best_score < min_score:
        return {
            "status": "low_confidence",
            "confidence": 0.0,
            "results": results,
            "message": "Retrieved evidence is too weak."
        }

    return {
        "status": "evidence_found",
        "confidence": min(best_score / 10, 1.0),
        "results": results,
        "message": "Relevant evidence retrieved."
    }
