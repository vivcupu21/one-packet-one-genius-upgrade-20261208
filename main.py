#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- make.fun entry.

Writes a single vivid sentence (at most 180 characters) naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to entry.txt in the output directory.

Stdlib only. No network, no input files, no third-party packages.
"""

import os
import sys

SENTENCE = (
    "Whisk a knob of cold butter and white miso into the steaming noodles "
    "until the broth turns glossy and nutty-sweet, then finish with "
    "crackling sage and a whisper of lemon zest."
)

MAX_CHARS = 180


def main():
    text = SENTENCE.strip()
    if not text:
        print("error: empty sentence", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("error: sentence is %d chars, over the 180 limit" % len(text),
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        # Fall back to a writable directory (local testing).
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    print("wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
