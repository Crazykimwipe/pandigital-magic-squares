"""Exact independent certificate for Rivera's Puzzle 849, question 2."""
from collections import deque
import csv
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def pandigital(value):
    return sorted(str(value)) == list("0123456789")


def main():
    path = Path(__file__).with_name("consecutive") / "9345821706.csv"
    with path.open(encoding="ascii", newline="") as file:
        square = [list(map(int, row)) for row in csv.reader(file)]
    require(len(square) == 9 and all(len(r) == 9 for r in square), "Shape")
    values = sorted(n for row in square for n in row)
    require(len(set(values)) == 81 and all(map(pandigital, values)), "Cells")
    lines = square + list(zip(*square))
    lines += [[square[i][i] for i in range(9)], [square[i][8-i] for i in range(9)]]
    magic = sum(square[0])
    require(magic == 9345821706 and pandigital(magic), "Magic constant")
    require(all(sum(line) == magic for line in lines), "Line sums")

    # 1,023,456,789 is the smallest positive ten-digit 0..9 permutation.
    # Every such number has digit sum 45, so a stride of 9 is exhaustive.
    window = deque()
    total = 0
    count = 0
    for n in range(1023456789, values[-1] + 1, 9):
        if not pandigital(n):
            continue
        window.append(n)
        total += n
        if len(window) > 81:
            total -= window.popleft()
        if len(window) != 81:
            continue
        count += 1
        quotient, remainder = divmod(total, 9)
        if not remainder and pandigital(quotient):
            require(list(window) == values and quotient == magic, "Smaller eligible window")
            require(n == values[-1], "Unexpected window endpoint")
            print(f"First eligible window is number {count}: {values[0]} .. {values[-1]}.")
            print(f"81 consecutive entries, all 20 sums correct. Minimum = {magic}.")
            return
    raise ValueError("The witness is absent from the ordered sequence")


if __name__ == "__main__":
    main()
