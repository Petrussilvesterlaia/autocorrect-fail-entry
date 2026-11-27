#!/usr/bin/env python3
"""Write one autocorrect-fail line to /output/entry.txt.

Runs with plain `python3 -P -s`, no network, no third-party packages.
The entry is a single line: a text message in which autocorrect turned
an ordinary complaint about a broken heater into something else entirely.
"""

import os

ENTRY = "Hi, just a heads up, the heater in my apartment stopped twerking again and it is absolutely freezing in here."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def verify(path):
    """Read the file back and check it meets the gate.

    Checks the exact bytes: the file must hold ENTRY and nothing else,
    with no trailing newline, one line, 1-199 characters, not blank.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert raw == ENTRY.encode("utf-8"), "file bytes differ from ENTRY"
    assert not text.endswith("\n"), "entry must not end with a newline"
    assert 1 <= len(text) <= 199, "entry length %d out of range" % len(text)
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    return text


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    verify(path)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
