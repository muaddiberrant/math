"""Exact checks for the height-three family, using only the standard library.

Formal computations use R=r^M as an independent variable. The power
r^(2M) outside the coefficient is removed separately. No search cutoff
on the geometric parameter M is used by the identities.
"""
if not __debug__:
    raise RuntimeError("Run this check with Python assertions enabled.")

from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod


class Polynomial:
    """Sparse integer polynomials in four indeterminates."""
    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(0, 0, 0, 0): terms}
        self.terms = {m: v for m, v in terms.items() if v}

    def __neg__(self):
        return Polynomial({m: -v for m, v in self.terms.items()})

    def __add__(self, other):
        t = self.terms.copy()
        if isinstance(other, int):
            other = Polynomial(other)
        for m, c in other.terms.items():
            t[m] = t.get(m, 0) + c
        return Polynomial(t)
    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            return Polynomial({m: other*v for m, v in self.terms.items()})
        t = {}
        for u, a in self.terms.items():
            for v, b in other.terms.items():
                w = tuple(i+j for i, j in zip(u, v))
                t[w] = t.get(w, 0) + a*b
        return Polynomial(t)
    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return prod([self]*n, start=Polynomial(1))

    def zero(self):
        return not self.terms


def letters():
    return [Polynomial({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]


def identities():
    z, d, S, H = letters()  # S = s^3
    relation = d*z*(1-z*S) - (z+H)*(1-z-H)
    a, b = 1-d*S, d-1+2*H
    Y = 2*a*z+b
    A, B = (1-d)**2+4*H*d, 4*d*H*(1-H)
    assert (Y**2-(A-B*S)-4*a*relation).zero()
    assert ((B*Y)**2 - (-B)**3*S - A*B**2 - 4*B**2*a*relation).zero()
    # Set the reciprocal variables and compute the cleared products.
    U, V, R, t = letters()
    U1, V1 = U+1, V+1
    P, L = U*V, U1*V1
    delta = P-t*L
    G = P*(U1**2-R*V1**2)**2+4*t*R*L**3
    # H=tL/P and d=R V1^2/U1^2
    # denominator for A: P U1^4, for B: P^2 U1^2
    an = P*(U1**2-R*V1**2)**2 + 4*t*L*R*V1**2*U1**2
    bn = 4*R*V1**2*t*L*(P-t*L)
    assert (an-G).zero()
    assert (bn-4*t*R*V1**3*delta*U1).zero()
    J0 = 16*t**2*P*delta**2*G
    # A B^2 = (V1/(P U1))^6 R^2 J0
    assert (an*bn**2*P - V1**6*R**2*J0*U1**2).zero()
    assert not (an*bn**2*P - V1**6*R**2*J0*U1).zero()
    plane_degree = max(u+v for u, v, r, i in J0.terms)
    r_degree = max(r for u, v, r, i in J0.terms)
    assert (plane_degree, r_degree) == (12, 2)
    print("Cleared identities and wrong-scale rejection passed.")
    print("J0 terms", len(J0.terms), "degree in the plane", plane_degree,
          "degree in R", r_degree)


def fraction(x):
    return x % 1 or Q(1)


def parameters(b, d):
    return [fraction(z) for z in (b-d, b+d, 2*d, -2*d)]


def controls():
    # The order of the factors is x,1-x,1-y,1-q,1-w,v,1-v.
    for b, d in product((Q(1, 3), Q(2, 3)), (Q(1, 5), Q(2, 9))):
        h = (-b, d, -b-d, -2*d, 2*d-1, 0, 0)
        j = (0, 0, 0, 0, 0, b, -d)
        s0 = (-1, 0, -1, 0, 0, 1, 0)
        r0 = (0, 1, -1, -2, 2, 0, -1)
        assert all(h[i]+j[i] == b*s0[i]+d*r0[i]-int(i == 4) for i in range(7))
    b, d = Q(1, 3), Q(1, 5)
    upp = parameters(b, d)
    rows = {}
    for k in range(1, 15):
        if gcd(k, 15) != 1:
            continue
        u, cut = tuple(sorted(int(15*fraction(k*x)) for x in upp)), int(15*fraction(k*b))
        assert min(u) < cut < max(u)
        rows.setdefault((u, cut), []).append(k)
    for (u, cut), ks in rows.items():
        print("units", ks, "upper", u, "cut", cut)
    assert len(rows) == 4
    deleted = []
    for k in (1, 13, 4, 7):
        a, = [x for x in upp if fraction(k*x) < fraction(k*b)]
        deleted.append(int(15*a))
    assert deleted == [2, 6, 8, 9]
    # Euler beta products vs differential recurrence from the integer numerators.
    coefficient = Q(1)
    moments = [Q(1)]*4
    c = []
    for n in range(128):
        assert coefficient == prod(moments)
        c.append(coefficient)
        coefficient *= Q(3*prod(15*n+i for i in (2, 6, 8, 9)),
                         15**4*(3*n+1)*(n+1)**3)
        for i, a in enumerate(upp):
            moments[i] *= (a+n)/((b if i == 0 else Q(1))+n)
    assert c[:3] == [Q(1), Q(32, 625), Q(21896, 1171875)]
    print("128 coefficients agree. Initial terms", *(str(x) for x in c[:4]))
    # All reduced denominators through 72, including the common-factor case.
    total = 0
    for M in range(1, 73):
        for a in range(1, M+1):
            if gcd(a, M) > 1:
                continue
            for b in (Q(1, 3), Q(2, 3)):
                data = parameters(b, Q(a, M))
                if M in (1, 2, 3, 6):
                    assert b in data or 1 in data
                    continue
                assert 1 not in data and b not in data
                L = lcm(M, 3)
                k = next(i for i in range(a, L+1, M) if gcd(i, L) == 1)
                b0 = fraction(k*b)
                assert fraction(k*b0) == b
                assert [fraction(k*x) for x in parameters(b0, Q(1,M))] == data
                total += 1
    print("Reduced parameter tests through 72:", total)


if __name__ == "__main__":
    identities()
    controls()
