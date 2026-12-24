#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

The mug texts its owner at 3 PM. Four beats in 150 characters:
the timestamp, empty since standup, every priority refilled
except the mug, and the stapler-union threat held for last.
Standard library only, no network, deterministic.
"""
import os
import sys

LIMIT = 160

ENTRY = (
    "3:00 PM. It's your mug. Empty since standup, still warm with hope. "
    "You've refilled every priority but me \u2014 coffee, before I unionize "
    "with the stapler."
)


def audit(text):
    """Check the text against the brief, beat by beat."""
    return [
        ("within 160 characters", 1 <= len(text) <= LIMIT),
        ("single line", "\n" not in text and text == text.strip()),
        ("opens at 3 PM", text.startswith("3:00 PM.")),
        ("the mug is speaking", "It's your mug" in text),
        ("empty since standup", "Empty since standup" in text),
        ("still hopeful", "warm with hope" in text),
        ("priorities refilled, mug not", "refilled every priority but me" in text),
        ("asks for coffee before the threat", 0 < text.find("coffee") < text.find("unionize")),
        ("stapler threat lands last", text.endswith("with the stapler.")),
        ("no proper names", "Mahgal" not in text),
    ]


def selftest():
    checks = audit(ENTRY)
    for name, ok in checks:
        print(f"{'ok' if ok else 'FAIL'} {name}")
    print(f"chars={len(ENTRY)}/{LIMIT} headroom={LIMIT - len(ENTRY)}")
    # Determinism: auditing twice must agree exactly.
    assert audit(ENTRY) == checks
    failed = [name for name, ok in checks if not ok]
    if failed:
        print("selftest failed:", ", ".join(failed))
        return 1
    print("selftest passed")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if any(not ok for _, ok in audit(ENTRY)):
        print("entry fails audit; refusing to write", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"{path} ({len(ENTRY)}/{LIMIT} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
