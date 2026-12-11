
from app.chapters import CHAPTERS
from app.rag import retrieve_with_confidence
from app.models import ChapterResult, Evidence
from app.audit import log_event


def generate_chapter(chapter_id):
    """Generate a draft chapter using retrieved source evidence."""

    chapter = next(
        (item for item in CHAPTERS if item["id"] == chapter_id),
        None
    )

    if chapter is None:
        raise ValueError(f"Unknown chapter ID: {chapter_id}")

    question = chapter["title"]

    if chapter_id == "CH-01":
        question = (
            "student support emotional distress respectful listening "
            "qualified mental health professionals"
        )

    retrieval = retrieve_with_confidence(question)
    log_event(
    "CHAPTER_GENERATED",
    {
        "chapter_id": chapter_id,
        "evidence_count": len(retrieval["results"]),
        "retrieval_status": retrieval["status"]
    }
)

    evidence_items = []

    for result in retrieval["results"]:
        evidence_items.append(
            Evidence(
                source_id=result["source_id"],
                source_title=result["file_name"],
                page_or_section=f"Chunk {result['chunk_id']}",
                supporting_text=result["text"][:500]
            )
        )

    if retrieval["status"] != "evidence_found":
        return ChapterResult(
            chapter_id=chapter_id,
            title=chapter["title"],
            status="needs_review",
            content=(
                "Draft not generated because sufficient "
                "supporting evidence was not found."
            ),
            evidence=evidence_items,
            validation_notes=[retrieval["message"]]
        )

    return ChapterResult(
        chapter_id=chapter_id,
        title=chapter["title"],
        status="needs_review",
        content=(
            f"Draft for {chapter['title']}.\n\n"
            f"Source-supported material:\n"
            f"{evidence_items[0].supporting_text}"
        ),
        evidence=evidence_items,
        validation_notes=[
            "Mock generation only. Human review is required.",
            f"Retrieval confidence heuristic: {retrieval['confidence']}"
        ]
    )
