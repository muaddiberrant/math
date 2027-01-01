#!/usr/bin/env python3
"""Exact checks of the explicit examples in the paper (standard library only).

 1. Example 5.2. The even part in z of G_a has diagonal
    3F2(a/9,(a+3)/9,(a+6)/9; 1,a/3; 27t) for a = 2, 4, through index 6.
    The rational function is expanded directly as a power series in x, y, z.
 2. Lemma 4.5 and Example 5.3. For A = ((1-4x)(1-4y))^(-1/2) the coefficient
    of x^i y^j w^(i+j) in the rational lift equals [x^i y^j]A for all
    i, j <= 5, and the lift averaged over w -> -w has diagonal
    sum binomial(2m,m)^2 t^m.
 3. Example 5.1. The coefficients (dm)!/m!^d satisfy the hypergeometric
    recurrence, for d = 2,...,7. The rational function is not expanded.
 4. An illustration of Lemma 4.3 for k = 2, e = 2, 3. In one subdivision of the
    triangle, each small triangle is unimodular, so that it gives monomial
    coordinates with product s that generate the full lattice of monomials.

All checks are finite, and none is used in a proof. The program does NOT check
Theorem 1.1, Corollary 1.2, the Hodge theory of Sections 2 and 3, the general
semistable reduction, the irreducibility or local monodromy of any equation, or
the minimality of the number of variables.

    python3 -B verify.py
"""
from fractions import Fraction as F
from math import comb, factorial
if not __debug__:
    raise SystemExit("run without -O")


# ---- truncated power series in three variables: dict (i,j,k) -> Fraction ----
def mul(p, q, top):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            k = (a[0]+b[0], a[1]+b[1], a[2]+b[2])
            if k[0] <= top[0] and k[1] <= top[1] and k[2] <= top[2]:
                r[k] = r.get(k, 0) + x*y
    return {k: v for k, v in r.items() if v}


def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c*v
    return {k: v for k, v in r.items() if v}


def power(p, e, top):
    r = {(0, 0, 0): F(1)}
    for _ in range(e):
        r = mul(r, p, top)
    return r


def divide(num, den, top):
    """num/den as a power series, by the linear recursion for its coefficients."""
    d0 = den[(0, 0, 0)]
    rest = [(k, v) for k, v in den.items() if k != (0, 0, 0)]
    out = {}
    for i in range(top[0]+1):
        for j in range(top[1]+1):
            for k in range(top[2]+1):
                c = F(num.get((i, j, k), 0))
                for (a, b, e), v in rest:
                    c -= v*out.get((i-a, j-b, k-e), 0)
                if c:
                    out[(i, j, k)] = c/d0
    return out


ONE = {(0, 0, 0): F(1)}
X, Y, Z = ({tuple(int(i == j) for i in range(3)): F(1)} for j in range(3))


def rising(q, n):
    r = F(1)
    for i in range(n):
        r *= q+i
    return r


# ---- 1. the two hypergeometric series of Hassani, Maillard and Zenine ----
def example_hmz(M):
    top = (M, M, 2*M)
    for a in (2, 4):
        u = add(ONE, Z)
        quad = add(add(add({(0, 0, 0): F(3)}, Z, 3), power(Z, 2, top)), Y)
        den = add(mul(power(u, 3, top), quad, top), X)
        num = {k: 3*v for k, v in power(u, 5-a, top).items()}
        G = divide(num, den, top)
        for m in range(M+1):
            want = F(27)**m*rising(F(a, 9), m)*rising(F(a+3, 9), m)*rising(F(a+6, 9), m) \
                / (factorial(m)**2*rising(F(a, 3), m))
            assert G.get((m, m, 2*m), 0) == want, (a, m)
            assert want == rising(m+F(a, 3), 2*m)/factorial(m)**2
        assert G[(1, 1, 2)] != G.get((1, 1, 1), 0)      # the comparison can fail


# ---- 2. the rational lift of an algebraic series ----
def example_lift(M):
    top = (M, M, 2*M)
    xw, yw = mul(X, Z, top), mul(Y, Z, top)
    c = mul(add(ONE, xw, -4), add(ONE, yw, -4), top)
    u = add(ONE, Z)
    full = (M, M, 2*M+1)
    P = add(mul(power(u, 2, full), c, full), ONE, -1)     # P(xw,yw,w), divisible by w
    assert all(k[2] >= 1 for k in P)
    P1 = {(i, j, k-1): v for (i, j, k), v in P.items()}
    Pu = {k: 2*v for k, v in mul(u, c, top).items()}
    E = divide(mul(u, Pu, top), P1, top)                 # w g P_u / P with g = 1+u
    for i in range(M+1):
        for j in range(M+1):
            assert E.get((i, j, i+j), 0) == comb(2*i, i)*comb(2*j, j), (i, j)
    for m in range(M+1):                                 # averaged lift, W = w^2
        assert E.get((m, m, 2*m), 0) == comb(2*m, m)**2


# ---- 3. multinomial coefficients ----
def example_multinomial():
    for d in range(2, 8):
        a = [factorial(d*m)//factorial(m)**d for m in range(12)]
        for m in range(11):
            rhs = d
            for i in range(1, d):
                rhs *= d*m+i
            assert (m+1)**(d-1)*a[m+1] == rhs*a[m]


# ---- 4. the toric model at the origin for k = 2 ----
def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1)**j*m[0][j]*det([r[:j]+r[j+1:] for r in m[1:]]) for j in range(len(m)))


def example_toric():
    for e in (2, 3):
        pts = [(i, j, e-i-j) for i in range(e+1) for j in range(e+1-i)]
        up = [[(i, j, e-i-j), (i+1, j, e-i-j-1), (i, j+1, e-i-j-1)]
              for i in range(e) for j in range(e-i)]
        down = [[(i+1, j, e-i-j-1), (i, j+1, e-i-j-1), (i+1, j+1, e-i-j-2)]
                for i in range(e-1) for j in range(e-1-i)]
        tri = up+down
        assert len(tri) == e*e and all(p in pts for t in tri for p in t)
        for t in tri:
            # Rays lie at height h = 1 in the lattice {(v,h): v0+v1+v2 = e h}, which has
            # coordinates (v0,v1,h). A basis there means dual monomial coordinates z_j.
            assert abs(det([[v[0], v[1], 1] for v in t])) == 1
            # s = z_0 z_1 z_2 since h = 1 on each ray; x_i = prod z_j^(v_j[i]), v >= 0,
            # and no x_i is a unit at the fixed point
            assert all(sum(v) == e for v in t)
            inner = all(any(v[i] for v in t) for i in range(3))
            assert inner


if __name__ == "__main__":
    example_hmz(6)
    print("1. hypergeometric diagonals, a = 2, 4, indices 0..6: ok")
    example_lift(5)
    print("2. rational lift, 36 coefficients, and sum C(2m,m)^2 t^m: ok")
    example_multinomial()
    print("3. multinomial recurrences, d = 2..7: ok")
    example_toric()
    print("4. toric coordinates for k = 2, e = 2, 3: ok")
