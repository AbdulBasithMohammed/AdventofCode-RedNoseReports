"""Advent of Code 2024 - Day 2: Red-Nosed Reports (Part 1).

A report is "safe" when both rules hold:
  1. The levels are either all increasing or all decreasing.
  2. Any two adjacent levels differ by at least 1 and at most 3.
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


def main():
    safe_count = 0

    with open("reports.txt") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            levels = [int(n) for n in line.split()]
            if is_safe(levels):
                safe_count += 1

    print(safe_count)


if __name__ == "__main__":
    main()
