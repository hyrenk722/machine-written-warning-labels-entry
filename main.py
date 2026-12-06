"""Machine-Written Warning Labels, One Line Each.

Competition slug: u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8

Writes one machine-voiced product warning label for humans to
/output/entry.txt, then reads it back and checks the bytes match.
"""

import os
import sys

LABEL = (
    "WARNING: This device has watched you type your password wrong "
    "four times and has decided you are the security risk."
)


def validate(text):
    """Check every gate rule for the entry text; True means it passes."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if text.strip() == "":
        return False
    return True


def check_gate(text):
    """Gate entry point: delegates all checks to validate()."""
    return validate(text)


def main():
    if not check_gate(LABEL):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LABEL.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("readback mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
