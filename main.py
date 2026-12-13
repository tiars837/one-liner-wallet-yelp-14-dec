"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the entry text to /output/entry.txt (or ./output/entry.txt when
/output does not exist, for local runs). The grader mounts /output, so
only its contents are cleared, never the directory itself.
"""

import os
import shutil

ENTRY = (
    "★★☆☆☆: $14.99/month for a meditation app unopened since March, "
    "then 2 a.m. you bought an $89 decorative sword. "
    "I'm not a wallet anymore, I'm a crime scene with a zipper."
)


def output_dir() -> str:
    if os.path.isdir("/output"):
        return "/output"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def clear_contents(path: str) -> None:
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main() -> None:
    out = output_dir()
    clear_contents(out)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and check the gate: 1-199 UTF-8 characters, one line,
    # not whitespace-only.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 199, len(written)
    assert "\n" not in written
    assert written.strip()


if __name__ == "__main__":
    main()
