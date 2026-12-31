"""Finite checks for the exterior cube of a cyclic triple cover.

Run with python3 -B exterior_cube.py and assertions enabled. The determinant
at the special incidence point and the orbit rank are certificates for
specific steps of the proof. A prefix of the period is only a control.
"""
if not __debug__:
    raise RuntimeError("Run this check with Python assertions enabled.")

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import comb


# Evaluate the incidence equation and its two first partial derivatives.

class Jet:
    """a + b dx + c dr with dx^2 = dx dr = dr^2 = 0."""

    def __init__(self, a, b=0, c=0):
        self.a, self.b, self.c = (a, b, c)

    def __add__(x, y):
        if isinstance(y, int):
            y = Jet(y)
        return Jet(x.a + y.a, x.b + y.b, x.c + y.c)
    __radd__ = __add__

    def __neg__(x):
        return Jet(-x.a, -x.b, -x.c)

    def __sub__(x, y):
        return x + -y

    def __rsub__(x, y):
        return y + -x

    def __mul__(x, y):
        if isinstance(y, int):
            y = Jet(y)
        return Jet(x.a * y.a, x.b * y.a + x.a * y.b, x.c * y.a + x.a * y.c)
    __rmul__ = __mul__

    def data(x, p):
        return (x.a % p, x.b % p, x.c % p)

def cross(v, w):
    return [v[i - 2] * w[i - 1] - w[i - 2] * v[i - 1] for i in range(3)]

def incidence(p, r0):
    assert p in (37,43)
    assert all((p % i for i in range(2, p)))
    x, y, z = (Jet(-1, 1), 2, 4)
    r = Jet(r0, 0, 1)
    pts = [3, -3, 7, 6, 5, 13]
    assert len(set((j % p for j in pts + [x.a, y, z, r0, 0]))) == 11
    Q = [(j - x) * (j - y) * (j - z) for j in pts]
    D = [j * (j - r) for j in pts]
    roots = [-f.a * pow(g.a, -1, p) % p for f, g in zip(Q, D)]
    assert len(set(roots)) == 6 and 0 not in roots
    u = [Q[i] * Q[i + 1] for i in (0, 2, 4)]
    v = [Q[i] * D[i + 1] + D[i] * Q[i + 1] for i in (0, 2, 4)]
    w = [D[i] * D[i + 1] for i in (0, 2, 4)]
    a, b, c = cross(u, v)
    F = sum((t * l for t, l in zip([a, b, c], w)))
    R, S = (-a * u[0], b * u[1])
    J = F.c * (S.a * R.b - R.a * S.b) - F.b * (S.a * R.c - R.a * S.c)
    print('prime, r', p, r0, 'incidence positions', roots)
    print('F,Fx,Fr', F.data(p), 'cross', tuple((m.a % p for m in (a, b, c))))
    print('R,Rx,Rr', R.data(p), 'T,Tx,Tr', S.data(p), 'T^2 Fr ds/dx', J % p)
    assert F.a % p == 0 and all((k % p for k in (F.c, J, a.a, b.a, c.a, R.a, S.a, R.a - S.a)))
    assert F.a == 112 * (3290987 * r0 ** 3 - 29342966 * r0 ** 2 + 97735675 * r0 - 128740132)
    assert J % p == {37: 16, 43: 30}[p]
    return J % p


# Crossings and the action on the sum-zero space, with coordinates e_j-e_7.

a = (0, 0, 0, 1, 1, 1, 6)
b = (-3, 0, 3, -6, -5, -4, -7)

def crossing_order(a, b):
    events = sorted(((F(a[j] - a[i], b[i] - b[j]), i, j) for i, j in combinations(range(7), 2) if a[i] != a[j]))
    assert len({t for t, _, _ in events}) == 15 and min(events)[0] > 0
    names = list(range(7))
    out = []
    for t, i, j in events:
        h = names.index(i)
        assert names[h + 1] == j
        names[h:h + 2] = (j, i)
        out.append(h)
    return out

