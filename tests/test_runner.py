
from app import runner
from app.models import ChapterResult


def test_runner_saves_drafts_and_returns_results(monkeypatch):
    fake_chapters = [
        {"id": "CH-01", "title": "Test Chapter"}
    ]

    fake_result = ChapterResult(
        chapter_id="CH-01",
        title="Test Chapter",
        status="needs_review",
        content="This is a sufficiently long test chapter."
    )

    saved_drafts = []

    monkeypatch.setattr(runner, "CHAPTERS", fake_chapters)
    monkeypatch.setattr(runner, "load_checkpoint", lambda: [])
    monkeypatch.setattr(
        runner, "generate_chapter", lambda chapter_id: fake_result
    )
    monkeypatch.setattr(
        runner, "save_draft", lambda result: saved_drafts.append(result)
    )

    results = runner.run_all_chapters()

    assert len(results) == 1
    assert results[0].chapter_id == "CH-01"
    assert len(saved_drafts) == 1

def test_runner_continues_when_one_chapter_fails(monkeypatch):
    fake_chapters = [
        {"id": "CH-01", "title": "First Chapter"},
        {"id": "CH-02", "title": "Second Chapter"}
    ]

    successful_result = ChapterResult(
        chapter_id="CH-02",
        title="Second Chapter",
        status="needs_review",
        content="This is a sufficiently long test chapter."
    )

    def fake_generate(chapter_id):
        if chapter_id == "CH-01":
            raise RuntimeError("Simulated chapter failure")
        return successful_result

    monkeypatch.setattr(runner, "CHAPTERS", fake_chapters)
    monkeypatch.setattr(runner, "load_checkpoint", lambda: [])
    monkeypatch.setattr(runner, "generate_chapter", fake_generate)
    monkeypatch.setattr(runner, "save_draft", lambda result: None)

    results = runner.run_all_chapters()

    assert len(results) == 1
    assert results[0].chapter_id == "CH-02"

def test_runner_skips_completed_chapters(monkeypatch):
    fake_chapters = [
        {"id": "CH-01", "title": "First Chapter"},
        {"id": "CH-02", "title": "Second Chapter"}
    ]

    generated_chapters = []

    def fake_generate(chapter_id):
        generated_chapters.append(chapter_id)
        return ChapterResult(
            chapter_id=chapter_id,
            title="Second Chapter",
            status="needs_review",
            content="This is a sufficiently long test chapter."
        )

    monkeypatch.setattr(runner, "CHAPTERS", fake_chapters)
    monkeypatch.setattr(
        runner, "load_checkpoint", lambda: ["CH-01"]
    )
    monkeypatch.setattr(runner, "generate_chapter", fake_generate)
    monkeypatch.setattr(runner, "save_draft", lambda result: None)

    results = runner.run_all_chapters()

    assert generated_chapters == ["CH-02"]
    assert len(results) == 1
    assert results[0].chapter_id == "CH-02"
