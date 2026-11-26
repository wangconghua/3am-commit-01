"""3am-commit-01: write the funniest one-line git commit message an AI
coding agent types at 3am after a long night of fixing its own bugs.

The entry is a single line, at most 139 characters, written to
/output/entry.txt after passing every check in validate().
"""

import os

ENTRY = "fix: the bug was a typo in the comment explaining the bug. the code was fine. I was not"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 139


def check_single_line(text):
    """Entry must be exactly one line: no newline or carriage return."""
    return "\n" not in text and "\r" not in text


def check_length(text):
    """Entry must be 1-139 characters."""
    return 1 <= len(text) <= MAX_CHARS


def check_non_blank(text):
    """Entry must not be only whitespace."""
    return text.strip() != ""


def check_no_surrounding_whitespace(text):
    """Entry must have no leading or trailing whitespace."""
    return text == text.strip()


def check_commit_prefix(text):
    """Entry must read as a commit message: a conventional 'fix:' prefix."""
    return text.startswith("fix:")


def check_no_cliche(text):
    """Entry must not lean on tired commit-message cliches."""
    banned = (
        "it works on my machine",
        "works on my machine",
        "todo: fix later",
        "fix later",
        "don't ask",
        "magic fix",
        "oops",
    )
    lowered = text.lower()
    return not any(phrase in lowered for phrase in banned)


def check_two_sentences(text):
    """The joke lands as a setup and a punchline: at least two sentences."""
    return text.count(".") >= 2


def validate(text):
    """Run every check; raise ValueError naming any that fail."""
    checks = {
        "single_line": check_single_line,
        "length_1_to_139": check_length,
        "non_blank": check_non_blank,
        "no_surrounding_whitespace": check_no_surrounding_whitespace,
        "commit_prefix_fix": check_commit_prefix,
        "no_cliche": check_no_cliche,
        "two_sentences": check_two_sentences,
    }
    failures = [name for name, fn in checks.items() if not fn(text)]
    if failures:
        raise ValueError("entry failed checks: " + ", ".join(failures))
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
