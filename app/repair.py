
from app.chapters import CHAPTERS
from app.generator import generate_chapter
from app.draft_store import save_draft
from app.audit import log_event


def repair_chapter(chapter_id):
    """Regenerate and save one selected chapter."""

    valid_ids = [chapter["id"] for chapter in CHAPTERS]

    if chapter_id not in valid_ids:
        raise ValueError(f"Invalid chapter ID: {chapter_id}")

    result = generate_chapter(chapter_id)

    save_draft(result)

    log_event(
        "CHAPTER_REPAIRED",
        {
            "chapter_id": chapter_id,
            "status": result.status,
            "evidence_count": len(result.evidence)
        }
    )

    print(f"Repaired chapter: {chapter_id}")
    print(f"Status: {result.status}")
    print(f"Evidence: {len(result.evidence)}")

    return result
