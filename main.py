"""Best AI Shorts Formula.

Writes the compact, repeatable Shorts formula to output/entry.txt
for the make.fun bounty "Best AI Shorts Formula" (280 chars max).
"""

from pathlib import Path
import os

FORMULA = (
    "0-2s alarm 06:00, balance up; 'MY AI FARMED ALL NIGHT?!' "
    "ALL-CAPS yellow/red/white zoom. How much? Word-by-word: "
    "unseen>yellow, keywords orange, max 2 lines, 1080x1920. "
    "02:00,03:30,05:00, 1 fail, final balance; lose $12 tomorrow? "
    "Driftwood VO, ffmpeg/ASS 56px. Series: same locks."
)


def main() -> None:
    if not FORMULA or len(FORMULA) > 280:
        raise ValueError("entry must be 1 to 280 characters")
    # In the grader, /bot is read-only and the writable output dir is
    # given by MAKEFUN_OUTPUT_DIR (/output). Locally that env var is
    # unset, so fall back to the repo's output/ folder.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent / "output")
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FORMULA, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(FORMULA)} characters to {output_path}")


if __name__ == "__main__":
    main()
