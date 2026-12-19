#!/usr/bin/env python3
"""Entry for make.fun's "The One Reply That Ends Any Group-Chat Argument".

The whole deliverable is one message, so this program just carries the line,
guards it against the gate's limits and writes it to /output/entry.txt.
"""
import os

LINE = "Court is adjourned. You're both right. Next one to send a paragraph buys snacks."


def write_entry(out_dir: str) -> str:
    """Write the judged text and return the path it landed on."""
    text = LINE.strip()
    if not (1 <= len(text) <= 280) or not text.strip():
        raise ValueError("the gate takes 1..280 characters of non-blank UTF-8 text")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"the judge brief asks for 25 words or fewer, this line has {words}")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main() -> None:
    path = write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE.strip():
        raise SystemExit("entry.txt did not round-trip")
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
