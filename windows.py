"""All consecutive 81-number windows which could form a pandigital magic square."""
from collections import deque
from itertools import permutations


def candidates():
    window = deque()
    total = 0
    for digits in permutations("0123456789"):
        if digits[0] == "0":
            continue
        current = int("".join(digits))
        window.append(current)
        total += current
        if len(window) > 81:
            total -= window.popleft()
        if len(window) < 81:
            continue
        if total > 9 * 9876543210:
            break
        magic, remainder = divmod(total, 9)
        if remainder == 0 and sorted(str(magic)) == list("0123456789"):
            yield magic, tuple(window)


if __name__ == "__main__":
    for magic, window in candidates():
        print(magic, window[0], window[-1])
