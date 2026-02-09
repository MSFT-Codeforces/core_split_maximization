
import os
import re
from typing import List, Tuple

_INT_RE = re.compile(r"^[+-]?\d+$")


def _parse_int(tok: str) -> int:
    if not _INT_RE.match(tok):
        raise ValueError(f"token '{tok}' is not a valid integer")
    return int(tok)


def _ceil_div(a: int, b: int) -> int:
    # b > 0
    return -(-a // b)


def _max_depth_upper_bound(n: int) -> int:
    """
    Upper bound on the number of activations along any root-to-leaf path.

    Each activation replaces x by floor(x/4) or floor(x/7), and floor(x/4) is the
    *largest* possible child, hence yields the *maximum* possible depth.
    """
    d = 0
    x = n
    while x >= 7:
        d += 1
        x //= 4
    return d


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    # ---- Parse input (strict token count) ----
    in_tokens = input_text.split()
    if not in_tokens:
        return (False, "Input: empty or whitespace only")

    try:
        t = _parse_int(in_tokens[0])
    except ValueError as e:
        return (False, f"Input: failed to parse t as integer: {e}")

    if not (1 <= t <= 10**4):
        return (False, f"Input: t={t} is out of range [1..10000]")

    if len(in_tokens) != 1 + t:
        return (False, f"Input: expected exactly {1+t} integers (t and n values), got {len(in_tokens)}")

    ns: List[int] = []
    for case_idx in range(1, t + 1):
        try:
            n = _parse_int(in_tokens[case_idx])
        except ValueError as e:
            return (False, f"Input: failed to parse n for case {case_idx}: {e}")
        if not (1 <= n <= 10**18):
            return (False, f"Input: case {case_idx} has n={n} out of range [1..1e18]")
        ns.append(n)

    # ---- Output strict whitespace rules ----
    if "\r" in output_text:
        return (False, r"Output: contains carriage return (\r); only Unix newlines are allowed")

    if output_text == "":
        return (False, f"Output: expected {t} lines, got empty output")

    # Allow at most one trailing newline at EOF.
    if output_text.endswith("\n\n"):
        return (False, "Output: more than one trailing newline at EOF is not allowed")

    # Disallow trailing whitespace other than an optional single trailing '\n'.
    if output_text and output_text[-1].isspace() and output_text[-1] != "\n":
        return (False, "Output: trailing whitespace at EOF is not allowed (only an optional final newline)")

    # Split into lines, removing exactly one trailing newline if present.
    lines = output_text.split("\n")
    if output_text.endswith("\n") and lines and lines[-1] == "":
        lines.pop()

    if len(lines) != t:
        return (False, f"Output: expected exactly {t} lines, got {len(lines)}")

    # ---- Validate each case line ----
    for i, line in enumerate(lines, start=1):
        if line == "":
            return (False, f"Case {i}: empty line; expected two integers 'C O'")

        # Strict: no leading/trailing whitespace on each line
        if line.strip() != line:
            return (False, f"Case {i}: leading/trailing whitespace on the line is not allowed")

        parts = line.split()
        if len(parts) != 2:
            return (False, f"Case {i}: expected exactly 2 tokens on the line, got {len(parts)}")

        try:
            C = _parse_int(parts[0])
            O = _parse_int(parts[1])
        except ValueError as e:
            return (False, f"Case {i}: {e}")

        # Basic semantic constraints implied by the statement
        if C < 1:
            return (False, f"Case {i}: C={C} is invalid; number of cores must be >= 1")
        if O < 0:
            return (False, f"Case {i}: O={O} is invalid; number of activations must be >= 0")

        # Structural feasibility from the operation definition only:
        # start with 1 core; each activation removes 1 core and adds either 2 or 3 cores.
        # Let a=#Quarter, b=#Heptic. Then:
        #   O=a+b
        #   C = 1 + a + 2b
        # => b = C-1-O must satisfy 0 <= b <= O.
        b = C - 1 - O
        if b < 0 or b > O:
            lo = _ceil_div(C - 1, 2)
            hi = C - 1
            return (
                False,
                f"Case {i}: (C={C}, O={O}) is structurally impossible; must satisfy "
                f"ceil((C-1)/2) <= O <= C-1 (i.e., {lo} <= O <= {hi})",
            )

        n = ns[i - 1]

        # Trivial forced case: if n < 7, no activation is legal at all.
        if n < 7:
            if not (C == 1 and O == 0):
                return (
                    False,
                    f"Case {i}: n={n} < 7 so no activations are possible; output must be '1 0', got '{C} {O}'",
                )

        # Sanity upper bounds derived from rules (do not require solving optimality):
        # Any root-to-leaf path has at most d activations, where d is maximized by always dividing by 4.
        # With branching <= 3, maximum leaves <= 3^d and maximum internal nodes <= (3^d - 1)/2.
        d = _max_depth_upper_bound(n)
        max_C = pow(3, d)
        if C > max_C:
            return (
                False,
                f"Case {i}: C={C} is impossible for n={n}; structural upper bound is 3^d with d={d}, i.e. C <= {max_C}",
            )
        max_O = (max_C - 1) // 2
        if O > max_O:
            return (
                False,
                f"Case {i}: O={O} is impossible for n={n}; structural upper bound with depth d={d} is O <= (3^d-1)/2 = {max_O}",
            )

    return (True, "OK")


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        raise SystemExit(2)

    with open(in_path, "r", encoding="utf-8") as f:
        input_text = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text = f.read()

    ok, _reason = check(input_text, output_text)
    print("True" if ok else "False")
