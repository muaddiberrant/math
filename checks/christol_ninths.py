"""Build a rational function for Christol's ninths, using integer arithmetic.

python3 -B christol_ninths.py
python3 -B christol_ninths.py --output christol.json

A polynomial is represented by rows [i,j,k,c] for c*X^i*Y^j*Z^k.
The optional output is the complete quotient of two integer polynomials.
The formula fixes their common scalar by primitive content and positive
denominator constant. The coefficient check is finite.
"""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import gcd
import json

if not __debug__:
    raise RuntimeError("Run this check with Python assertions enabled.")

# Exact sparse polynomials over Z[a], where a^2=a-1.
zero = (0, 0, 0)


def add(f, g):
    u = f.copy()
    for m, (c, d) in g.items():
        a, b = u.get(m, (0, 0))
        u[m] = (a+c, b+d)
    return {m: v for m, v in u.items() if v != (0, 0)}


def multiply(f, g):
    u = {}
    for (i, j, k), (a, b) in f.items():
        for (l, m, n), (c, d) in g.items():
            e = (i+l, j+m, k+n)
            p, q = u.get(e, (0, 0))
            u[e] = (p+a*c-b*d, q+a*d+b*(c+d))
    return {m: v for m, v in u.items() if v != (0, 0)}


class Poly:
    def __init__(self, z):
        if isinstance(z, Poly):
            self.p = z.p
        elif isinstance(z, int):
            self.p = {zero: (z, 0)} if z else {}
        else:
            self.p = z

    def __neg__(self):
        return Poly({m: (-a, -b) for m, (a, b) in self.p.items()})

    def __add__(self, other):
        return Poly(add(self.p, Poly(other).p))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        return Poly(multiply(self.p, Poly(other).p))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        f = Poly(1)
        for _ in range(n):
            f = f * self
        return f

    def conjugate(self):
        return Poly({m: (a+b, -b) for m, (a, b) in self.p.items()})

    def divide_x(self):
        assert all(i > 0 for i, j, k in self.p)
        return Poly({(i-1, j, k): v for (i, j, k), v in self.p.items()})

    def rotate(self):
        # Substitute a^2*x, with a^2 a primitive cube root of unity.
        def rotation(i, a, b):
            return [(a, b), (-a-b, a), (b, -a-b)][i % 3]
        return Poly({m: rotation(m[0], *v) for m, v in self.p.items()})

    def rename(self):
        assert all(i % 3 == 0 for i, j, k in self.p)
        return Poly({(i//3, j, k): v for (i, j, k), v in self.p.items()})

    def rational(self):
        assert all(b == 0 for a, b in self.p.values())
        return {m: a for m, (a, b) in self.p.items()}


def raw():
    a = Poly({zero: (0, 1)})
    x, y, z = [Poly({tuple(int(i == j) for i in range(3)): (1, 0)}) for j in range(3)]
    assert not (a*a-a+1).p
    s = a*(1+x)**3
    d = (s*s-s+1).divide_x()
    h = 1-2*s
    w = 1+x+x*y
    b = sum(w**(8-j)*(1+x)**j for j in range(9))
    assert not (x*y*b - w**9 + (1+x)**9).p
    h1 = h*d + y*b
    numerator = 27*(1+a)*(1+x)**2*w**4*(s**2*h1 + (1-s)**2*y*b)
    denominator = d*b*h1 - z*h**2*w**9
    assert numerator.p[zero] == denominator.p[zero] != (0, 0)
    return numerator, denominator


def trace():
    n, d = raw()
    u = d.rotate()
    v = u.rotate()
    r = n*u*v
    p = (r + r.rotate() + r.rotate().rotate()).rename()
    q = (d*u*v).rename()
    # At this point the trisection is p/(3q). Average in a.
    num = (p*q.conjugate() + p.conjugate()*q).rational()
    den = (6*q*q.conjugate()).rational()
    factor = gcd(*num.values(), *den.values())
    if den[zero] < 0:
        factor = -factor
    return tuple({m: v//factor for m, v in f.items()} for f in (num, den))


def diagonal(num, den, N):
    # Formal division in an (N+1)^3 box. Scale terms by d^(i+j+k+1).
    # The inner recurrence uses integers only.
    d = den[zero]
    P = {m: v for m, v in num.items() if max(m) <= N}
    Q = [(i, j, k, v*d**(i+j+k-1)) for (i, j, k), v in den.items()
         if (i, j, k) != zero and max(i, j, k) <= N]
    table = {}
    for i in range(N+1):
        for j in range(N+1):
            rows = [e for e in Q if e[0] <= i and e[1] <= j]
            for k in range(N+1):
                key = (i, j, k)
                table[key] = P.get(key, 0)*d**(i+j+k) - sum(
                    c*table[i-a, j-b, k-e] for a, b, e, c in rows if e <= k)
    return [Fraction(table[i, i, i], d**(3*i+1)) for i in range(N+1)]


def check(num, den):
    assert den[zero] > 0 and num[zero] == den[zero]
    values = diagonal(num, den, 12)
    expected = Fraction(1)
    for i, v in enumerate(values):
        assert v == expected, (i, v, expected)
        expected *= Fraction((9*i+1)*(9*i+4)*(9*i+5), 243*(3*i+1)*(i+1)**2)
    bad = num.copy()
    bad[1, 1, 1] = bad.get((1, 1, 1), 0) + 1
    assert diagonal(bad, den, 1)[1] != values[1]
    print("13 coefficients from the expanded quotient agree. The perturbation was rejected.")
    print("First four coefficients:", *(str(v) for v in values[:4]))


def export(num, den):
    data = {}
    for label, f in zip(("numerator", "denominator"), (num, den)):
        data[label] = [[*m, v] for m, v in sorted(f.items())]
        print(label, "terms", len(f), "partial degrees", tuple(map(max, zip(*f))), "constant", f[zero])
    return json.dumps(data, separators=(",", ":")) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Create a new coefficient file in JSON format.")
    args = parser.parse_args()
    num, den = trace()
    check(num, den)
    text = export(num, den)
    print("JSON SHA-256", sha256(text.encode("ascii")).hexdigest())
    if args.output:
        with open(args.output, "x", encoding="ascii", newline="\n") as out:
            out.write(text)
