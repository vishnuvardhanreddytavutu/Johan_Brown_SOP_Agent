# Engineering College Mental Wellness Crisis Response SOP Agent

## 1. Project Overview

The Engineering College Mental Wellness Crisis Response SOP Agent is a Python-based prototype designed to assist with generating, organizing, validating, and reviewing Standard Operating Procedure (SOP) chapters related to student mental wellness crisis response.

The system uses a modular agent architecture, keyword-based Retrieval-Augmented Generation (RAG), evidence validation, audit logging, checkpoint management, and a publication gate.

The project contains 13 predefined SOP chapters. Generated content is treated as a draft and requires human review before any institutional use.

## 2. Project Objectives

- Organize 13 SOP chapters into a structured workflow.
- Retrieve relevant information from source documents.
- Associate generated chapter drafts with supporting evidence.
- Identify missing or weak evidence.
- Save chapter drafts for later review.
- Maintain audit logs of important operations.
- Support chapter regeneration and checkpoint-based processing.
- Prevent incomplete or unvalidated chapters from passing the publication gate.

## 3. Technology Stack

- Programming Language: Python
- Data Validation: Pydantic
- Retrieval: Keyword-based text matching
- Configuration: python-dotenv
- Testing: pytest
- Code Coverage: pytest-cov
- Data Storage: JSON and JSONL
- Development Environment: Visual Studio Code

## 4. Main Features

### 4.1 SOP Chapter Management
The system defines 13 chapters covering student support, crisis identification, emergency response, confidentiality, documentation, recovery, and continuous improvement.

### 4.2 Evidence Retrieval
The RAG module loads text documents, splits them into overlapping chunks, and retrieves relevant content using keyword matching.

### 4.3 Evidence Validation
The evidence validator checks for missing evidence, empty supporting text, and missing source identifiers.

### 4.4 Confidence Checks
The retrieval module classifies results as:
- evidence_found
- low_confidence
- no_evidence

The confidence value is a heuristic score, not a statistically calibrated probability.

### 4.5 Audit Logging
Important events are recorded in a JSONL audit log with timestamps and event details.

### 4.6 Draft Storage
Generated chapter drafts are stored separately as JSON files in `data/drafts/`.

### 4.7 Checkpoint Management
The runner saves accepted chapter IDs and skips previously completed chapters during later runs.

### 4.8 Targeted Chapter Repair
Individual chapters can be regenerated using the repair command.

### 4.9 Publication Gate
The publication gate checks whether all 13 expected chapters are present, accepted, and supported by evidence. It also detects duplicate and unexpected chapters.

## 5. Project Structure

```text
Johan_Brown_SOP_Agent/
│
├── app/
│   ├── __init__.py
│   ├── audit.py
│   ├── chapters.py
│   ├── checkpoint.py
│   ├── cli.py
│   ├── config.py
│   ├── draft_store.py
│   ├── evidence.py
│   ├── generator.py
│   ├── models.py
│   ├── publication.py
│   ├── rag.py
│   ├── repair.py
│   ├── report.py
│   └── runner.py
│
├── data/
│   ├── drafts/
│   ├── audit_log.jsonl
│   ├── checkpoint.json
│   └── sample_sop_source.txt
│
├── tests/
│   ├── test_audit.py
│   ├── test_checkpoint.py
│   ├── test_cli.py
│   ├── test_config.py
│   ├── test_draft_store.py
│   ├── test_evidence.py
│   ├── test_generator.py
│   ├── test_publication.py
│   ├── test_rag.py
│   ├── test_rag_security.py
│   ├── test_repair.py
│   ├── test_report.py
│   └── test_runner.py
│
├── docs/
├── .env.example
├── requirements.txt
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or higher
- pip
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Johan_Brown_SOP_Agent
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL after publishing the project.

### Step 2: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

The current prototype uses the mock provider configuration.

## 7. Running the Application

Run these commands from the project root with the virtual environment activated.

### Generate one chapter

```powershell
python -m app.cli --chapter CH-01
```

### Repair a specific chapter

```powershell
python -m app.cli --repair CH-05
```

### Process all unfinished chapters

```powershell
python -m app.cli --run-all
```

### Display saved progress

```powershell
python -m app.cli --show-progress
```

### Display command help

```powershell
python -m app.cli --help
```

## 8. Running Tests

Run the complete test suite:

```powershell
python -m pytest -v
```

Run tests with code coverage:

```powershell
python -m pytest --cov=app --cov-report=term-missing
```

The latest recorded test run during development:

- Total tests: 35
- Passed: 35
- Failed: 0
- Overall code coverage: 94%

These results reflect the development environment at the time of testing. Run the commands again to verify the current repository.

## 9. Sample Source Document

The project includes:

`data/sample_sop_source.txt`

Document ID: SRC-001

This is an illustrative training document used to demonstrate evidence retrieval and validation. It is not an authoritative clinical guideline, emergency protocol, or approved institutional policy.

## 10. Current Implementation Status and Limitations

This project is a working prototype, not a production-ready mental health decision-support system.

Current limitations:

1. The chapter generator uses mock-based generation rather than a live LLM provider.
2. RAG currently uses keyword matching, not embedding-based or vector-database retrieval.
3. Confidence scores are heuristic indicators.
4. The included sample source is illustrative and has limited coverage.
5. Generated chapters require qualified human review.
6. The checkpoint currently records accepted chapters; chapters requiring review may be processed again.
7. The publication gate checks structural and evidence conditions but does not establish clinical, legal, or institutional approval.

No generated SOP should be adopted as an institutional emergency or clinical procedure without review and approval by qualified professionals and relevant institutional authorities.

## 11. Future Improvements

- Integrate a real LLM provider.
- Implement embedding-based retrieval and a vector database.
- Improve source versioning, jurisdiction checks, and evidence traceability.
- Add stronger unsupported-claim and contradiction detection.
- Add provider timeout, retry, and recovery handling.
- Improve checkpoint recovery and audit failure handling.
- Expand fault-injection and integration testing.
- Add a human review and approval interface.

## 12. Conclusion

The prototype demonstrates a modular Python workflow for SOP chapter generation, evidence retrieval, validation, audit logging, checkpoint management, targeted repair, automated testing, and publication checks.

Its primary purpose is to support structured SOP drafting and review, with human approval remaining essential before real-world use.