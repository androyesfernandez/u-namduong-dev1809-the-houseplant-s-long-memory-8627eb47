"""Entry program: leave the houseplant's one-line note in /output/entry.txt."""

import os
import sys

NOTE = "Thank you for almost watering me again; my curled leaf kept the almost."
MAX_CHARS = 200


def check_note(text):
    """Return a problem description, or None when the note fits the gate."""
    if not text.strip():
        return "note is blank"
    if "\n" in text or "\r" in text:
        return "note spans more than one line"
    if len(text) > MAX_CHARS:
        return "note is longer than the gate allows"
    text.encode("utf-8")
    return None


def target_path():
    """Prefer the harness output folder; fall back beside this file locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    problem = check_note(NOTE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    path = target_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = NOTE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != payload:
        print("readback mismatch", file=sys.stderr)
        return 1
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
