"""Exact finite checks for M0050. Coefficients in ascending order."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import comb, factorial, gcd


def primitive(p):
    while p and not p[-1]:
        p.pop()
    if not p:
        return []
    d = gcd(*p) * (1 if p[-1] > 0 else -1)
    return [x // d for x in p]


def common(p, q):
    """Euclidean algorithm over Q, clearing denominators after each step."""
    while q:
        if len(p) < len(q):
            p, q = q, p
            continue
        shifted = [0] * (len(p) - len(q)) + q
        p = primitive([q[-1]*x - p[-1]*y for x, y in zip(p, shifted)])
    return primitive(p[:])


def reflect(p):
    # Substitute 1-t.
    return [(-1)**j * sum(comb(i, j)*p[i] for i in range(j, len(p)))
            for j in range(len(p))]


def factor(n, d, k):
    p = [0] * (k*n + 1)
    for i in range(d + 1):
        p[k*(n-d+i)] = (-1)**i * comb(d, i)
    return p


def trace(n, d, alternating):
    coeff = [0] * (n+1)
    for perm in permutations(range(n)):
        left = set(range(n))
        lengths = []
        while left:
            i = min(left)
            length = 0
            while i in left:
                left.remove(i)
                length += 1
                i = perm[i]
            lengths.append(length)
        closed = len(lengths)-1
        sign = (-1)**(n-len(lengths)) if alternating else 1
        coeff[lengths[0]] += sign * (d if alternating else -d)**closed
    scale = factorial(n-1) * (-1)**(n-1-d if alternating else d)
    assert coeff == [scale*x for x in factor(n, d, 1)]


def check(a, b, n_alt, n_sym, k):
    f = factor(n_alt, a, k)
    g = reflect(factor(n_sym, b, k))
    h = common(f, factor(n_alt, a, k+1))
    assert h == primitive([0]*(k*(n_alt-a)) + reflect([0]*a + [1]))
    if b:
        # The other consecutive pair in the variable 1-t.
        reflected = common(g, reflect(factor(n_sym, b, k+1)))
        assert reflected == primitive([0]*b + reflect([0]*(k*(n_sym-b)) + [1]))
    target = primitive([0]*b + reflect([0]*a + [1]))
    assert common(h, g) == target
    if k % 6:
        assert common(f, g) == target
    elif b:
        assert len(common(f, g)) == len(target) + 2*min(a, b)

    N = a+b-1
    p = [0]*(N+1)
    for j in range(b, N+1):
        for i in range(N-j+1):
            p[j+i] += comb(N, j)*comb(N-j, i)*(-1)**i
    assert p[:b] == [0]*b
    assert reflect(p)[:a] == [int(i == 0) for i in range(a)]


def projected_types(types, n, alternating):
    """Rank by Hodge type of a graded permutation projector.

    One sorted word per orbit suffices. Its projected orbit spans at most
    one line, detected by the coefficient at that word in the signed sum.
    Repeated Hodge types at different indices denote independent letters.
    """
    ranks = Counter()
    for word in combinations_with_replacement(range(len(types)), n):
        odd = [sum(types[i]) % 2 for i in word]
        coeff = 0
        for perm in permutations(range(n)):
            if any(word[i] != word[j] for i, j in enumerate(perm)):
                continue
            inversions = sum(alternating + odd[i]*odd[j]
                             for pos, i in enumerate(perm) for j in perm[:pos]
                             if j > i)
            coeff += (-1)**inversions
        if coeff:
            p, q = zip(*(types[i] for i in word))
            ranks[sum(p), sum(q)] += 1
    return ranks


def check_hodge(n):
    even, pos, neg = (0, 0), (1, 0), (0, 1)
    elliptic = [even, pos, neg, (1, 1)]
    # Compare with the projective bundle formula for the symmetric product.
    ranks = projected_types(elliptic, n, False)
    assert ranks == Counter((p+i, q+i) for p, q in elliptic for i in range(n))
    assert max(abs(p-q) for p, q in ranks) == 1
    # Tensoring with H^1(E) detects each off-diagonal type.
    for p, q in ranks:
        assert max(abs(p-q+d) for d in (-1, 1)) == abs(p-q)+1
    assert projected_types([pos], n, True) == {(n, 0): 1}
    assert projected_types([even, pos, pos], n, False)[2, 0] == 1
    assert projected_types([even, (3, 0)], n, False)[3, 0] == 1


def check_correction(shear):
    """Rational pairing model for Proposition 4, not a geometric example.

    Two hyperbolic planes, with 'algebraic' subspace spanned by the first
    three coordinates and radical the third line. The stable plane varies
    but has the same numerical quotient for every shear.
    """
    def transpose(A):
        return list(zip(*A))

    def times(A, B):
        return [tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(B))
                for row in A]

    def subtract(A, B):
        return [tuple(x-y for x, y in zip(r, s)) for r, s in zip(A, B)]

    identity = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    pairing = [identity[i] for i in (1, 0, 3, 2)]
    change = [(1, 0, 0, 0), (0, 1, 0, -shear),
              (shear, 0, 1, 0), (0, 0, 0, 1)]
    inverse = times(pairing, times(transpose(change), pairing))
    assert times(inverse, change) == identity
    # A nonsemisimple unit on the stable plane and a nilpotent block outside.
    blocks = [(2, 1, 0, 0), (0, 2, 0, 0), (0, 0, 0, 1), (0, 0, 0, 0)]
    U = times(change, times(blocks, inverse))
    assert times(pairing, U) == times(transpose(U), pairing)
    square = times(U, U)
    stable = times(square, square)
    # Lift two numerical generators with arbitrary radical components,
    # then apply U^4 before forming the intersection matrix.
    lifts = [(1, 1), (1, -1), (3, 7), (0, 0)]
    z = times(stable, lifts)
    dual = times(transpose(z), pairing)
    (a, b), (c, d) = times(dual, z)
    det = a*d-b*c
    gram_inv = [(Fraction(d, det), Fraction(-b, det)),
                (Fraction(-c, det), Fraction(a, det))]
    F = times(z, times(gram_inv, dual))
    assert times(F, F) == F
    assert times(pairing, F) == times(transpose(F), pairing)
    assert times(F, stable) == stable
    assert times(F, [(0,), (0,), (1,), (0,)]) == [(0,)] * 4
    Q = subtract(identity, F)
    corrected = times(Q, times(U, Q))
    assert times(corrected, corrected) == [(0,)*4] * 4
    assert corrected != [(0,)*4] * 4


if __name__ == '__main__':
    traces = count = 0
    for n in range(2, 8):
        for d in range(n):
            for alt in (False, True):
                trace(n, d, alt)
                traces += 1
    for a in range(6):
        for b in range(6):
            m = max(a, b)
            if not m:
                # Both traces reduce to coprime powers, forcing the zero motive.
                f = factor(3, 0, 2)
                assert common(f, reflect(f)) == [1]
                continue
            sizes = [(m+1, m+1), (m+2, m+2)]
            if a and b and a != b:
                sizes.append((a+1, b+1))
            for n_alt, n_sym in sizes:
                for k in range(m, m+6):
                    check(a, b, n_alt, n_sym, k)
                    count += 1
    degrees = range(2, 7)
    for n in degrees:
        check_hodge(n)
    shears = range(-4, 5)
    for shear in shears:
        check_correction(shear)
    print('Rational correction models:', len(shears))
    print('Signed trace cases:', traces)
    print('Polynomial cases:', count)
    print('Graded Hodge checks in degrees:', *degrees)
