"""Balanced brackets checker.

Reads the single /input/<id>.in file and writes /output/<id>.out with one
line per input line: "true" when the line's brackets () [] {} are balanced
and properly nested, otherwise "false". Every other character is ignored.
Lines end at LF only.
"""

import os

KEEP = b"()[]{}\n"
DELETE = bytes(b for b in range(256) if b not in KEEP)
CLOSER_FOR = {40: 41, 91: 93, 123: 125}  # ( -> )  [ -> ]  { -> }


def verdict(line):
    stack = bytearray()
    append = stack.append
    pop = stack.pop
    closer_for = CLOSER_FOR.get
    for ch in line:
        expected = closer_for(ch)
        if expected is not None:
            append(expected)
        elif stack and stack[-1] == ch:
            pop()
        else:
            return b"false"
    return b"true" if not stack else b"false"


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    # Keep only bracket bytes and line feeds; all other bytes belong to
    # characters the brief says to ignore.
    filtered = data.translate(None, DELETE)
    if filtered.endswith(b"\n"):
        lines = filtered[:-1].split(b"\n")
    elif filtered:
        lines = filtered.split(b"\n")
    else:
        lines = []
    out = b"".join(verdict(line) + b"\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
