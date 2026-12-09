"""Entry for the One Instant Noodle Pack, One Genius Upgrade bounty.

Writes one plain-text sentence describing a single upgrade for a packet
of instant noodles to the output file the grader reads.
"""

from pathlib import Path

ENTRY = "Spoon garlicky chili crisp over steaming noodles: golden fried garlic perfumes scarlet oil, crisp flakes crackle against tender strands, and tingling heat glows to the last bite."


def main() -> None:
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt"), Path("entry.txt")]
    last_error: OSError | None = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
