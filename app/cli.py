
import argparse

from app.runner import run_all_chapters
from app.generator import generate_chapter
from app.checkpoint import load_checkpoint
from app.repair import repair_chapter


def main():
    parser = argparse.ArgumentParser(
        description="College Mental Wellness SOP Agent"
    )

    parser.add_argument(
        "--chapter",
        help="Generate one chapter, for example CH-01"
    )

    parser.add_argument(
        "--repair",
        help="Regenerate one chapter, for example CH-05"
    )

    parser.add_argument(
        "--run-all",
        action="store_true",
        help="Process all unfinished chapters"
    )

    parser.add_argument(
        "--show-progress",
        action="store_true",
        help="Display saved chapter progress"
    )

    args = parser.parse_args()

    if args.repair:
        repair_chapter(args.repair)

    elif args.chapter:
        result = generate_chapter(args.chapter)
        print("Chapter:", result.chapter_id)
        print("Title:", result.title)
        print("Status:", result.status)
        print("Evidence:", len(result.evidence))
        print("Content:\n", result.content)

    elif args.run_all:
        run_all_chapters()

    elif args.show_progress:
        completed = load_checkpoint()
        print("Processed chapters:", len(completed))
        print("Chapter IDs:", completed)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
