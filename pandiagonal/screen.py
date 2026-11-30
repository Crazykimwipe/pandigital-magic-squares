"""Necessary order-nine panmagic conditions and an exact additive-factor search."""
from itertools import combinations, permutations
from collections import deque
from pathlib import Path
import csv
import random


def windows():
    buffer = deque()
    total = 0
    for digits in permutations("0123456789"):
        if digits[0] == "0":
            continue
        value = int("".join(digits))
        buffer.append(value)
        total += value
        if len(buffer) < 81:
            continue
        if len(buffer) > 81:
            total -= buffer.popleft()
        target, remainder = divmod(total, 9)
        if target > 9876543210:
            return
        if not remainder and sorted(str(target)) == list("0123456789"):
            yield target, tuple(buffer)


def allowed_row_counts(window, target, cut):
    def maximum(items, k):
        return sum(items[len(items)-k:])

    low, high = window[:cut], window[cut:]
    return [k for k in range(10) if k <= len(low) and 9-k <= len(high)
            and sum(low[:k])+sum(high[:9-k]) <= target
            and maximum(low,k)+maximum(high,9-k) >= target]


def additive_factors(window, size1):
    """Return all unordered-in-each-factor direct sums with factor sizes size1 and 81/size1."""
    ordered = tuple(value-window[0] for value in window)
    universe = set(ordered)
    solutions = []
    size2 = 81 // size1

    def visit(a, b, covered):
        if len(covered) == 81:
            solutions.append((a, b))
            return
        first = next(x for x in ordered if x not in covered)
        if len(a) < size1 and first > a[-1]:
            new = {first+y for y in b}
            if new <= universe and not new & covered:
                visit((*a, first), b, covered | new)
        if len(b) < size2 and first > b[-1]:
            new = {first+x for x in a}
            if new <= universe and not new & covered:
                visit(a, (*b, first), covered | new)

    visit((0,), (0,), {0})
    return solutions


def find_cyclic_diagonals(rows, target):
    """Cyclic packs of target transversals, up to the choice of starting transversal/generator."""
    n = len(rows)
    good = {p for p in permutations(range(n)) if sum(row[j] for row,j in zip(rows,p)) == target}
    packs = set()
    for p in good:
        inverse = [p.index(i) for i in range(n)]
        for q in good:
            if q <= p:
                continue
            cycle = tuple(inverse[i] for i in q)
            member, visited = p, set()
            for _ in range(n):
                if member in visited or member not in good:
                    break
                visited.add(member)
                member = tuple(member[i] for i in cycle)
            if len(visited) == n and member == p and all(len({v[i] for v in visited}) == n for i in range(n)):
                packs.add(frozenset(visited))
    return len(good), len(packs)


def row_rank_mod_three(window, target):
    """Rank certificate from nine-subsets meeting the target sum, over F3."""
    rng = random.Random(849)
    index = {value:i for i,value in enumerate(window)}
    pivots = {}
    for _ in range(1000000):
        chosen = rng.sample(range(81),8)
        last = index.get(target - sum(window[i] for i in chosen))
        if last is None or last in chosen:
            continue
        vector = [0]*82
        for i in (*chosen,last):
            vector[i] = 1
        vector[-1] = 2
        for i in range(82):
            if not vector[i]:
                continue
            if i not in pivots:
                # In F3 both nonzero elements are their own multiplicative inverses.
                pivots[i] = [x*vector[i] % 3 for x in vector]
                break
            coefficient = vector[i]
            vector = [(x-coefficient*y)%3 for x,y in zip(vector,pivots[i])]
        if len(pivots) == 80:
            return len(pivots)
    return len(pivots)


def main():
    excluded_by_row = {9431750268:79, 9564027381:37, 9675203148:64, 9802364715:1}
    feasible = {}
    for target, window in windows():
        if target in excluded_by_row:
            cut = excluded_by_row[target]
            options = allowed_row_counts(window,target,cut)
            assert not options or cut < 9*min(options) or cut > 9*max(options)
        elif target % 27 == 0:
            feasible[target] = window
    assert list(feasible) == [9508174632,9581074632,9758460231]
    assert {y-x for x,y in zip(feasible[9508174632], feasible[9581074632])} == {8100000}
    print("Windows surviving the ordinary and divisibility tests:", *feasible)
    root = Path(__file__).resolve().parents[1]
    for target, window in feasible.items():
        with (root/"consecutive"/f"{target}.csv").open() as f:
            matrix = [tuple(map(int,row)) for row in csv.reader(f)]
        for size in (3,9):
            factors = additive_factors(window,size)
            print(target, f"{size}x{81//size} additive representations:", len(factors))
            assert not factors
        equal_triples = [v for v in combinations(window,3) if sum(v) == target//3]
        covered = set().union(*map(set,equal_triples))
        print(target, "equal-sum triples and entries covered:", len(equal_triples), len(covered))
        assert len(covered) < 81
        counts = find_cyclic_diagonals(matrix,target)
        print(target, "sum-correct transversals and full cyclic packs:", *counts)
        assert counts[1] == 0
        rank = row_rank_mod_three(window,target)
        print(target, "rank over F3 of admissible-line vectors:", rank)
        assert rank == 80


if __name__ == "__main__":
    main()
