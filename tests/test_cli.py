
from app import cli


def test_cli_show_progress(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["app", "--show-progress"]
    )

    cli.main()


def test_cli_run_all(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["app", "--run-all"]
    )

    monkeypatch.setattr(
        cli,
        "run_all_chapters",
        lambda: []
    )

    cli.main()


def test_cli_repair(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["app", "--repair", "CH-05"]
    )

    called = []

    monkeypatch.setattr(
        cli,
        "repair_chapter",
        lambda chapter_id: called.append(chapter_id)
    )

    cli.main()

    assert called == ["CH-05"]
