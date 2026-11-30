"""Search for a separate order-nine construction without the consecutive constraint."""
from itertools import combinations, permutations
from functools import lru_cache


def pick(values, target):
    values = sorted(values)
    if len(values) < 9 or not sum(values[:9]) <= target <= sum(values[-9:]):
        return None

    @lru_cache(maxsize=None)
    def visit(first, need, rest):
        if need == 0:
            return () if rest == 0 else None
        if first + need > len(values) or rest > sum(values[-need:]):
            return None
        for i in range(first, len(values) - need + 1):
            if sum(values[i:i+need]) > rest:
                break
            tail = visit(i+1, need-1, rest-values[i])
            if tail is not None:
                return (values[i],) + tail
        return None
    return visit(0, 9, target)


if __name__ == '__main__':
    digits = '0123456789'
    target = 9876543210
    for places in (5, 4, 6):
        power = 10**places
        upper, lower = divmod(target, power)
        carry = upper % 9
        for prefix in combinations(digits, 10-places):
            high = pick([int(''.join(p)) for p in permutations(prefix) if p[0] != '0'], upper-carry)
            if not high:
                continue
            suffix = sorted(set(digits)-set(prefix))
            low = pick([int(''.join(p)) for p in permutations(suffix)], lower+carry*power)
            if low:
                print(places, high, low, flush=True)
                raise SystemExit
