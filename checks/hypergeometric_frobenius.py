"""Finite group witnesses and coefficient tests for the two hypergeometric series.

Run python3 -B hypergeometric_frobenius.py with assertions enabled (Python 3.11+).
All polynomials are lists in ascending order. DIVISORS consists of certificates,
not a list of assumed conclusions. They were found by polynomial arithmetic in
PARI/GP. No external packages or files are used to verify them.
"""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

UPPER = {9: (1, 4, 5), 15: (2, 6, 8, 9)}


def labels(d, k, shift=0):
    a = sorted(k * x % d for x in UPPER[d])
    b = [k * (d // 3) % d] + [d] * (len(a) - 1)
    a[0] += shift * d
    b[0] += shift * d
    return a, b


def orbit(d, p):
    k, cycle = 1, []
    while labels(d, k) not in [labels(d, i) for i in cycle]:
        cycle.append(k)
        k = k * pow(p, -1, d) % d
    assert labels(d, k) == labels(d, 1)
    return cycle


def coefficients(d, p, k, shift, count):
    # Remove all powers of p before inverting the remaining units.
    a, b = labels(d, k, shift)
    unit, valuation = 1, 0
    yield 1, 0
    for i in range(count - 1):
        top = prod(x + d * i for x in a)
        bot = prod(x + d * i for x in b)
        while top % p == 0:
            top //= p
            valuation += 1
        while bot % p == 0:
            bot //= p
            valuation -= 1
        assert valuation >= 0
        unit = unit * top * pow(bot, -1, p) % p
        yield (0 if valuation else unit), valuation


def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def combine(f, g, p, scale=1):
    h = f + [0] * max(0, len(g) - len(f))
    for i, v in enumerate(g):
        h[i] = (h[i] + scale * v) % p
    return trim(h)


def multiply(f, g, p):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                h[i + j] += a * b
    return trim([a % p for a in h])


def remainder(f, g, p):
    h = list(f)
    assert g[-1] != 0
    inv = pow(g[-1], -1, p)
    for i in range(len(f) - len(g), -1, -1):
        c = h[i + len(g) - 1] * inv % p
        if c:
            for j, b in enumerate(g):
                h[i + j] = (h[i + j] - c * b) % p
    return trim(h[:len(g) - 1] or [0])


def coprime(f, g, p):
    while g != [0]:
        f, g = g, remainder(f, g, p)
    return len(f) == 1


def blocks(d, p, k, shift, counts):
    # This works even when two crossing positions agree. We compare the
    # actual next parameter lists at every surviving digit.
    a, b = labels(d, k, shift)
    n = len(a)
    u = k * pow(p, -1, d) % d
    dest = [labels(d, u, s) for s in range(2 if u % 3 == 1 else 1)]
    jumps = [(-x * pow(d, -1, p)) % p for x in a + b]
    data = [[0] * p for _ in dest]
    for r, (c, v) in enumerate(coefficients(d, p, k, shift, p)):
        level = sum(r > j for j in jumps[:n]) - sum(r > j for j in jumps[n:])
        assert v >= level >= 0 and bool(c) == (level == 0)
        if c:
            next_row = [(x + d * j) // p + d * (r > j)
                        for x, j in zip(a + b, jumps)]
            key = (sorted(next_row[:n]), sorted(next_row[n:]))
            hits = [h for h, (top, bottom) in enumerate(dest)
                    if key == (sorted(top), sorted(bottom))]
            assert len(hits) == 1
            data[hits[0]][r] = c
    if p >= 17:
        for j in jumps:
            for r in (j - 1, j, j + 1):
                if 0 <= r < p:
                    level = sum(r > b for b in jumps[:n]) - sum(r > b for b in jumps[n:])
                    assert sum(bool(z[r]) for z in data) == int(level == 0)
                    counts["endpoints"] += 1
        m = p + 2 if p <= 73 else 7
        child = [list(coefficients(d, p, u, h, m)) for h in range(len(dest))]
        for j, (c, _) in enumerate(coefficients(d, p, k, shift, p * m)):
            i, r = divmod(j, p)
            assert c == sum(z[r] * child[h][i][0] for h, z in enumerate(data)) % p
            counts["digits"] += 1
    return [trim(z) for z in data]


def scalar_factor(d, p, k, counts):
    # Negative row to next negative row, calculated directly in p^2 digits.
    f = [c for c, _ in coefficients(d, p, k, 0, p * p)]
    if p >= 17:
        a, b = blocks(d, p, k, 0, counts)
        u = k * pow(p, -1, d) % d
        x, = blocks(d, p, u, 0, counts)
        y, = blocks(d, p, u, 1, counts)
        h = [0] * (p * p)
        for left, right in ((a, x), (b, y)):
            for j, c in enumerate(right):
                if c:
                    for i, v in enumerate(left):
                        h[p * j + i] = (h[p * j + i] + c * v) % p
        assert h == f
        counts["two_digit"] += len(f)
    return trim(f)


def determinant(matrix, p):
    a, b, c, d = matrix
    return combine(multiply(a, d, p), multiply(b, c, p), p, -1)


def verify_divisor(p, key, factors, g):
    f = factors[key]
    assert len(g) > 1 and g[-1] == 1 and all(0 <= x < p for x in g)
    assert remainder(f, g, p) == [0]
    derivative = trim([(i + 1) * c % p for i, c in enumerate(f[1:])] or [0])
    assert coprime(g, remainder(derivative, g, p), p)
    if p >= 17:
        assert g[0] and sum(g) % p
    for label, other in factors.items():
        if key != label and (p >= 17 or key[0] == label[0]):
            assert coprime(g, remainder(other, g, p), p)


def primes(n):
    return [p for p in range(2, n + 1) if all(p % j for j in range(2, isqrt(p) + 1))]


def field_polynomial(p, e):
    # Linear, quadratic or cubic. In degrees 2 and 3 no root suffices.
    if e == 1:
        return [0, 1]
    assert e in (2, 3)
    for a, b in product(range(p), range(1, p)):
        if all((pow(x, e, p) + a * x + b) % p for x in range(p)):
            return [b, a] + [0] * (e - 2) + [1]
    raise AssertionError("Missing irreducible polynomial")



def projective_witness(p, matrices):
    e = len(matrices)
    q = p ** e
    modulus = field_polynomial(p, e)

    def mul(a, b):
        return remainder(multiply(a, b, p), modulus, p)

    def add(a, b):
        return combine(a, b, p)

    def mm(X, Y):
        a, b, c, d = X
        f, g, h, i = Y
        return (add(mul(a, f), mul(b, h)), add(mul(a, g), mul(b, i)),
                add(mul(c, f), mul(d, h)), add(mul(c, g), mul(d, i)))

    def power(x, k, op, one):
        a = one
        while k:
            if k % 2:
                a = op(a, x)
            x = op(x, x)
            k //= 2
        return a

    def evaluate(poly, y):
        a = [0]
        for v in reversed(poly):
            a = add(mul(a, y), [v])
        return a

    eye = ([1], [0], [0], [1])

    def scalar(M):
        return M[1] == M[2] == [0] and M[0] == M[3]

    def order(M, bound):
        assert scalar(power(M, bound, mm, eye))
        a = bound
        for ell in primes(isqrt(bound)):
            if a % ell == 0:
                while a % ell == 0 and scalar(power(M, a // ell, mm, eye)):
                    a //= ell
        # If a prime divisor of the bound exceeds its square root, test it too.
        large = bound
        for ell in primes(isqrt(bound)):
            while large % ell == 0:
                large //= ell
        if large > 1 and scalar(power(M, a // large, mm, eye)):
            a //= large
        return a

    split = nonsplit = None
    for j in range(min(1500, q)):
        y = trim([(j // p ** k) % p for k in range(e)])
        if e > 1:
            y = add(y, [0, 1])
        M = eye
        for j0, mat in enumerate(matrices):
            if j0:
                y = power(y, p, mul, [1])
            M = mm(M, tuple(evaluate(f, y) for f in mat))
        a, b, c, d = M
        det = combine(mul(a, d), mul(b, c), p, -1)
        tr = add(a, d)
        disc = combine(mul(tr, tr), det, p, -4)
        if det == [0] or disc == [0]:
            continue
        if power(disc, (q - 1) // 2, mul, [1]) == [1]:
            if split is None:
                h = order(M, q - 1)
                if h > 5 and (e == 1 or h > p + 1):
                    split = (j, h)
        elif nonsplit is None:
            h = order(M, q + 1)
            if h > 2:
                nonsplit = (j, h)
        if split and nonsplit:
            return modulus, split, nonsplit
    raise AssertionError(("Not enough witnesses", p, q, split, nonsplit))


def verify():
    counts = Counter()
    used = set()
    for p in primes(211):
        factors = {}
        for d in (9, 15):
            if gcd(p, d) != 1:
                continue
            rows = orbit(d, p)
            counts["cases"] += 1
            if p % 3 == 1:
                counts["matrix_cases"] += 1
                mats = []
                for k in rows:
                    mat = blocks(d, p, k, 0, counts) + blocks(d, p, k, 1, counts)
                    det = determinant(mat, p)
                    assert det != [0]
                    factors[d, k] = det
                    mats.append(mat)
                    if p >= 17:
                        assert next(j for j, c in enumerate(det) if c) == (p - 1) // 3
                        counts["determinants"] += 1
                mod, split, nonsplit = projective_witness(p, mats)
                print(f"p={p} d={d} modulus={mod} split={split} nonsplit={nonsplit}")
            else:
                counts["scalar_cases"] += 1
                for k in rows[1::2]:
                    factors[d, k] = scalar_factor(d, p, k, counts)
        for key in factors:
            name = (p, *key)
            if name in DIVISORS:
                verify_divisor(p, key, factors, DIVISORS[name])
                used.add(name)
                counts["divisors"] += 1
                if p >= 17:
                    counts["exclusive"] += 1
            elif p >= 17:
                raise AssertionError(("Missing divisor", name))
        for d in {key[0] for key in factors}:
            if (p, d) == (2, 15):
                assert factors[15, 8] == [1]
                assert list(coefficients(15, 2, 1, 0, 2))[-1][0] == 0
            else:
                assert any((p, d, k) in used for k in orbit(d, p))
    assert used == set(DIVISORS)
    assert counts == Counter(cases=91, matrix_cases=44, scalar_cases=47,
                             digits=533262, endpoints=6342, two_digit=960838,
                             determinants=74, exclusive=144, divisors=160)
    for name in sorted(counts):
        print(name, counts[name])
    print("Finite witnesses verified through 211.")


# Monic divisor certificates keyed by (p, denominator, row multiplier).

DIVISORS = {
    (2, 9, 5): [1, 1],
    (5, 9, 2): [1, 4, 1],
    (5, 9, 8): [3, 0, 2, 2, 0, 1],
    (5, 9, 5): [2, 0, 1],
    (7, 9, 1): [4, 1],
    (7, 9, 7): [3, 1],
    (7, 15, 1): [5, 1],
    (11, 9, 5): [7, 9, 10, 1],
    (11, 9, 8): [5, 2, 6, 1],
    (11, 9, 2): [8, 1, 3, 1],
    (11, 15, 11): [5, 7, 1],
    (13, 9, 1): [11, 1],
    (13, 9, 7): [6, 1, 1],
    (13, 9, 4): [12, 9, 1],
    (13, 15, 1): [3, 3, 1],
    (13, 15, 7): [8, 1],
    (17, 9, 8): [11, 13, 16, 12, 1, 1],
    (17, 15, 8): [6, 1],
    (19, 9, 1): [7, 2, 13, 6, 1],
    (19, 15, 1): [6, 15, 1],
    (23, 9, 2): [20, 20, 1],
    (23, 9, 8): [9, 1],
    (23, 9, 5): [18, 0, 1],
    (23, 15, 2): [13, 5, 22, 1],
    (29, 9, 5): [20, 1],
    (29, 9, 8): [3, 1],
    (29, 9, 2): [8, 1],
    (29, 15, 14): [2, 15, 27, 8, 23, 1],
    (31, 9, 1): [24, 1],
    (31, 9, 7): [21, 6, 1],
    (31, 9, 4): [3, 0, 13, 14, 1, 18, 1],
    (31, 15, 1): [6, 11, 27, 13, 16, 21, 1],
    (37, 9, 1): [10, 1],
    (37, 15, 1): [35, 1],
    (37, 15, 13): [29, 14, 22, 15, 1],
    (41, 9, 2): [27, 22, 8, 37, 23, 11, 1],
    (41, 9, 8): [20, 19, 1],
    (41, 9, 5): [6, 16, 16, 1],
    (41, 15, 11): [5, 33, 28, 35, 12, 1],
    (43, 9, 1): [15, 1],
    (43, 9, 4): [10, 34, 12, 6, 1],
    (43, 9, 7): [20, 37, 1],
    (43, 15, 1): [27, 1],
    (43, 15, 7): [20, 4, 30, 40, 30, 40, 30, 3, 1],
    (47, 9, 5): [28, 13, 2, 39, 1, 26, 1],
    (47, 9, 8): [37, 27, 1],
    (47, 9, 2): [20, 1],
    (47, 15, 8): [2, 9, 38, 24, 44, 24, 34, 5, 39, 21, 40, 16, 1, 46, 46, 11, 17, 30, 0, 24, 3, 40, 14, 35, 13, 16, 3, 24, 37, 31, 1],
    (53, 9, 8): [32, 28, 1],
    (53, 15, 2): [51, 45, 1],
    (59, 9, 2): [32, 56, 30, 1],
    (59, 9, 8): [4, 34, 41, 37, 31, 27, 34, 57, 36, 21, 1],
    (59, 9, 5): [27, 44, 6, 46, 19, 20, 39, 30, 16, 1],
    (59, 15, 14): [57, 25, 1],
    (61, 9, 1): [18, 1],
    (61, 9, 4): [55, 3, 1],
    (61, 9, 7): [8, 0, 7, 1],
    (61, 15, 1): [59, 54, 19, 1],
    (67, 9, 1): [47, 1],
    (67, 9, 7): [9, 65, 1],
    (67, 9, 4): [29, 49, 41, 2, 1, 53, 1],
    (67, 15, 1): [65, 1],
    (67, 15, 13): [48, 0, 1],
    (71, 9, 8): [9, 48, 25, 1],
    (71, 15, 11): [67, 50, 1],
    (73, 9, 1): [15, 1],
    (73, 15, 1): [16, 8, 53, 51, 1],
    (73, 15, 7): [70, 24, 1],
    (79, 9, 1): [77, 1],
    (79, 9, 4): [67, 67, 2, 1],
    (79, 9, 7): [39, 48, 1],
    (79, 15, 1): [72, 69, 51, 59, 52, 10, 1],
    (83, 9, 5): [32, 11, 78, 3, 40, 5, 23, 58, 80, 70, 45, 50, 14, 16, 50, 52, 30, 53, 66, 38, 18, 39, 27, 80, 10, 24, 25, 41, 73, 77, 9, 54, 10, 68, 51, 70, 28, 48, 35, 76, 40, 47, 54, 46, 74, 57, 13, 51, 2, 55, 38, 79, 35, 79, 53, 45, 23, 29, 32, 37, 72, 1],
    (83, 9, 8): [54, 53, 1],
    (83, 9, 2): [15, 1],
    (83, 15, 2): [20, 19, 1],
    (89, 9, 8): [10, 1],
    (89, 15, 14): [52, 20, 79, 15, 6, 14, 51, 12, 1],
    (97, 9, 1): [64, 1],
    (97, 9, 4): [49, 46, 39, 60, 1],
    (97, 9, 7): [38, 1],
    (97, 15, 1): [87, 1],
    (97, 15, 13): [52, 90, 1],
    (101, 9, 5): [8, 1],
    (101, 9, 8): [78, 42, 48, 1],
    (101, 9, 2): [43, 43, 53, 1],
    (101, 15, 11): [11, 58, 1],
    (103, 9, 1): [42, 45, 11, 1],
    (103, 9, 7): [36, 79, 49, 24, 9, 92, 1],
    (103, 9, 4): [35, 85, 40, 74, 1],
    (103, 15, 1): [17, 48, 1],
    (103, 15, 7): [54, 70, 1],
    (107, 9, 8): [80, 1],
    (107, 15, 8): [60, 1],
    (109, 9, 1): [34, 92, 67, 36, 14, 1],
    (109, 15, 1): [102, 54, 21, 15, 26, 15, 32, 103, 1],
    (113, 9, 2): [98, 1],
    (113, 9, 8): [92, 88, 5, 1],
    (113, 9, 5): [91, 1],
    (113, 15, 2): [7, 25, 53, 110, 1],
    (127, 9, 1): [81, 116, 10, 124, 18, 5, 108, 4, 4, 29, 1],
    (127, 15, 1): [120, 65, 29, 1],
    (127, 15, 13): [79, 4, 1],
    (131, 9, 2): [38, 116, 1],
    (131, 9, 8): [114, 56, 1],
    (131, 9, 5): [3, 1],
    (131, 15, 11): [20, 87, 1],
    (137, 9, 5): [71, 111, 47, 42, 1],
    (137, 9, 8): [34, 1],
    (137, 9, 2): [128, 63, 8, 44, 44, 109, 130, 107, 110, 1],
    (137, 15, 8): [99, 1],
    (139, 9, 1): [90, 104, 1],
    (139, 9, 7): [93, 129, 1],
    (139, 9, 4): [9, 7, 94, 1],
    (139, 15, 1): [130, 1],
    (149, 9, 2): [108, 93, 132, 120, 138, 5, 1],
    (149, 9, 8): [70, 119, 1],
    (149, 9, 5): [99, 148, 142, 99, 63, 85, 42, 60, 79, 44, 1],
    (149, 15, 14): [127, 113, 94, 1],
    (151, 9, 1): [141, 64, 1],
    (151, 9, 4): [102, 22, 103, 1],
    (151, 9, 7): [105, 1],
    (151, 15, 1): [81, 117, 53, 109, 1],
    (157, 9, 1): [130, 118, 3, 88, 1],
    (157, 9, 7): [10, 1],
    (157, 9, 4): [37, 5, 1],
    (157, 15, 1): [59, 1],
    (157, 15, 13): [86, 1, 32, 1],
    (163, 9, 1): [9, 1],
    (163, 15, 1): [139, 1],
    (163, 15, 7): [148, 98, 1],
    (167, 9, 2): [157, 1],
    (167, 9, 8): [136, 115, 11, 7, 32, 1],
    (167, 9, 5): [120, 41, 129, 159, 1],
    (167, 15, 8): [109, 1],
    (173, 9, 5): [165, 22, 164, 105, 1],
    (173, 9, 8): [26, 1],
    (173, 9, 2): [147, 1],
    (173, 15, 2): [149, 1],
    (179, 9, 8): [108, 1],
    (179, 15, 14): [11, 1],
    (181, 9, 1): [18, 1],
    (181, 15, 1): [149, 35, 0, 168, 8, 128, 1],
    (191, 9, 5): [129, 94, 24, 93, 31, 188, 19, 16, 109, 1],
    (191, 9, 8): [82, 1],
    (191, 9, 2): [161, 14, 1],
    (191, 15, 11): [132, 166, 1],
    (193, 9, 1): [100, 184, 1],
    (193, 9, 7): [154, 1],
    (193, 9, 4): [152, 72, 162, 173, 96, 59, 165, 53, 190, 134, 2, 17, 145, 104, 50, 1],
    (193, 15, 1): [11, 98, 114, 96, 59, 17, 179, 82, 1],
    (193, 15, 7): [43, 89, 128, 93, 1],
    (197, 9, 8): [81, 64, 1],
    (197, 15, 8): [87, 105, 49, 82, 17, 87, 146, 1],
    (199, 9, 1): [107, 152, 27, 1],
    (199, 15, 1): [160, 1],
    (211, 9, 1): [91, 62, 133, 46, 56, 159, 1],
    (211, 9, 7): [84, 1],
    (211, 9, 4): [157, 51, 181, 1],
    (211, 15, 1): [15, 120, 197, 185, 200, 7, 1],
}


if __name__ == "__main__":
    verify()
