"""Write the One Line, 2027 entry text to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Gold will win 2027 by being the only asset in the room "
    "that cannot hallucinate, fork, or beg for a bailout."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry text is outside the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
