
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DRAFTS_DIR = BASE_DIR / "data" / "drafts"


def save_draft(chapter):
    """Save one generated chapter as a JSON file."""

    DRAFTS_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DRAFTS_DIR / f"{chapter.chapter_id}.json"

    file_path.write_text(
        json.dumps(chapter.model_dump(), indent=4),
        encoding="utf-8"
    )

    return file_path


def load_draft(chapter_id):
    """Load a previously saved chapter draft."""

    file_path = DRAFTS_DIR / f"{chapter_id}.json"

    if not file_path.exists():
        return None

    return json.loads(
        file_path.read_text(encoding="utf-8")
    )
