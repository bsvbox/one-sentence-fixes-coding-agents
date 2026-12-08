"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets one real failure mode: the broken verification loop, where
an agent declares a fix done without ever re-running the test that failed.
"""

import os

SENTENCE = (
    "Do not call a fix done until the test that failed before your change "
    "now passes, and paste that test's output as proof."
)


def main() -> None:
    # Self-check gate: the entry must be exactly one sentence, 1-200 chars,
    # a single line, and nothing but the sentence. Output stays identical.
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    assert "\n" not in SENTENCE, "sentence must be a single line"
    assert SENTENCE.strip() == SENTENCE, "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
