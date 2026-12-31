"""Exact controls for changes of width in hypergeometric Frobenius graphs.

Run python3 -B hypergeometric_graphs.py with assertions enabled (Python 3.11+).
All inputs are integer numerators over d. The lower list includes the factorial.
"""
from math import comb, gcd, isqrt, prod


if not __debug__:
    raise RuntimeError("Enable assertions.")


def row(a, b, d, unit):
    def labels(xs):
        return tuple(sorted((x * unit - 1) % d + 1 for x in xs))
    return labels(a), labels(b)


def level(a, b, d, unit, label):
    top, bottom = row(a, b, d, unit)
    stop = (unit * label - 1) % d + 1
    return sum(x < stop for x in top) - sum(x <= stop for x in bottom)


def sequence(a, b, d, p, n):
    # Keep the unit part even when the valuation is negative.
    u, v = 1, 0
    yield u, v
    for j in range(n - 1):
        x = prod(t + j * d for t in a)
        y = prod(t + j * d for t in b)
        while x % p == 0:
            x //= p
            v += 1
        while y % p == 0:
            y //= p
            v -= 1
        u = u * x * pow(y, -1, p) % p
        yield u, v


def shifted(xs, d, cut):
    return tuple(sorted(x + d * (x <= cut) for x in xs))


def transition(a, b, d, p):
    # Classify every surviving digit by the full tuple of shifted parameters.
    r = pow(p, -1, d)
    cuts = sorted({0} | {x for x in b if x < d and level(a, b, d, 1, x) == 0})
    top, bottom = row(a, b, d, r)
    dest = sorted({0} | {x for x in bottom if x < d and level(top, bottom, d, 1, x) == 0})
    index = {(shifted(top, d, x), shifted(bottom, d, x)): j
             for j, x in enumerate(dest)}
    assert len(index) == len(dest)
    output = []
    for cut in cuts:
        aa, bb = shifted(a, d, cut), shifted(b, d, cut)
        n = len(a)
        jumps = [(-x * pow(d, -1, p)) % p for x in aa + bb]
        polys = [[0] * p for _ in dest]
        for i, (u, v) in enumerate(sequence(aa, bb, d, p, p)):
            excess = sum(i > x for x in jumps[:n]) - sum(i > x for x in jumps[n:])
            assert v == excess >= 0
            if v == 0:
                nextlabels = [(x + d * j) // p + d * (i > j)
                              for x, j in zip(aa + bb, jumps)]
                key = tuple(sorted(nextlabels[:n])), tuple(sorted(nextlabels[n:]))
                polys[index[key]][i] = u
        assert all(any(poly) for poly in polys)
        output.append(polys)
    return output


def evaluate(matrix, t, p):
    def horner(f):
        y = 0
        for c in reversed(f):
            y = (y * t + c) % p
        return y
    return [[horner(f) for f in r] for r in matrix]


def multiply(a, b, p):
    assert len(a[0]) == len(b)
    return [[sum(x * y for x, y in zip(u, v)) % p for v in zip(*b)] for u in a]


def determinant(a, p):
    a = [r[:] for r in a]
    n, det = len(a), 1
    assert all(len(r) == n for r in a)
    for j in range(n):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            det = -det
        det = det * a[j][j] % p
        for i in range(j + 1, n):
            c = a[i][j] * pow(a[j][j], -1, p) % p
            a[i] = [(x - c * y) % p for x, y in zip(a[i], a[j])]
    return det


def verify(a, b, d, p, expected, check_jumps):
    assert all(p % j for j in range(2, isqrt(p) + 1))
    assert gcd(d, p) == 1 and set(a).isdisjoint(b) and len(a) == len(b)
    current = first = row(a, b, d, 1)
    matrices, labels = [], []
    k = 1
    while True:
        assert min(level(a, b, d, k, x) for x in b) == 0
        labels.append({x for x in b if level(a, b, d, k, x) == 0})
        matrices.append(transition(*current, d, p))
        k = k * pow(p, -1, d) % d
        current = row(a, b, d, k)
        if current == first:
            break
    widths = [len(m) for m in matrices]
    assert widths == [len(xs) for xs in labels] == expected
    assert set.intersection(*labels) == {d}
    if check_jumps:
        for label in set(b):
            aa = [x + d - label for x in a]
            bb = [x + d - label for x in b]
            vals = [v for _, v in sequence(aa, bb, d, p, p * p)]
            prev = 0
            for s in (1, 2):
                cost = -min(vals[:p ** s])
                assert cost - prev == level(a, b, d, pow(p, -s, d), label)
                prev = cost
    start = widths.index(min(widths))
    matrices = matrices[start:] + matrices[:start]
    # Specialize in the prime field, so entrywise Frobenius fixes all entries.
    for t in range(2, p):
        value = evaluate(matrices[0], t, p)
        for m in matrices[1:]:
            value = multiply(value, evaluate(m, t, p), p)
        det = determinant(value, p)
        if det:
            print("order", len(a), "p", p, "widths", widths, "labels", list(map(sorted, labels)),
                  "t", t, "determinant", det, "jump test", check_jumps)
            return
    raise AssertionError("No nonzero special value found.")


def example(r, h, p):
    d = 6 * r
    a = [3 + 6 * j for j in range(r)] + [2 * r] * (h - 1)
    b = [6 + 6 * j for j in range(r)] + [d] * (h - 1)
    assert p % d == d - 1
    # Direct check of the binomial presentation in degrees 0 through 11.
    third = 1
    for j, (u, v) in enumerate(sequence(a, b, d, p, 12)):
        if j:
            third = third * (3 * j - 2) * pow(3 * j, -1, p) % p
        c = comb(2 * j * r, j * r) * pow(4, -r * j, p) * pow(third, h - 1, p)
        assert (0 if v else u) == c % p
    verify(a, b, d, p, [1 + r // 3, 1 + (2 * r) // 3], r <= 5 and h == 3)


if __name__ == "__main__":
    verify([1, 2, 7], [4, 5, 8], 8, 83, [2, 2], True)
    verify([1, 2, 5, 6, 7], [3, 4, 12, 12, 12], 12, 149, [2, 2], True)
    verify([1, 2, 5, 7, 8, 11], [3, 4, 6, 12, 12, 12], 12, 149, [3, 2], True)
    for data in [(4, 2, 167), (4, 3, 167), (5, 3, 179), (7, 3, 251),
                 (8, 4, 383), (10, 2, 419), (11, 3, 659)]:
        example(*data)
