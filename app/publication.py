
from app.chapters import CHAPTERS
from app.evidence import is_chapter_publishable


def check_publication_gate(chapter_results):
    """Block publication unless all 13 chapters are acceptable."""

    errors = []

    expected_ids = {chapter["id"] for chapter in CHAPTERS}
    received_ids = [chapter.chapter_id for chapter in chapter_results]

    if len(received_ids) != len(set(received_ids)):
        errors.append("Duplicate chapter results detected.")

    received_set = set(received_ids)

    missing_ids = expected_ids - received_set

    for chapter_id in sorted(missing_ids):
        errors.append(f"{chapter_id}: Chapter is missing.")

    for chapter in chapter_results:
        if chapter.chapter_id not in expected_ids:
            errors.append(
                f"{chapter.chapter_id}: Unexpected chapter."
            )
            continue

        if not is_chapter_publishable(chapter):
            errors.append(
                f"{chapter.chapter_id}: Not accepted or evidence validation failed."
            )

    return {
        "publishable": len(errors) == 0,
        "total_chapters": len(expected_ids),
        "received_chapters": len(received_ids),
        "errors": errors
    }
