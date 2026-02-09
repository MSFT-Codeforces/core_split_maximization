"""
Memoized DP solution for maximizing the number of cores after repeated splits,
with a tie-breaker minimizing the number of activations.
"""

import sys


def compute_best_result(start_energy: int) -> tuple:
    """
    Compute the pair (max_cores, min_activations_among_max) for one test case.

    Args:
        start_energy: The initial core energy n.

    Returns:
        A tuple (max_cores, min_activations_among_max).
    """
    memoized_result = {energy: (1, 0) for energy in range(1, 7)}

    pending_stack = [start_energy]
    while pending_stack:
        current_energy = pending_stack[-1]

        if current_energy in memoized_result:
            pending_stack.pop()
            continue

        quarter_child_energy = current_energy // 4
        heptic_child_energy = current_energy // 7

        if quarter_child_energy not in memoized_result:
            pending_stack.append(quarter_child_energy)
            continue

        if heptic_child_energy not in memoized_result:
            pending_stack.append(heptic_child_energy)
            continue

        quarter_child_cores, quarter_child_activations = memoized_result[
            quarter_child_energy
        ]
        heptic_child_cores, heptic_child_activations = memoized_result[
            heptic_child_energy
        ]

        quarter_option = (
            2 * quarter_child_cores,
            1 + 2 * quarter_child_activations,
        )
        heptic_option = (
            3 * heptic_child_cores,
            1 + 3 * heptic_child_activations,
        )

        if quarter_option[0] > heptic_option[0]:
            memoized_result[current_energy] = quarter_option
        elif quarter_option[0] < heptic_option[0]:
            memoized_result[current_energy] = heptic_option
        else:
            if quarter_option[1] < heptic_option[1]:
                memoized_result[current_energy] = quarter_option
            else:
                memoized_result[current_energy] = heptic_option

        pending_stack.pop()

    if start_energy <= 6:
        return 1, 0
    return memoized_result[start_energy]


def main() -> None:
    """
    Read input, solve all test cases, and print results.

    Input format:
        t
        n1
        n2
        ...
        nt

    Output format:
        For each test case, print: C O
    """
    input_stream = sys.stdin.buffer

    first_line = input_stream.readline()
    test_cases = int(first_line)

    output_lines = []
    for test_case_index in range(test_cases):
        line = input_stream.readline()
        energy_value = int(line)
        max_cores, min_activations = compute_best_result(energy_value)
        output_lines.append(f"{max_cores} {min_activations}")

    sys.stdout.write("\n".join(output_lines))


if __name__ == "__main__":
    main()