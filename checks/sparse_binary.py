"""Euler factors from sparse Taylor coefficients, characteristic two.

Python 3.11+, standard library. Check the folded determinant, trace
descent and both finite ranges in the small-field reconstruction.
All rings and inputs are constructed below.
"""
from itertools import permutations
from math import comb, isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


class W(tuple):
    """Unramified quadratic ring modulo 256, in the basis 1,w with w²+w+1=0."""
    def __new__(cls, a, b=0):
        if isinstance(a, W):
            return a
        return tuple.__new__(cls, (a % 256, b % 256))

    def __neg__(self):
        return W(-self[0], -self[1])

    def __add__(self, other):
        a, b = self
        c, d = W(other)
        return W(a+c, b+d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-W(other))

    def __mul__(self, other):
        a, b = self
        c, d = W(other)
        return W(a*c-b*d, a*d+b*c-b*d)

    __rmul__ = __mul__

    def sigma(self):
        a, b = self
        return W(a-b, -b)

    def trace(self):
        return (2*self[0]-self[1]) % 256


def product(A, B, d):
    return [sum(A[i]*B[n-i] for i in range(min(len(A), n+1))
                if n-i < len(B)) for n in range(d+1)]


def affine_count_plus_one(h, a, r):
    """Direct count on y²+h(x)y=x^5+a x. Include the unique point at infinity.

    The field arithmetic uses a binary polynomial basis. All roots of h
    occur in F4, so the singularity test below covers every affine root.
    The reciprocal chart has a nonzero v-derivative at its origin.
    """
    q = 2**r
    modulus = {1: 3, 2: 7, 4: 19}[r]

    def mul(x, y):
        out = 0
        while y:
            if y & 1:
                out ^= x
            y >>= 1
            x <<= 1
            if x >= q:
                x ^= modulus
        return out

    def power(x, n):
        out = 1
        for _ in range(n):
            out = mul(out, x)
        return out

    if r == 1:
        require(not a[1], "coefficient outside the prime field")
        c = a[0] % 2
    else:
        w = power(2, (q-1)//3)
        require((mul(w,w) ^ w) == 1, "wrong field polynomial")
        c = (a[0] % 2) ^ mul(w, a[1] % 2)
    total = 1
    for x in range(q):
        hx = dh = 0
        for j, b in enumerate(h):
            hx ^= mul(b, power(x, j))
            if j % 2:
                dh ^= mul(b, power(x, j-1))
        fx, df = power(x, 5) ^ mul(c, x), power(x, 4) ^ c
        for y in range(q):
            if (mul(y,y) ^ mul(hx,y)) == fx:
                if hx == 0 and mul(dh,y) == df:
                    return None
                total += 1
    return total


def curve_polynomial(h, a, f):
    n1 = affine_count_plus_one(h, a, f)
    n2 = affine_count_plus_one(h, a, 2*f)
    if n1 is None or n2 is None:
        return None
    q = 2**f
    c1 = n1-q-1
    c2, rem = divmod(c1*c1+n2-q*q-1, 2)
    require(rem == 0, "nonintegral middle coefficient")
    return [1,c1,c2,q*c1,q*q]


def folded_test(h, a):
    """At (0,0), expand 1/(2y+h) and x/(2y+h) through index 2*2^8."""
    y, u = [W(0)], [W(1)]
    for n in range(1, 512):
        rhs = a if n == 1 else W(int(n == 5))
        y.append(rhs - sum(y[i]*y[n-i] for i in range(1,n))
                 - sum(h[i]*y[n-i] for i in range(1,min(len(h), n+1))))
        u.append(-sum(((h[i] if i < len(h) else 0)+2*y[i])*u[n-i]
                      for i in range(1, n+1)))

    def entry(i, j, n, twist):
        k = 2*n+i//2-j//2
        # In degree <=4 all terms have total k <=8.
        if not 0 <= k <= 8:
            return W(0)
        pos = (i%2+1)*2**k - (j%2+1)
        b = u[pos] if pos >= 0 else W(0)
        return b.sigma() if twist and j < 2 else b

    def det(twist):
        result = [W(0)]*5
        for perm in permutations(range(4)):
            sign = (-1)**sum(i>j for r,i in enumerate(perm) for j in perm[r+1:])
            term = [W(sign)]
            for i,j in enumerate(perm):
                term = product(term, [entry(i,j,n,twist) for n in range(5)], 4)
            result = [x+y for x,y in zip(result,term)]
        return result
    return det(True), det(False)


def check_folding():
    cases = failures = 0
    ranks = set()
    for h in ([1], [1,1], [1,0,1], [1,1,1]):
        for a in (W(0), W(1), W(0,1), W(1,1)):
            L = curve_polynomial(h, a, 2)
            if L is None:
                continue
            D, wrong = folded_test(h, a)
            require(all(z[1] == 0 for z in D), "failed descent to Z/256")
            def passed(E):
                return all(x % (4**n) == 0
                           for n,b in enumerate(product(L,E,4)) for x in b)
            require(passed(D), (h,a,L,D))
            failures += int(not passed(wrong))
            cases += 1
            ranks.add(max(i for i,c in enumerate(L) if c % 2))
            if h == [1] and a == W(0,1):
                require(L == [1,0,0,0,16], "wrong example numerator")
                require([z[0] for z in D] == [1,8,224,128,240], "wrong example")
    require((cases,failures,ranks) == (10,4,{0,1,2}), "folded controls")
    print("Folded determinant:", cases, "good curves, p-ranks", sorted(ranks))
    print("Omitting the twist fails on", failures, "of them")


def check_trace():
    """Curve y²+y=x^5+x over Z2, branch (w,w) over the extension."""
    w = W(0,1)
    L = curve_polynomial([1], W(1), 1)
    require(L == [1,2,4,4,4], "wrong descent numerator")
    y = [w]
    c = W(-1,-2)*pow(3,-1,256)
    require(c*(1+2*w) == W(1), "wrong derivative inverse")
    u = [c]
    for n in range(1,256):
        rhs = W(int(n == 1))
        if n <= 5:
            rhs += comb(5,n) * (W(1),w,w*w)[(5-n)%3]
        y.append(c*(rhs-sum(y[j]*y[n-j] for j in range(1,n))))
        u.append(-2*c*sum(y[j]*u[n-j] for j in range(1,n+1)))

    def det(scale, weights, moving):
        T = [[[],[]],[[],[]]]
        for k in range(8):
            for i, weight in enumerate(weights):
                z = weight.sigma() if moving and k%2 else weight
                n = (i+1)*2**k-1
                z = z * (W(1),w,w*w)[((n+1)*scale)%3]
                T[i][0].append((z*u[n]).trace())
                T[i][1].append((z*(w*u[n]+(u[n-1] if n else 0))).trace())
        out = [x-y for x,y in zip(product(T[0][0],T[1][1],7),
                                   product(T[1][0],T[0][1],7))]
        if not out[0] % 2:
            return None
        return [(x*pow(out[0], -1,128)) % 128 for x in out]

    def passed(E):
        return all(x%2**i == 0 for i,x in enumerate(product(E,L,7)))
    cases = failures = 0
    for r in range(3):
        for a in (W(1), w, w*w):
            for b in (W(1), w, w*w):
                D = det(r,(a,b),True)
                if D is None:
                    continue
                require(passed(D), (r,a,b,D))
                cases += 1
                failures += int(not passed(det(r,(a,b),False)))
                if (r,a,b) == (1,W(1),w*w):
                    require(D == [1,18,4,36,92,96,48,32], "wrong trace example")
                    require(det(r,(a,b),False) == [1,68,44,24,96,32,32,64],
                            "wrong frozen example")
    require((cases,failures) == (12,6), "descent controls")
    print("Closed point:", cases, "trace tests, frozen weights fail on", failures)


def check_cutoffs():
    def part(n, l):
        r = 1
        while n % l == 0:
            n //= l
            r *= l
        return r

    def verify(a, b, first, steps):
        primes = [k for k in range(2,a+1)
                  if all(k % j for j in range(2,isqrt(k)+1))]
        seen = set(range(first,a+1))
        require(2**first > 16*b*b, "insufficient initial range")
        for n,m in steps:
            require(n not in seen, "duplicate step")
            modulus = 1
            for l in primes:
                if n*l in seen:
                    modulus *= l*part(n,l)
                elif n%l == 0 and n//l in seen:
                    modulus *= part(n,l)
            require(modulus%m == 0 and m*m*2**n > 16*b*b, (n,m,modulus))
            seen.add(n)
        require(seen == set(range(1,a+1)), "uncovered index")
        print("Cutoff table verified for", a, "through", b)

    verify(20,21,13,[(10,4),(8,16),(4,40),(2,140),(1,8398),(12,3),
                     (11,11),(7,14),(6,36),(5,30),(3,30),(9,18)])
    verify(22,34,15,[(8,16),(4,40),(1,323),(13,13),(12,3),(11,22),
                     (7,21),(6,36),(3,210),(2,132),(14,14),(10,20),
                     (9,18),(5,30)])


if __name__ == "__main__":
    check_cutoffs()
    check_folding()
    check_trace()
