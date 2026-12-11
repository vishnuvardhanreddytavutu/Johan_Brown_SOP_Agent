
from app.models import ChapterResult


def validate_evidence(chapter: ChapterResult) -> list[str]:
    """Check whether a chapter has valid supporting evidence."""

    errors = []

    if not chapter.evidence:
        errors.append(
            f"{chapter.chapter_id}: No supporting evidence provided."
        )

    for item in chapter.evidence:
        if not item.supporting_text.strip():
            errors.append(
                f"{chapter.chapter_id}: Evidence text is empty."
            )

        if not item.source_id.strip():
            errors.append(
                f"{chapter.chapter_id}: Evidence source ID is missing."
            )

    return errors


def is_chapter_publishable(chapter: ChapterResult) -> bool:
    """A chapter is publishable only when evidence checks pass."""

    errors = validate_evidence(chapter)

    return (
        chapter.status == "accepted"
        and len(errors) == 0
    )
