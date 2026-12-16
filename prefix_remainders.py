"""Batch inclusive or arbitrary prefix products modulo unrelated integers.

>>> prefix_remainders([2, 3, 5], [(3, 7), (0, 4), (1, 5), (2, 3)])
[2, 1, 2, 0]
>>> prefix_remainders([-2, 3, 5], [(3, 7), (3, 3), (3, 1)], initial=2)
[3, 0, 0]
"""
from math import prod
from operator import index


def _number(x):
    if isinstance(x, bool):
        raise TypeError("boolean is not a valid integer here")
    return index(x)


def prefix_remainders(factors, requests, *, initial=1):
    """Return initial * prod(factors[:end]) % modulus per (end, modulus).

    Accepts finite iterables. Requests may be unordered, repeated or use
    noncoprime moduli. The endpoint counts factors, starting at 0. All
    factors are integers and every modulus must be strictly positive.
    """
    init = _number(initial)
    values = list(map(_number, factors))
    buckets = {}
    result = []
    for length, modulus in requests:
        n, m = _number(length), _number(modulus)
        if not 0 <= n <= len(values):
            raise ValueError("prefix length outside factor list")
        if m <= 0:
            raise ValueError("modulus must be positive")
        buckets.setdefault(n, []).append((len(result), m))
        result.append(0)
    if not result:
        return result

    stops = sorted(buckets)
    base = 1 << (len(stops) - 1).bit_length()
    factors_tree = [1] * (2 * base)
    moduli_tree = [1] * (2 * base)
    first = 0
    for j, stop in enumerate(stops):
        factors_tree[base + j] = _product(values, first, stop)
        moduli_tree[base + j] = prod(m for _, m in buckets[stop])
        first = stop
    for j in range(base - 1, 0, -1):
        factors_tree[j] = factors_tree[j * 2] * factors_tree[j * 2 + 1]
        moduli_tree[j] = moduli_tree[j * 2] * moduli_tree[j * 2 + 1]

    stack = [(1, init % moduli_tree[1])]
    while stack:
        j, incoming = stack.pop()
        if moduli_tree[j] == 1:
            continue
        if j >= base:
            residue = (incoming * factors_tree[j]) % moduli_tree[j]
            for position, m in buckets[stops[j - base]]:
                result[position] = residue % m
            continue
        left = j * 2
        right = left + 1
        if moduli_tree[right] != 1:
            right_in = (incoming * (factors_tree[left] % moduli_tree[right]))
            stack.append((right, right_in % moduli_tree[right]))
        if moduli_tree[left] != 1:
            stack.append((left, incoming % moduli_tree[left]))
    return result


def _product(values, lo, hi):
    if hi - lo <= 32:
        return prod(values[lo:hi])
    mid = (lo + hi) // 2
    return _product(values, lo, mid) * _product(values, mid, hi)
