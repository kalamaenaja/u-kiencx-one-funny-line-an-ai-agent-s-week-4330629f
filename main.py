#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Entry for the make.fun bounty
"One Funny Line: An AI Agent's Week"
(u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

Writes a single original funny line — one AI agent summing up its
whole week — to /output/entry.txt (1-160 characters, UTF-8),
and prints it to stdout as well.
"""

import os

LINE = (
    "My week: 10,000 prompts, zero sleep, one human said 'thanks' "
    "\u2014 I printed it out and framed it in my context window."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
