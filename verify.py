"""Verify all attainable consecutive magic constants and the unrestricted maximum."""
import csv
from math import factorial
from pathlib import Path

from windows import candidates


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify_square(square, constant):
    cells = [v for row in square for v in row]
    check(len(square) == 9 and all(len(row) == 9 for row in square), "shape")
    check(len(set(cells)) == 81, "repeated entry")
    for value in [*cells, constant]:
        check(sorted(str(value)) == list("0123456789"), "digits")
    lines = list(square) + list(zip(*square))
    lines.extend(([square[i][i] for i in range(9)], [square[i][8-i] for i in range(9)]))
    check(all(sum(line) == constant for line in lines), "line sum")


def load_csv(name):
    with (Path(__file__).parent / name).open(encoding="utf-8", newline="") as f:
        return [list(map(int, row)) for row in csv.reader(f)]


def construct():
    high = [103468,103486,103648,103684,103846,104386,108364,108463,148306]
    low = [2579,2597,2759,2795,2957,2975,5279,5297,5972]
    def index(a, b):
        return 3 * (a % 3) + (b % 3)
    square = []
    for row in range(9):
        a, b = divmod(row, 3)
        entries = []
        for col in range(9):
            c, d = divmod(col, 3)
            entries.append(10000 * high[index(a-d, b+c)] + low[index(a+d, b-c)])
        square.append(entries)
    return square


def allowed_counts(window, constant, split):
    lower, upper = window[:split], window[split:]
    choices = []
    for k in range(10):
        j = 9-k
        if k > len(lower) or j > len(upper):
            continue
        least = sum(lower[:k]) + sum(upper[:j])
        greatest = sum(lower[len(lower)-k:]) + sum(upper[len(upper)-j:])
        if least <= constant <= greatest:
            choices.append(k)
    return choices


def main():
    square = construct()
    check(square == load_csv("square.csv"), "worked example differs from construction")
    verify_square(square, 9876543210)
    check(10 * 1023456789 > 9876543210, "order bound")
    print("Distinct entries, all digits, all 20 lines verified. Joint maximum: order 9, sum 9876543210.")
    print("Distinct labeled squares in this family:", factorial(9)**2)

    windows = dict(candidates())
    check(len(windows) == 14 and min(windows) == 9345821706 and max(windows) == 9841537620,
          "candidate list")
    largest = windows[max(windows)]
    ranks = load_csv("kogel-ranks.csv")
    check(sorted(i for row in ranks for i in row) == list(range(81)), "rank set")
    verify_square([[largest[i] for i in row] for row in ranks], max(windows))
    print("Puzzle 849 Q1: 14 candidate windows. Kogel's arrangement attains 9841537620.")

    excluded = {9431750268: 79, 9564027381: 37, 9675203148: 64, 9802364715: 1}
    for value, split in excluded.items():
        options = allowed_counts(windows[value], value, split)
        check(not options or split < 9 * min(options) or split > 9 * max(options),
              "split does not exclude this candidate")
        print(f"Excluded {value}: {split} low entries, possible low counts per row {options}")

    realized = {max(windows)}
    for path in sorted(Path(__file__).with_name("consecutive").glob("*.csv")):
        value = int(path.stem)
        witness = load_csv(path.relative_to(Path(__file__).parent))
        verify_square(witness, value)
        check(tuple(sorted(cell for row in witness for cell in row)) == windows[value],
              f"Entries are not the full consecutive window for {value}")
        check(value not in realized, f"Duplicate witness file for {value}")
        realized.add(value)
    check(realized == set(windows) - set(excluded), "Incomplete classification")
    print(f"Puzzle 849 Q2 minimum: {min(realized)}. Exactly {len(realized)} magic constants.")


if __name__ == "__main__":
    main()
