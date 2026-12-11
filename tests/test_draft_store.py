
from app.draft_store import save_draft, load_draft
from app.models import ChapterResult


def test_save_and_load_chapter_draft(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "app.draft_store.DRAFTS_DIR",
        tmp_path
    )

    chapter = ChapterResult(
        chapter_id="CH-01",
        title="Purpose, Scope and Guiding Principles",
        status="needs_review",
        content="This is a sample chapter draft for testing purposes.",
        evidence=[],
        validation_notes=["Human review required."]
    )

    save_draft(chapter)

    loaded = load_draft("CH-01")

    assert loaded is not None
    assert loaded["chapter_id"] == "CH-01"
    assert loaded["status"] == "needs_review"
    assert loaded["content"] == chapter.content
