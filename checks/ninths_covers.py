"""Finite controls for M0077, Sections 7 and 8. Run with Python 3.11+.

Reconstruct the gap constraints from conjugate parameters. Test both
collisions with all ties allowed. The analytic and geometric arguments
in the paper are separate from these finite calculations.
"""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, gcd


def conjugate_rows():
    gaps = {}
    for k in (1, 2, 4, 5, 7, 8):
        upper = sorted((k*a) % 9 for a in (1, 4, 5))
        cut = (3*k) % 9
        alpha = (0, 0, 9-cut)
        beta = sorted(9-a for a in upper)
        rho = tuple(sum(a < b for a in alpha) - j
                    for j, b in enumerate(beta, 1))
        assert max(rho) - min(rho) == 1
        if rho.count(max(rho)) == 2:
            assert k % 3 == 2
            continue
        assert k % 3 == 1
        eta = (cut - sum(upper)) % 9
        # All quantities here are scaled by nine. Every lost leading
        # coefficient raises the Wronskian bound by at least nine.
        room = 27 - 12 + eta + sum(upper)
        assert 27 <= room < 54  # positive line degree forces d = 1
        feasible = []
        for e1, *lost in product(range(2), repeat=4):
            if 27 + 9*(e1 + sum(lost)) > room:
                continue
            mu1 = eta if not e1 else 0
            muinf = max(a for a, w in zip(upper, lost) if not w)
            if mu1 + muinf < 9:
                feasible.append((e1, *lost))
        assert feasible == [(int(k != 1), 0, 0, 0)]
        gaps[k] = (upper[2] - upper[1], upper[2] - upper[0])
    assert gaps == {1: (1, 4), 4: (3, 5), 7: (1, 7)}
    return gaps


def profiles(gaps):
    # Use three simultaneous embeddings. If 9 divides the denominator
    # of x, the three orders satisfy v_k = k v_1 modulo 9.
    allowed = [(g, h, h-g, -g) for g, h in gaps.values()]
    good = []
    for v in product(*allowed):
        assert any((u - k*v[0]) % 9 for k, u in zip(gaps, v))
        # Otherwise, the selected multipliers fix x modulo 1.
        # The orders belong to two values of opposite sign separated by R.
        assert len(set(v)) > 1
        if len(set(v)) != 2 or not min(v) < 0 < max(v):
            continue
        R = max(v) - min(v)
        x = Fraction(v[0], R)
        assert all(u and abs(u) < R and (Fraction(u, R)-x) % 1 == 0 for u in v)
        good.append((v, R))
    assert len(good) == 5
    return good


def single(v, R, gaps):
    # A single contact contributes v as well as 0 and an order B > 0.
    # When B=v, allow any increase in the last order by cancellation.
    common = None
    for u, (g, h) in zip(v, gaps.values()):
        possible = set()
        for b in (g, h, h-g):
            a0, a1, a2 = sorted((0, u, b))
            if a1-a0 == g and (a2-a0 == h or a1 == a2):
                possible.add(min(b, R))
        common = possible if common is None else common & possible
    return bool(common)


def double(v, w, gaps):
    for a, b, (g, h) in zip(v, w, gaps.values()):
        if a < 0 and b < 0:
            return False
        r, s, t = sorted((0, a, b))
        if s-r != g or (t > s and t-r != h):
            return False
    return True


def check_contacts():
    gaps = conjugate_rows()
    rows = profiles(gaps)
    for v, R in rows:
        print("x =", Fraction(v[0], R), "R =", R, "orders =", v)
    assert not any(single(v, R, gaps) for v, R in rows)
    trials = list(combinations_with_replacement(rows, 2))
    assert len(trials) == 15
    assert not any(double(v, w, gaps) for (v, _), (w, _) in trials)
    # Synthetic controls for the sorting and cancellation conditions.
    assert single((1, 1, 1), 3, {k: (1, 4) for k in gaps})
    assert double((1, 3, 1), (4, 5, 7), gaps)
    assert double((1, 3, 1), (1, 3, 1), gaps)
    print("Excluded all five single and all fifteen double profiles.")


def check_boxes():
    # Projected lattice classes are differences relative to the last
    # coordinate. Test open intervals for a common real translation.
    for a, b, c in product(range(1, 8), repeat=3):
        count = sum(max(0, -i, -j) < min(c, a-i, b-j)
                    for i in range(-c, a+1) for j in range(-c, b+1))
        assert count == a*b*c - (a-1)*(b-1)*(c-1)
    print("Checked 343 projected boxes.")


def rational_control(n):
    # Section 8. After extracting X^n Y^n and writing W=3s, the residual
    # series is (1+3s)^(1-3n) (1+3s+3s^2)^(-2n-1). Use its log derivative.
    D = [1, 6, 12, 9]
    N = [(1-3*n)*a-(2*n+1)*b for a, b in zip([3, 9, 9], [3, 15, 18])]
    t = [1]
    for m in range(2*n):
        r = sum((N[i] - (m-i)*D[i+1])*t[m-i] for i in range(min(2, m)+1))
        q, rem = divmod(r, m+1)
        assert rem == 0
        t.append(q)
    return Fraction(comb(2*n, n)*t[-1], (27*81)**n)


def check_neighbour():
    j = Fraction(1)
    for n in range(512):
        assert rational_control(n) == j
        j *= Fraction((9*n+1)*(9*n+4)*(9*n+7), 243*(3*n+1)*(n+1)**2)
    assert rational_control(2)/rational_control(1)**2 == Fraction(65, 14)
    c1 = Fraction(1*4*5, 243)
    c2 = c1*Fraction(10*13*14, 243*4*4)
    assert c2/c1**2 == Fraction(91, 16)
    assert c2/c1**2 != rational_control(2)/rational_control(1)**2
    print("512 coefficients match the neighbour J. The quadratic term differs from that of F9 after normalization.")


if __name__ == "__main__":
    check_contacts()
    check_boxes()
    check_neighbour()
