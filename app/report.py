
from app.chapters import CHAPTERS
from app.generator import generate_chapter


def generate_processing_report():
    """Generate a summary of all chapter processing results."""

    report = []
    evidence_found = 0
    evidence_missing = 0

    for chapter in CHAPTERS:
        result = generate_chapter(chapter["id"])

        if result.evidence:
            evidence_found += 1
        else:
            evidence_missing += 1

        report.append({
            "chapter_id": result.chapter_id,
            "title": result.title,
            "status": result.status,
            "evidence_count": len(result.evidence),
            "validation_notes": result.validation_notes
        })

    return {
        "total_chapters": len(CHAPTERS),
        "evidence_found": evidence_found,
        "evidence_missing": evidence_missing,
        "chapters": report
    }
