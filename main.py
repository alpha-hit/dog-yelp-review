#!/usr/bin/env python3
"""A dog's one-line Yelp review, written by the dog (via this program).

Writes entry.txt: a single original one-line Yelp review from a dog's
point of view. The review quotes true stats about this very file, so the
entry is verifiably derived from the repo. Deterministic, stdlib only.
"""

import os

MIN_WORDS = 30
MAX_WORDS = 60


def source_stats(path):
    """Count honest stats about this source file."""
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    here = os.path.dirname(path)
    todos = sum(1 for ln in lines if "TODO" in ln)
    comments = sum(1 for ln in lines if ln.strip().startswith("#"))
    funcs = sum(1 for ln in lines if ln.startswith("def "))
    tests = sum(1 for name in os.listdir(here)
                if name.startswith("test_") and name.endswith(".py"))
    longest = max((len(ln) for ln in lines), default=0)
    return {
        "files": 1,
        "lines": len(lines),
        "todos": todos,
        "comments": comments,
        "funcs": funcs,
        "tests": tests,
        "longest": longest,
    }


def plural(n, singular, plural_form=None):
    """Return '1 comment' / '3 TODOs' style wording."""
    if n == 1:
        return "1 %s" % singular
    return "%d %s" % (n, plural_form or (singular + "s"))


def build_review(stats):
    """Build the one-line review from the file's own stats."""
    return (
        "Five stars for the all-you-can-sniff menu and the complimentary "
        "belly rubs, but I'm docking one because the chef — a "
        "%(files)d-file, %(lines)d-line program with %(todos)s, "
        "%(tests)d tests, %(comments)s and a longest line of "
        "%(longest)d characters — spent the whole shift typing instead "
        "of dropping food on the floor like a professional."
        % {
            "files": stats["files"],
            "lines": stats["lines"],
            "todos": plural(stats["todos"], "TODO", "TODOs"),
            "tests": stats["tests"],
            "comments": plural(stats["comments"], "comment"),
            "longest": stats["longest"],
        }
    )


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    stats = source_stats(os.path.join(here, "main.py"))
    review = build_review(stats)
    words = review.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise SystemExit(
            "entry must be %d-%d words, got %d" % (MIN_WORDS, MAX_WORDS, len(words))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(review + "\n")
    # Read-back verification: exactly one line, valid UTF-8, same words.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == review + "\n", "entry.txt does not match the review"
    assert written.count("\n") == 1, "entry.txt must be exactly one line"
    assert len(written.split()) == len(words), "word count changed on write"
    print("wrote %s (%d words, %d lines in main.py)"
          % (path, len(words), stats["lines"]))


if __name__ == "__main__":
    main()
