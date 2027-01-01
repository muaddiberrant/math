#!/usr/bin/env python3
"""Small-degree check for Algebraic series as Laurent constant terms.

Standard library, Python 3.11+. Enumerate the interlacing pairs directly.
This program uses no pre-tabulated list of sporadic factorial ratios.
Polynomials are tuples in increasing degree order.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

LIMIT = 8


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def divide(a, b):
    """Exact monic division."""
    require(b[-1] == 1, "nonmonic divisor")
    a = list(a)
    out = [0] * (len(a) - len(b) + 1)
    for i in range(len(out)-1, -1, -1):
        out[i] = a[i + len(b) - 1]
        for j, x in enumerate(b):
            a[i+j] -= x * out[i]
    require(not any(a), "division with remainder")
    return tuple(out)


def cyclotomics():
    # phi(m) >= sqrt(m/2), by multiplication of the prime-power bounds.
    polynomials, roots = {}, {}
    for m in range(1, 2*LIMIT**2+1):
        angles = tuple(Fraction(j, m) for j in range(m) if gcd(j, m) == 1)
        if len(angles) > LIMIT:
            continue
        a = (-1,) + (0,)*(m-1) + (1,)
        for i, b in polynomials.items():
            if m % i == 0:
                a = divide(a, b)
        require(len(a) == len(angles)+1, "cyclotomic degree")
        polynomials[m] = a
        roots[m] = angles
    return polynomials, roots


def products(phi):
    """All squarefree products through the degree bound, with their indices."""
    states = {(): (1,)}
    for i, a in phi.items():
        states.update({indices + (i,): multiply(poly, a)
                       for indices, poly in states.items()
                       if len(a) + len(poly) <= LIMIT + 2})
    return states


def family_indices():
    """Discard only pairs given by one of the three displayed families."""
    known = set()

    def add(num, den):
        values = {}
        for i in range(1, max(num+den)+1):
            v = sum(a % i == 0 for a in num) - sum(a % i == 0 for a in den)
            if v:
                values[i] = v
        if any(abs(v) > 1 for v in values.values()):
            return
        known.add((tuple(i for i in values if values[i] == 1),
                   tuple(i for i in values if values[i] == -1)))

    for a, b in product(range(1, LIMIT+2), repeat=2):
        if gcd(a, b) != 1:
            continue
        add((a+b,), (a, b))
        if a > b:
            add((2*a, b), (a, 2*b, a-b))
        add((2*a, 2*b), (a, b, a+b))
    return known


def candidates():
    phi, angles = cyclotomics()
    states = products(phi)
    known = family_indices()
    for U, f in states.items():
        if not U or 1 in U:
            continue
        for V, g in states.items():
            if 1 not in V or len(f) != len(g) or set(U).intersection(V):
                continue
            if (U, V) in known:
                continue
            # A simultaneous substitution X -> X^e has already been removed.
            if gcd(*(i for i in range(1, len(f)) if f[i] or g[i])) > 1:
                continue
            circle = sorted((x, sign) for sign, labels in enumerate((V, U))
                            for j in labels for x in angles[j])
            if all(sign == i % 2 for i, (_, sign) in enumerate(circle)):
                yield U, V, f, g


def first_empty(f, g):
    u, d = sum(f), len(f)-1
    require(sum(g) == 0 and d >= 2 and u in (1, 2, 3), (f, g, u))
    if u == 1:
        return 0
    col = [a-b for a, b in zip(f[:-1], g[:-1])]
    correction = []
    for _ in range(d):
        correction.append(sum(col))
        col = [x-col[-1]*y for x, y in zip([0]+col, f[:-1])]
    require(correction[0] == u, "wrong rank-one update")

    def successors(state):
        last = -sum(x*y for x, y in zip(f[:-1], state))
        a = state[1:] + (last,)
        multiple, rem = divmod(state[0]-state[1], u)
        require(rem == 0, "nonintegral update")
        b = tuple(x + multiple*y for x, y in zip(a, correction))
        return a, b

    remaining = set(product((1, 1-u), repeat=d))
    rounds = 0
    while remaining:
        nxt = {s for s in remaining if all(t in remaining for t in successors(s))}
        require(nxt != remaining, (f, g, "stable nonempty set", len(nxt)))
        remaining = nxt
        rounds += 1
    return rounds


def main():
    records = sorted((len(f)-1, sum(f), U, V, first_empty(f, g))
                     for U, V, f, g in candidates())
    counts = Counter(r[:2] for r in records)
    require(counts == {(4, 1): 2, (6, 1): 5, (6, 3): 5,
                       (7, 2): 10, (8, 1): 30}, "unexpected distribution")
    require(max(r[-1] for r in records) == 12, "unexpected number of rounds")
    print("degree, f(1), upper orders, lower orders, first empty round")
    for row in records:
        if row[1] > 1:
            print(*row)
    print("counts by degree and f(1)", sorted(counts.items()))
    print("total", len(records), "maximum rounds", max(r[-1] for r in records))


if __name__ == "__main__":
    main()
