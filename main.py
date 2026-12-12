"""Funniest loading screen tip for real life.

Writes one loading-screen-style tip for everyday adult life to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

TIP = (
    "Tip: Load every grocery bag onto one arm; "
    "a second trip would dishonor your entire household."
)


def main():
    # Gate self-check: one sentence, at most 25 words, 1-160 characters.
    assert 1 <= len(TIP) <= 160, "tip must be 1-160 characters"
    assert len(TIP.split()) <= 25, "tip must be at most 25 words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
