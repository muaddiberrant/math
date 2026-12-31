"""Finite controls for the highest-weight calculation. No geometric input.
Run python3 -B abelian_widths.py with Python 3.11+ and assertions enabled.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


if not __debug__:
    raise RuntimeError("Enable assertions.")


def spread(xs):
    xs = tuple(xs)
    return max(xs) - min(xs)


# Type A. Count every subset of coordinates in small ranks.
def type_a():
    minimum = None
    tested = 0
    for m in range(2, 13):
        for p in range(1, m):
            c = min(p, m - p)
            for j in range(1, m):
                weights = (sum(i < p for i in S) for S in combinations(range(m), j))
                width = spread(weights)
                assert width == min(j, m-j, c)
                if 2 <= c < min(j, m-j):
                    dim = comb(m, j)
                    assert F(dim, m) > 3
                    if minimum is None or dim < minimum:
                        minimum = dim
                tested += 1
    assert minimum == 20
    print("A tests", tested, "first possible missing dimension", minimum)


def type_d():
    count = 0
    for rank in range(4, 15):
        for opposite in (0, 1):
            weights = [[], []]
            for signs in product((-1, 1), repeat=rank):
                weight = F(sum(signs[:-1]) + (-1)**opposite * signs[-1], 4)
                weights[signs.count(-1) % 2].append(weight)
            values = list(map(spread, weights))
            if rank % 2:
                assert values == [F(rank-1, 2)] * 2
            else:
                assert values[opposite] == F(rank, 2)
                assert values[1-opposite] == F(rank-2, 2)
            count += 1
        if rank >= 5:
            dim = comb(2 * rank, rank) // 2
            assert dim >= 126 and F(dim, 2 * rank - 1) >= 14
    print("D markings", count, "first possible doubled spin dimension", 126)


def exceptional(rank, nodes):
    # Bourbaki diagram 1--3--4--5--... with 2 joined to 4.
    A = [[F(2 * (i == j)) for j in range(rank)] for i in range(rank)]
    for i, j in [(1, 3), (2, 4)] + [(k, k+1) for k in range(3, rank)]:
        A[i-1][j-1] = A[j-1][i-1] = F(-1)
    for i in range(rank):
        A[i].append(F(nodes.count(i+1)))
    for i in range(rank):
        A[i] = [q/A[i][i] for q in A[i]]
        for k in range(rank):
            if k != i:
                A[k] = [x-A[k][i]*y for x, y in zip(A[k], A[i])]
    return [row[-1] for row in A]


type_a()
type_d()
assert exceptional(6, [1, 6]) == [2, 2, 3, 4, 3, 2]
assert exceptional(7, [7, 7]) == [2, 3, 4, 6, 5, 4, 3]
print("E6 and E7 width rows verified.")
