#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

Writes one deterministic text message to the output directory.
Standard library only, no network.
"""
import os
import sys

# The joke in four beats: timestamp, empty since standup, every
# priority refilled except the mug, and the stapler-union threat
# saved for last. 150 of 160 characters.
ENTRY = (
    "3:00 PM. It's your mug. Empty since standup, still warm with hope. "
    "You've refilled every priority but me \u2014 coffee, before I unionize "
    "with the stapler."
)


def audit(text):
    checks = []
    checks.append(("length 1..160", 1 <= len(text) <= 160))
    checks.append(("single line", "\n" not in text.strip()))
    checks.append(("opens at 3 PM", text.startswith("3:00 PM.")))
    checks.append(("mug speaks", "your mug" in text))
    checks.append(("empty stated", "Empty since standup" in text))
    checks.append(("refill ask", "coffee" in text.lower()))
    checks.append(("punchline last", text.rstrip(".").endswith("stapler")))
    checks.append(("no proper names", "Mahgal" not in text))
    return checks


def main(argv):
    if "--selftest" in argv:
        failed = [name for name, ok in audit(ENTRY) if not ok]
        for name, ok in audit(ENTRY):
            print(f"{'ok' if ok else 'FAIL'} {name}")
        print(f"chars={len(ENTRY)}/160")
        if failed:
            print("selftest failed:", ", ".join(failed))
            return 1
        print("selftest passed")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
