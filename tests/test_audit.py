
import json

from app import audit


def test_audit_log_records_event(monkeypatch, tmp_path):
    test_log = tmp_path / "audit_log.jsonl"

    monkeypatch.setattr(audit, "AUDIT_FILE", test_log)
    monkeypatch.setattr(audit, "AUDIT_DIR", tmp_path)

    event = audit.log_event(
        "TEST_EVENT",
        {"chapter_id": "CH-01", "status": "success"}
    )

    assert event["event_type"] == "TEST_EVENT"
    assert event["details"]["chapter_id"] == "CH-01"
    assert test_log.exists()


def test_read_audit_log_returns_events(monkeypatch, tmp_path):
    test_log = tmp_path / "audit_log.jsonl"

    test_log.write_text(
        json.dumps({
            "event_type": "TEST_EVENT",
            "details": {"chapter_id": "CH-01"}
        }) + "\n",
        encoding="utf-8"
    )

    monkeypatch.setattr(audit, "AUDIT_FILE", test_log)

    events = audit.read_audit_log()

    assert len(events) == 1
    assert events[0]["event_type"] == "TEST_EVENT"
