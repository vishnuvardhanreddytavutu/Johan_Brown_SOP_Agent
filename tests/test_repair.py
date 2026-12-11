
import pytest

from app import repair
from app.models import ChapterResult


def test_repair_chapter_saves_draft_and_logs_event(monkeypatch):
    result = ChapterResult(
        chapter_id="CH-05",
        title="Initial Response and Immediate Safety",
        status="needs_review",
        content="This is a sufficiently long draft chapter."
    )

    saved_drafts = []
    audit_events = []

    monkeypatch.setattr(
        repair,
        "generate_chapter",
        lambda chapter_id: result
    )

    monkeypatch.setattr(
        repair,
        "save_draft",
        lambda chapter: saved_drafts.append(chapter)
    )

    monkeypatch.setattr(
        repair,
        "log_event",
        lambda event_type, details: audit_events.append(
            (event_type, details)
        )
    )

    repaired = repair.repair_chapter("CH-05")

    assert repaired.chapter_id == "CH-05"
    assert len(saved_drafts) == 1
    assert audit_events[0][0] == "CHAPTER_REPAIRED"
    assert audit_events[0][1]["chapter_id"] == "CH-05"


def test_repair_rejects_invalid_chapter_id():
    with pytest.raises(ValueError):
        repair.repair_chapter("CH-99")
