"""Entry for make.fun: The Funniest Excuse for Missing a Meeting.

Writes one fixed excuse sentence to /output/entry.txt (with fallbacks for
local runs). Deterministic: no network, clock, or randomness.
"""

import os
import sys

LINE = (
    "Sorry, I set three alarms, named them all after you, "
    "and still managed to disappoint every single one."
)


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 150, "gate: 1 to 150 characters"
    assert len(LINE.split()) <= 20, "brief: at most 20 words"
    assert LINE.endswith(".") and LINE.count(".") == 1, "one sentence"
    assert "\n" not in LINE and "\u2014" not in LINE, "one line, no em dash"
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
