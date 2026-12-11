
from app.chapters import CHAPTERS
from app.generator import generate_chapter
from app.checkpoint import save_checkpoint, load_checkpoint
from app.draft_store import save_draft


def run_all_chapters():
    """Process chapters, save drafts, and checkpoint accepted results."""

    completed = load_checkpoint()
    results = []

    for chapter in CHAPTERS:
        chapter_id = chapter["id"]

        if chapter_id in completed:
            print(f"Skipping {chapter_id}: already completed")
            continue

        print(f"Processing {chapter_id}...")

        try:
            result = generate_chapter(chapter_id)
            results.append(result)

            save_draft(result)
            print(f"Draft saved: {chapter_id}")

            if result.status == "accepted":
                if chapter_id not in completed:
                    completed.append(chapter_id)

                save_checkpoint(completed)
                print(f"Completed {chapter_id}")

            else:
                print(
                    f"Review required for {chapter_id} | "
                    f"Status: {result.status}"
                )

            print(f"Evidence: {len(result.evidence)}")

        except Exception as error:
            print(f"Error processing {chapter_id}: {error}")
            continue

    print("\nProcessing summary")
    print("Accepted chapters:", len(completed))
    print("Total chapters:", len(CHAPTERS))
    print("Pending review:", len(CHAPTERS) - len(completed))

    return results
