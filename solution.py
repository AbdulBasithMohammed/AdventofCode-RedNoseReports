"""Advent of Code 2024 - Day 2: Red-Nosed Reports.

A report is "safe" when both rules hold:
  1. The levels are either all increasing or all decreasing.
  2. Any two adjacent levels differ by at least 1 and at most 3.

Part 2 adds the Problem Dampener: an unsafe report still counts as safe
if removing a single level would make it safe.
"""


def is_safe(levels):
    """Return True if the report satisfies both safety rules."""
    # Differences between each pair of adjacent levels.
    diffs = [b - a for a, b in zip(levels, levels[1:])]

    # Rule 1: all increasing (every diff > 0) or all decreasing (every diff < 0).
    all_increasing = all(d > 0 for d in diffs)
    all_decreasing = all(d < 0 for d in diffs)

    # Rule 2: each step is between 1 and 3 (inclusive) in magnitude.
    gradual = all(1 <= abs(d) <= 3 for d in diffs)

    return (all_increasing or all_decreasing) and gradual


def is_safe_with_dampener(levels):
    """Return True if the report is safe, or becomes safe after removing one level."""
    if is_safe(levels):
        return True
    # Try dropping each level in turn and see if any result is safe.
    for i in range(len(levels)):
        if is_safe(levels[:i] + levels[i + 1:]):
            return True
    return False


def main():
    safe_count = 0
    safe_count_dampened = 0

    with open("reports.txt") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            levels = [int(n) for n in line.split()]
            if is_safe(levels):
                safe_count += 1
            if is_safe_with_dampener(levels):
                safe_count_dampened += 1

    print("Part 1:", safe_count)
    print("Part 2:", safe_count_dampened)


if __name__ == "__main__":
    main()
