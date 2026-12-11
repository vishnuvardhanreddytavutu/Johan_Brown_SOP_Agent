
from app.rag import retrieve_with_confidence


def test_relevant_question_finds_evidence():
    result = retrieve_with_confidence(
        "How should staff support students experiencing emotional distress?"
    )

    assert result["status"] == "evidence_found"
    assert len(result["results"]) > 0


def test_unrelated_question_returns_no_evidence():
    result = retrieve_with_confidence(
        "What is the university cafeteria menu?"
    )

    assert result["status"] == "no_evidence"
    assert result["confidence"] == 0.0


def test_weak_question_returns_low_confidence():
    result = retrieve_with_confidence(
        "What is the procedure for supporting students?"
    )

    assert result["status"] == "low_confidence"
    assert result["confidence"] == 0.0

def test_retrieved_evidence_uses_actual_document_id():
    result = retrieve_with_confidence(
        "How should staff support students experiencing emotional distress?"
    )

    assert result["status"] == "evidence_found"

    for item in result["results"]:
        assert item["source_id"] == "SRC-001"
        assert item["source_id"] != "sample_sop_source"
