"""Exact, finite controls for the rank-four splitting theorem. Run with assertions."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

A = (2, 6, 8, 9)
U = tuple(k for k in range(15) if gcd(k, 15) == 1)


def log_length(k, q):
    """Compute the modification length directly from the twisted residues."""
    b = (k * q) % 1
    total = F(k, 3) % 1 + sum((-F(k * a, 15) - b) % 1 for a in A) + 3 * b
    return -((-total) // 1)


def check_table():
    rows = {
        (1, 4): ((6, 7, 9, 13), F(8, 3)),
        (2, 8): ((3, 11, 12, 14), F(10, 3)),
        (7, 13): ((1, 3, 4, 12), F(5, 3)),
        (11, 14): ((2, 6, 8, 9), F(7, 3)),
    }
    for group, (expected, s) in rows.items():
        for k in group:
            x = sorted((-k * a) % 15 for a in A)
            assert tuple(x) == expected
            assert F(sum(x), 15) + F(k, 3) % 1 == s
            assert 15 - x[-1] < 5 * k % 15 < 15 - x[0]
            assert log_length(k, F(0)) <= 4
    # Equality with a position must not register as a wrap.
    assert log_length(2, F(1, 10)) == 4
    assert log_length(2, F(1, 10) + F(1, 1000)) == 5
    # q = 1/2 works in some classes but not in all.
    assert log_length(1, F(1, 2)) == 5 and log_length(11, F(1, 2)) == 4
    total = 0
    for d in range(1, 61):
        D = lcm(15, d)
        for a in range(d):
            if gcd(a, d) != 1:
                continue
            if d <= 4:
                k = {(0, 1): 1, (1, 2): 11, (1, 3): 1, (2, 3): 2,
                     (1, 4): 1, (3, 4): 7}[a, d]
            else:
                k = next(t for t in range(1, D) if gcd(t, D) == 1 and t*a % d == 1)
            assert gcd(k, D) == 1 and log_length(k, F(a, d)) <= 4
            total += 1
    print("Reduced twists with denominators at most 60:", total)


def P(n):
    return F(n**3 * (3*n - 2), 3)


def Q(n):
    return F(prod(15*n + a for a in A), 15**4)


def columns(count, q):
    """Standard solution and zero-initial solution forced by t(1-t)^q/(1-2t)."""
    standard, forced, b, g = [F(1)], [F(0)], F(1), F(0)
    for n in range(1, count + 1):
        g = 2*g + b
        b *= (n-1-q) / n
        standard.append(Q(n-1) * standard[-1] / P(n))
        forced.append((Q(n-1) * forced[-1] + g) / P(n))
    return standard, forced


def local_records():
    # Taking coefficients of the scalar equation is independent of the bundle test.
    N = 1600
    primes = [p for p in range(7, 102) if all(p % a for a in range(2, isqrt(p)+1))]
    queries = 0
    for q in (F(0), F(1, 2)):
        std, sol = columns(N, q)
        for p in primes:
            assert all(u.denominator % p for u in std)
            if log_length(pow(p, -1, 30), q) > 4:
                continue
            power = p
            while 2 * power <= N:
                # A witness within 2*p^j also lies within the manuscript bound.
                assert any(v.denominator % power == 0 for v in sol[:2*power+1]), (p, q, power)
                queries += 1
                if q:
                    break
                power *= p
        # Split control. The exact particular sequence 2^n has a rational generating
        # function. Its forcing is computed by applying L, without the factor chi.
        if not q:
            recovered = [F(0)]
            for n in range(1, N+1):
                rhs = P(n)*2**n - Q(n-1)*2**(n-1)
                recovered.append((Q(n-1)*recovered[-1] + rhs) / P(n))
                assert recovered[-1] == 2**n - std[n]
            for p in primes:
                assert all(v.denominator % p for v in recovered)
    print("Finite prime, twist and level tests:", queries)
    print("Split control through index", N, "at", len(primes), "primes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check_table()
    local_records()
