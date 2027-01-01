"""Rational diagonals obtained from degree-seven maps. Python 3.10+.

    python3 -B degree_seven.py
    python3 -B degree_seven.py --terms 6
    python3 -B degree_seven.py --evaluate 2 -1 1 1/2

The last command evaluates the four-variable rational function for K
at a generic point, using exact rational arithmetic in a tower of
algebras of total rank 24. Intermediate denominators must be units.
At special points the formula can require cancellation before evaluation.
The default test computes Taylor coefficients separately using the
local branches. All tests of diagonal coefficients are finite.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import gcd

if not __debug__:
    raise RuntimeError("Run the checks with assertions enabled.")


def pair(x, z, y, omega, root, k=5, e=1, a=-2, sign=1, other=1):
    """F,G on one sheet. omega^2+omega+1=0, a=k*(3*delta-e)."""
    assert k >= 1 and e in (1, 2)
    ep = gcd(k, 2)
    assert sign in (-1, 1) and other**ep == 1
    u = x*z*y
    d = 1 + 2*omega*(1+x)**k
    # m=x*m1, n=x*n1, l=x*l1. Avoid monomial poles.
    mu = 2*(3+3*u+u*u)/(d+3)
    m1 = z*y*mu
    m = x*m1
    diff = 2*omega*sum((1+x)**i for i in range(k))
    n1 = -(diff*(d+1+2*omega)+4*m1)/(2*m*(d+3)+4)
    n = x*n1
    l1 = n1-m1
    s = m*n
    q1 = (d*(m1+n1)+2*m*m*n1+3*(m1-n1))/2
    b1 = n1*(d-3)-q1
    Q = x*q1
    A = (d-1-2*m)/(2*omega*(1+u))
    R = A**3
    D = Q**2+4*R
    C = A/(1+x)**k
    if ep == 2:
        C = other*root(C)
    E = 2*sign*root(D/4)
    lam = (Q+E)/2
    w = 1+z+4*(lam-1)+2*(ep-1)*(C-1)
    h = w**k*C**(ep*(k-1)//2)
    hz = k*h/w
    power = (w*w*(1+x)*C**ep)**a
    phi = 12*k*omega*(1+x)**(k-1)*(1+u)**2/(d+3)
    # P(1)/x, P'(1)/x and P(s)/s, respectively.
    p1 = m1+n1+b1-2*m1*n
    dp = 2*(m1+n1)+b1
    px = (m+n)*s+x*b1-2
    v = (Q-2/h**3)*x*l1
    g1 = (D+v)/(1-s)
    gp = (v-s*(D+2*v))/(1-s)**2
    # Product J_d*L_e/x after cancelling two removable factors.
    res1 = g1*dp-gp*p1 if e == 1 else g1*p1
    prod = 9*(x*p1**2*(D+v*s)/(1-s)**(3-e)-px*res1)/(m*(d+3)+2)
    den = 1-h**3*Q-h**6*R
    if isinstance(den, Series) and sign == other == 1:
        r = 1/den.cancel_z()
    else:
        r = z/den
    core = r/(mu*n1*l1)
    F = core*hz*h**(2*e+2)*power*phi*prod/(2*(1-omega**e)*E)
    G = core*h**3*D
    return F, G


# Finite free algebras. A generator alpha satisfies alpha^degree = c.
# All embeddings are summed implicitly, using traces of multiplication.
def extend(base, degree, c):
    assert degree in (2, 3)
    c = base(c)

    class Level:
        rank = degree*getattr(base, "rank", 1)

        def __init__(self, f):
            if isinstance(f, Level):
                self.v = f.v
            elif isinstance(f, tuple):
                assert len(f) == degree
                self.v = tuple(map(base, f))
            else:
                self.v = (base(f),)+(base(0),)*(degree-1)

        def __neg__(self):
            return Level(tuple(-a for a in self.v))

        def __add__(self, other):
            if getattr(other, "rank", 0) > Level.rank:
                return NotImplemented
            return Level(tuple(a+b for a, b in zip(self.v, Level(other).v)))

        __radd__ = __add__

        def __sub__(self, other):
            return self+(-other)

        def __rsub__(self, other):
            return other+(-self)

        def __mul__(self, other):
            if getattr(other, "rank", 0) > Level.rank:
                return NotImplemented
            if not isinstance(other, Level):
                return Level(tuple(a*base(other) for a in self.v))
            tmp = [base(0)]*(2*degree-1)
            for i, a in enumerate(self.v):
                for j, b in enumerate(other.v):
                    tmp[i+j] += a*b
            for i in range(degree, len(tmp)):
                tmp[i-degree] += tmp[i]*c
            return Level(tuple(tmp[:degree]))

        __rmul__ = __mul__

        def inv(self):
            if degree == 2:
                a, b = self.v
                adj = Level((a, -b))
            else:
                a, b, d = self.v
                adj = Level((a*a-c*b*d, c*d*d-a*b, b*b-a*d))
            norm = (self*adj).v[0]
            return adj*(1/norm)

        def __truediv__(self, other):
            if getattr(other, "rank", 0) > Level.rank:
                return NotImplemented
            if isinstance(other, Level):
                return self*other.inv()
            return self*(1/base(other))

        def __rtruediv__(self, other):
            return self.inv()*other

        def __pow__(self, n):
            if n < 0:
                return self.inv()**(-n)
            if n == 0:
                return Level(1)
            if n == 1:
                return self
            t = (self*self)**(n//2)
            return t*self if n & 1 else t

    return Level, Level((0, 1)+(0,)*(degree-2))


def rational_value(t1, t2, t3, t4, k=5, e=1, a=-2):
    """Evaluate the rational function over Q, with generic rational inputs."""
    fld, sq = extend(Fraction, 2, -3)
    omega = (sq-1)/2
    fld, x = extend(fld, 3, t1)
    fld, z = extend(fld, 2, t2)

    def root(c):
        nonlocal fld
        fld, r = extend(fld, 2, c)
        return r
    f, g = pair(x, z, Fraction(t3), omega, root, k, e, a)
    out = f/(1-Fraction(t4)*g)
    assert out.rank == 24*gcd(2, k)
    # Normalized trace for each pure power extension is the constant slot.
    total = out.rank
    while hasattr(out, "rank"):
        out = out.v[0]
    return out*total/12


# Sparse Taylor series over Q[omega] in x,z,y, with one common integer
# denominator. Reduce modulo the three truncation bounds after each product.
O = (0, 0, 0)


class Series:
    def __init__(self, f, den=1):
        if isinstance(f, Series):
            self.t, self.d = f.t, f.d
            return
        if isinstance(f, int):
            f = {O: (f, 0)}
        t = {m: v for m, v in f.items() if v != (0, 0)}
        assert den != 0
        if den != 1:
            g = gcd(den, *(a for v in t.values() for a in v))
            if den < 0:
                g = -g
            if g != 1:
                t = {m: (a//g, b//g) for m, (a, b) in t.items()}
                den //= g
        self.t, self.d = t, den

    def __neg__(self):
        return Series({m: (-a, -b) for m, (a, b) in self.t.items()}, self.d)

    def __add__(self, other):
        g = Series(other)
        h = gcd(self.d, g.d)
        u, v = g.d//h, self.d//h
        t = {m: (u*a, u*b) for m, (a, b) in self.t.items()}
        for m, (a, b) in g.t.items():
            c, d = t.get(m, (0, 0))
            t[m] = (c+v*a, d+v*b)
        return Series(t, self.d*u)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        g = Series(other)
        t = {}
        I, J, K = self.bounds
        for (i, j, k), (a, b) in self.t.items():
            for (l, m, n), (c, d) in g.t.items():
                if i+l <= I and j+m <= J and k+n <= K:
                    key = i+l, j+m, k+n
                    p, q = t.get(key, (0, 0))
                    t[key] = p+a*c-b*d, q+a*d+b*(c-d)
        return Series(t, self.d*g.d)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            return self.inv()**(-n)
        if n == 0:
            return Series(1)
        if n == 1:
            return self
        z = (self*self)**(n//2)
        return z*self if n & 1 else z

    def inv(self):
        a, b = self.t[O]
        z = Series({O: ((a-b)*self.d, -b*self.d)}, a*a-a*b+b*b)
        for _ in range(sum(self.bounds).bit_length()):
            err = 1-self*z
            if not err.t:
                break
            z += err*z
        return z

    def __truediv__(self, other):
        if isinstance(other, int):
            return Series(self.t, self.d*other)
        return self*other.inv()

    def __rtruediv__(self, other):
        return self.inv()*other

    def root(self):
        # Compute inverse square root by Newton iteration at constant 1.
        assert self.t[O] == (self.d, 0)
        z = Series(1)
        for _ in range(sum(self.bounds).bit_length()):
            err = 1-self*z*z
            if not err.t:
                break
            z += (err*z)/2
        return self*z

    def cancel_z(self):
        # This is the only loss of precision. We reserved one extra z degree.
        assert all(j > 0 for i, j, k in self.t)
        return Series({(i, j-1, k): v for (i, j, k), v in self.t.items()}, self.d)

    def coefficient(self, i):
        a, b = self.t.get((3*i, 2*i, i), (0, 0))
        assert b == 0
        return Fraction(a, self.d)


def test(N, k, e, a, sign=1, other=1):
    assert N >= 1
    Series.bounds = 3*N, 2*N+1, N
    x, z, y = (Series({u: (1, 0)}) for u in [(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    F, G = pair(x, z, y, Series({O: (0, 1)}), Series.root, k, e, a, sign, other)
    b, delta = Fraction(e, 3), Fraction(e*k+a, 3*k)
    target = Fraction(int(sign == other == 1))
    got = []
    for i in range(N+1):
        observed = F.coefficient(i)
        assert observed == target, (i, observed, target)
        got.append(observed)
        if i == N:
            break
        target *= ((i+b)**2-delta**2)*(i+2*delta)*(i+1-2*delta)/((i+b)*(i+1)**3)
        F *= G
    if sign == other == 1 and (k, e, a) == (5, 1, -2):
        assert (F+x**(3*N)*z**(2*N)*y**N).coefficient(N) != got[-1]
        print("K through index", N, *(str(c) for c in got))
        print("Perturbed last coefficient rejected.")
    else:
        print("e", e, "delta", delta, "signs", sign, other, "through index", N, "OK")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--evaluate", nargs=4, type=Fraction, help="Four generic rational inputs")
    parser.add_argument("--terms", type=int, default=5, help="Number of terms to test for K")
    args = parser.parse_args()
    if args.evaluate:
        result = rational_value(*args.evaluate)
        # An exact fallback for inputs beyond the decimal conversion limit.
        try:
            print(result)
        except ValueError:
            print(hex(result.numerator), "/", hex(result.denominator))
    else:
        test(args.terms-1, 5, 1, -2)
        test(2, 5, 1, -2, -1)
        test(2, 2, 2, -3)
        test(2, 2, 2, -3, 1, -1)
        test(2, 2, 2, -3, -1, 1)
        test(2, 2, 2, -3, -1, -1)
        test(3, 1, 1, 3)
        test(3, 4, 2, -13)
