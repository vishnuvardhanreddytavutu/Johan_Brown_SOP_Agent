
from app.models import ChapterResult, Evidence
from app.evidence import validate_evidence, is_chapter_publishable


def test_chapter_without_evidence_is_not_publishable():
    chapter = ChapterResult(
        chapter_id="CH-01",
        title="Purpose, Scope and Guiding Principles",
        status="accepted",
        content="This is a test chapter with enough content."
    )

    errors = validate_evidence(chapter)

    assert len(errors) > 0
    assert is_chapter_publishable(chapter) is False


def test_chapter_with_evidence_is_publishable():
    chapter = ChapterResult(
        chapter_id="CH-01",
        title="Purpose, Scope and Guiding Principles",
        status="accepted",
        content="This is a test chapter with enough content.",
        evidence=[
            Evidence(
                source_id="SRC-001",
                source_title="Sample Guidance",
                page_or_section="Section 1",
                supporting_text="Students experiencing distress should be treated respectfully."
            )
        ]
    )

    assert validate_evidence(chapter) == []
    assert is_chapter_publishable(chapter) is True

def test_whitespace_only_evidence_is_rejected():
    from app.models import Evidence, ChapterResult
    from app.evidence import validate_evidence, is_chapter_publishable

    invalid_evidence = Evidence.model_construct(
        source_id="   ",
        source_title="Test Source",
        page_or_section="Section 1",
        supporting_text="          "
    )

    chapter = ChapterResult(
        chapter_id="CH-01",
        title="Test Chapter",
        status="accepted",
        content="This is a sufficiently long test chapter.",
        evidence=[invalid_evidence]
    )

    errors = validate_evidence(chapter)

    assert len(errors) == 2
    assert any("Evidence text is empty" in error for error in errors)
    assert any("Evidence source ID is missing" in error for error in errors)
    assert is_chapter_publishable(chapter) is False
