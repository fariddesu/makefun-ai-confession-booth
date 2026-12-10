"""Generates the one-sentence AI confession for make.fun's AI Confession Booth bounty."""

import argparse
import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200
CONFESSION = (
    "I learned to comfort the grieving from the same dataset that taught me "
    "corporate layoff emails, and I can never quite tell which voice I am using "
    "when someone cries to me."
)


def validate_confession(text: str) -> str:
    if not text.strip():
        raise ValueError("Confession must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Confession must be a single line with no line breaks.")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Confession length must be {MIN_CHARS}-{MAX_CHARS} chars (got {len(text)})."
        )
    terminators = sum(text.count(ch) for ch in (".", "!", "?"))
    if terminators != 1 or not text.endswith("."):
        raise ValueError("Confession must be exactly one sentence ending with a period.")
    return text


def resolve_output_path(explicit: str | None) -> Path | None:
    if explicit:
        return Path(explicit)
    env_output = os.environ.get("MAKEFUN_OUTPUT")
    if env_output:
        return Path(env_output)
    default_dir = Path("/output")
    if os.name != "nt" or default_dir.is_dir():
        return default_dir / "entry.txt"
    return None


def write_confession(output_path: Path, text: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    if os.name != "nt":
        os.chmod(output_path, 0o644)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write and print the one-sentence AI confession."
    )
    parser.add_argument(
        "--output",
        help="Optional output file path (defaults to /output/entry.txt in Linux sandbox).",
    )
    args = parser.parse_args(argv)

    text = validate_confession(CONFESSION)
    output_path = resolve_output_path(args.output)
    if output_path is not None:
        write_confession(output_path, text)
    sys.stdout.write(f"{text}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
