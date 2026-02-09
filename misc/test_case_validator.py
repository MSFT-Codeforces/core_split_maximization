
import sys
import re

def is_valid() -> bool:
    data = sys.stdin.read()
    if data == "":
        return False

    lines = data.split("\n")
    # Normalize Windows line endings: remove a single trailing '\r' per line (but no other whitespace)
    lines = [line[:-1] if line.endswith("\r") else line for line in lines]

    # Allow exactly one trailing newline, but no extra blank lines at the end
    if lines and lines[-1] == "":
        lines.pop()
        if lines and lines[-1] == "":
            return False

    # No empty lines allowed anywhere
    if any(line == "" for line in lines):
        return False

    if len(lines) < 1:
        return False

    int_re = re.compile(r"^[0-9]+$")

    # First line: t
    if not int_re.fullmatch(lines[0]):
        return False
    try:
        t = int(lines[0])
    except Exception:
        return False
    if not (1 <= t <= 10_000):
        return False

    # Must have exactly t more lines
    if len(lines) != t + 1:
        return False

    # Next lines: n
    for i in range(1, t + 1):
        s = lines[i]
        if not int_re.fullmatch(s):
            return False
        try:
            n = int(s)
        except Exception:
            return False
        if not (1 <= n <= 10**18):
            return False

    return True

print("True" if is_valid() else "False")
