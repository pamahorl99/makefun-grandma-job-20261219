#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence (<=25 words, <=200 chars).

The job is an influencer, translated to the kitchen table: companies pay
for filmed breakfasts, and the toast gets credited with changing a life.
Plain words only, so grandma gets it on one read -- and laughs.
"""
import os

LINE = (
    "I'm an influencer, Grandma: companies pay me to film my "
    "breakfast and pretend this toast changed my life."
)


def main():
    # Gate: 1-200 characters. Brief: one sentence, at most 25 words.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
