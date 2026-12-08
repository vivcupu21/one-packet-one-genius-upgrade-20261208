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


def validate(text):
    """Return an error string if the text breaks the bounty gate, else None."""
    if not text:
        return "error: empty sentence"
    if len(text) > MAX_CHARS:
        return "error: sentence is %d chars, over the 180 limit" % len(text)
    if "\n" in text or "\r" in text:
        return "error: entry must be exactly one line"
    if text.count(".") != 1 or not text.endswith("."):
        return "error: entry must be exactly one sentence"
    return None


def resolve_out_dir():
    """First writable output directory: $MAKEFUN_OUTPUT_DIR, /output, ./output."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".makefun-write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return candidates[-1]


def main():
    text = SENTENCE.strip()
    err = validate(text)
    if err:
        print(err, file=sys.stderr)
        return 1

    out_dir = resolve_out_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print("wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
