
from app.publication import check_publication_gate
from app.models import ChapterResult, Evidence
from app.chapters import CHAPTERS


def test_publication_blocked_when_chapters_are_missing():
    result = check_publication_gate([])

    assert result["publishable"] is False
    assert result["total_chapters"] == 13
    assert len(result["errors"]) > 0


def test_publication_blocked_for_needs_review_chapters():
    chapters = []

    for chapter in CHAPTERS:
        chapters.append(
            ChapterResult(
                chapter_id=chapter["id"],
                title=chapter["title"],
                status="needs_review",
                content="This is a sample chapter for publication testing.",
                evidence=[
                    Evidence(
                        source_id="SRC-001",
                        source_title="Sample Guidance",
                        page_or_section="Section 1",
                        supporting_text=(
                            "This is sample supporting evidence "
                            "for testing publication."
                        )
                    )
                ]
            )
        )

    result = check_publication_gate(chapters)

    assert result["publishable"] is False
    assert len(result["errors"]) == 13

def test_publication_allowed_when_all_chapters_are_accepted():
    chapters = []

    for chapter in CHAPTERS:
        chapters.append(
            ChapterResult(
                chapter_id=chapter["id"],
                title=chapter["title"],
                status="accepted",
                content="This is a reviewed chapter with sufficient content.",
                evidence=[
                    Evidence(
                        source_id="SRC-001",
                        source_title="Sample Guidance",
                        page_or_section="Section 1",
                        supporting_text=(
                            "This is sample supporting evidence "
                            "for the accepted chapter."
                        )
                    )
                ]
            )
        )

    result = check_publication_gate(chapters)

    assert result["publishable"] is True
    assert result["received_chapters"] == 13
    assert result["errors"] == []

def test_publication_blocked_for_duplicate_chapters():
    from app.generator import generate_chapter
    from app.publication import check_publication_gate

    chapter = generate_chapter("CH-01")
    result = check_publication_gate([chapter, chapter])

    assert result["publishable"] is False
    assert "Duplicate chapter results detected." in result["errors"]


def test_publication_blocked_for_unexpected_chapter():
    from app.models import ChapterResult
    from app.publication import check_publication_gate

    unexpected = ChapterResult(
        chapter_id="CH-99",
        title="Unexpected Chapter",
        status="accepted",
        content="This is an unexpected chapter for testing.",
        evidence=[]
    )

    result = check_publication_gate([unexpected])

    assert result["publishable"] is False
    assert any(
        "CH-99: Unexpected chapter." in error
        for error in result["errors"]
    )
