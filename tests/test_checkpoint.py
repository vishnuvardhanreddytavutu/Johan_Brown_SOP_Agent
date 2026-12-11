
from app.checkpoint import save_checkpoint, load_checkpoint


def test_checkpoint_save_and_load(tmp_path, monkeypatch):
    test_file = tmp_path / "checkpoint.json"

    monkeypatch.setattr(
        "app.checkpoint.CHECKPOINT_FILE",
        test_file
    )

    test_chapters = ["CH-01", "CH-02", "CH-03"]

    save_checkpoint(test_chapters)

    loaded_chapters = load_checkpoint()

    assert loaded_chapters == test_chapters
    assert len(loaded_chapters) == 3

def test_corrupted_checkpoint_returns_empty_list(tmp_path, monkeypatch):
    test_file = tmp_path / "checkpoint.json"
    test_file.write_text("{invalid json", encoding="utf-8")

    monkeypatch.setattr(
        "app.checkpoint.CHECKPOINT_FILE",
        test_file
    )

    assert load_checkpoint() == []

def test_invalid_checkpoint_structure_returns_empty_list(tmp_path, monkeypatch):
    test_file = tmp_path / "checkpoint.json"
    test_file.write_text(
        '{"completed_chapters": "CH-01"}',
        encoding="utf-8"
    )

    monkeypatch.setattr(
        "app.checkpoint.CHECKPOINT_FILE",
        test_file
    )

    assert load_checkpoint() == []