def orbit_rank(p, q, order):
    assert p in (7, 13)
    assert q not in (0, 1) and q ** 3 % p == 1

    def mm(X, Y):
        return [[sum((a * b for a, b in zip(u, v))) % p for v in zip(*Y)] for u in X]

    def sub(X, Y):
        return [[(u - v) % p for u, v in zip(r, s)] for r, s in zip(X, Y)]

    def eye(n):
        return [[int(i == j) for j in range(n)] for i in range(n)]
    I = eye(6)

    def twist(i):
        G = eye(7)
        G[i][i], G[i][i + 1] = (1 - q, 1)
        G[i + 1][i], G[i + 1][i + 1] = (q, 0)
        assert all((sum(v) % p == 1 for v in zip(*G)))
        return [[(x - r[-1]) % p for x in r[:-1]] for r in G[:-1]]

    def exp(G, n):
        X = I
        for _ in range(n):
            X = mm(X, G)
        return X
    T = mm(exp(mm(twist(0), twist(1)), 3), exp(mm(twist(3), twist(4)), 3))
    N = sub(T, I)
    for i in range(6):
        for j in range(6):
            direct = (1 - q) * q ** (i % 3) if i // 3 == j // 3 else 0
            assert N[i][j] == direct % p
    assert mm(N, N) == sub(I, I)

    def insert(B, row):
        # Row echelon insertion over the prime field.
        for i in range(len(row)):
            u = row[i]
            if u == 0:
                continue
            if i in B:
                row = [(v - u * r) % p for v, r in zip(row, B[i])]
            else:
                B[i] = [v * pow(u, -1, p) % p for v in row]
                return True
        return False
    D = {}
    for row in N:
        insert(D, row)
    assert len(D) == 2
    for direction in (1, -1):
        L = R = I
        gens = []
        for i in order:
            g = twist(i)
            assert exp(g, 6) == I
            h = exp(g, direction % 6)
            j = exp(g, -direction % 6)
            x = mm(mm(R, mm(h, h)), L)
            y = mm(mm(R, mm(j, j)), L)
            assert mm(x, y) == I
            gens.append((x, y))
            L = mm(h, L)
            R = mm(R, j)
        B = {}
        queue = []

        def add(A):
            assert sum((A[j][j] for j in range(6))) % p == 0
            if insert(B, sum(A, [])):
                queue.append(A)
        add(N)
        for A in queue:
            for x, y in gens:
                add(mm(mm(x, A), y))
            if len(B) == 35:
                break
        print('p', p, 'q', q, 'direction', direction, 'orbit dimension', len(B))
        assert len(B) == 35


# t-series with polynomial coefficients in u; H B' = -H' B / 3 for B=H^(-1/3).

def mul(u, v):
    p = [F(0)] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            p[i + j] += x * y
    return p

def rows(N, cA):
    if cA:
        c = 0
        other = [(1, -6), (1, -5), (1, -4), (6, -7)]
    else:
        c = 1
        other = [(0, -3), (0, 0), (0, 3), (6, -7)]
    h = [[F(1)]]
    for a, b in other:
        h.append([F(0)] * (len(h) + 1))
        for i in range(len(h) - 1, 0, -1):
            part = mul(h[i - 1], [F(b + (0 if cA else 5), a - c), F(-1, a - c)])
            h[i] = [v + w for v, w in zip(h[i], part)]
    coeffs = [[F(1)]]
    for n in range(1, N + 1):
        p = [F(0)] * (n + 1)
        for i in range(1, min(n, 4) + 1):
            factor = -F(3 * n - 2 * i, 3 * n)
            for j, t in enumerate(mul(h[i], coeffs[n - i])):
                p[j] += factor * t
        coeffs.append(p)
    even = [F(1)]
    odd = [F(1)]
    for i in range((N + 4) // 2):
        even.append(even[-1] * F((9 if cA else 1) * (3 * i + 1), 3 * i + 3))
        odd.append(odd[-1] * F(9 * (6 * i + 5), 6 * i + 9))
    x0 = 0 if cA else -5
    rowE = [[], [], []]
    rowO = [[], [], []]
    for n in range(N + 1):
        for j in range(3):
            part = [F(0)] * (n + 1)
            for d in range(min(j, n) + 1):
                r = mul(coeffs[n - d], [F(comb(d, t) * x0 ** (d - t)) for t in range(d + 1)])
                factor = comb(j, d) * c ** (j - d)
                part = [u + factor * v for u, v in zip(part, r)]
            rowE[j].append(sum((even[i // 2] * part[i] for i in range(0, n + 1, 2))))
            rowO[j].append(sum((odd[i // 2] * part[i] for i in range(1, n + 1, 2)), F(0)))
    return (rowE, rowO)

def determinant(L):
    # Both moments around the triple at zero, only the even one at one.
    U, V = rows(L, True)
    W, _ = rows(L, False)
    out = [F(0)] * (L + 1)
    for i in range(3):
        a, b = ((i + 1) % 3, (i + 2) % 3)
        for j, k, r in ((a, b, 1), (b, a, -1)):
            Z = mul(U[i], mul(V[j], W[k])[:L + 1])
            out = [u + r * v for u, v in zip(out, Z)]
    assert out[:2] == [0, 1]
    return out[1:]

if __name__ == "__main__":
    incidence(37, 18)
    incidence(43, 17)
    order = crossing_order(a, b)
    assert [i+1 for i in order] == [3,4,5,2,3,4,1,2,6,5,3,4,3,2,1]
    for prime, root in [(7, 2), (7, 4), (13, 3), (13, 9)]:
        orbit_rank(prime, root, order)
    D = determinant(42)
    assert D[:4] == [F(1), F(266,45), F(46147,1350), F(23195479,109350)]
    digest = sha256("".join(str(q)+"\n" for q in D).encode()).hexdigest()
    assert digest == "adbe8173d0b20403f583d0f88ea5c3e335714c8f2852141319ec9de622a6cdd4"
    print("D through t^3:", *(str(q) for q in D[:4]))
    print("42 coefficients, reduced rationals with LF:", digest)
