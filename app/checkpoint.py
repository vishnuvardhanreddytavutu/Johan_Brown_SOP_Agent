
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CHECKPOINT_FILE = BASE_DIR / "data" / "checkpoint.json"


def save_checkpoint(completed_chapters):
    """Save the list of completed chapter IDs."""

    CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)

    data = {
        "completed_chapters": completed_chapters
    }

    CHECKPOINT_FILE.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8"
    )

    return data


def load_checkpoint():
    """Load saved chapter progress safely."""

    if not CHECKPOINT_FILE.exists():
        return []

    try:
        data = json.loads(
            CHECKPOINT_FILE.read_text(encoding="utf-8")
        )

        completed = data.get("completed_chapters", [])

        if not isinstance(completed, list):
            return []

        return completed

    except (json.JSONDecodeError, OSError):
        return []

