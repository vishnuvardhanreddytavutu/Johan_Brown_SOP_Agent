
from app.report import generate_processing_report


def test_processing_report_contains_all_chapters():
    report = generate_processing_report()

    assert report["total_chapters"] == 13
    assert "chapters" in report
    assert len(report["chapters"]) == 13


def test_processing_report_has_evidence_counts():
    report = generate_processing_report()

    assert "evidence_found" in report
    assert "evidence_missing" in report

    assert (
        report["evidence_found"] + report["evidence_missing"]
        == report["total_chapters"]
    )
