
from app.generator import generate_chapter
from app.chapters import CHAPTERS


def test_all_13_chapters_exist():
    assert len(CHAPTERS) == 13


def test_generate_ch01():
    result = generate_chapter("CH-01")

    assert result.chapter_id == "CH-01"
    assert result.title == "Purpose, Scope and Guiding Principles"
    assert result.status == "needs_review"
    assert len(result.evidence) > 0


def test_invalid_chapter_id():
    try:
        generate_chapter("CH-99")
        assert False, "Expected ValueError"
    except ValueError:
        assert True
