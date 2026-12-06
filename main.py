#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

Writes one line naming the vibe our codebase gives off to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence — the same
bytes on every run.
"""

LINE = (
    "Our codebase treats every bounty like a heist: anchor the root with "
    "drand, freshness.json as the alibi, and a bundle-check-submit loop "
    "that never trusts its own first draft."
)


def main() -> None:
    import os

    if not 1 <= len(LINE) <= 199:
        raise ValueError(
            f"entry line is {len(LINE)} characters; must be 1-199"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
