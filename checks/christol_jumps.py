"""Exact finite checks for M0069 §§9–10. Run python3 -B christol_jumps.py.

Use all disjoint multisets in the stated grids, then compute actual
valuations from the ratios of consecutive coefficients. No packages.
"""
from collections import Counter
from math import gcd, isqrt
from itertools import combinations_with_replacement as multisets


if not __debug__:
    raise RuntimeError("Enable assertions.")


def walk(A, B, D, u):
    """Entries are integer numerators over D."""
    events = [(u * x % D or D, sign)
              for row, sign in [(A, 1), (B, -1)] for x in row]
    heights = [0]
    for _, sign in sorted(events):
        heights.append(heights[-1] + sign)
    return -min(heights)


def levels(A, B, D, u):
    # Fedorov, using opposite residues and indexing from 1.
    first = [-u * b % D for b in B]
    second = sorted(-u * a % D for a in A)
    return [sum(x < y for x in first) - j for j, y in enumerate(second, 1)]


def grids():
    pairs = branches = units = 0
    for D in range(2, 9):
        U = [u for u in range(1, D) if gcd(u, D) == 1]
        for n in range(1, 5):
            for A in multisets(range(D), n):
                for B in multisets([i for i in range(D) if i not in A], n):
                    pairs += 1
                    top = max(Counter(B).values()) - 1
                    widths = {}
                    for u in U:
                        p = levels(A, B, D, u)
                        widths[u] = max(p) - min(p)
                    assert min(widths.values()) >= top
                    for b, h in Counter(B).items():
                        branches += 1
                        ax = [(a-b) % D or D for a in A]
                        bx = [(a-b) % D or D for a in B]
                        defects = {u: walk(ax,bx,D,u) for u in U}
                        for u in U:
                            units += 1
                            assert widths[u] == h-1 + defects[u] + defects[-u % D]
                        assert sum(widths.values())-len(U)*(h-1) == 2*sum(defects.values())
                        assert (not any(defects.values())) == (
                            h-1 == top and max(widths.values()) == top)
    print("Grid counts (pairs, classes, conjugate tests):", pairs, branches, units)


def vp(x, p):
    assert x != 0
    amount = 0
    while x % p == 0:
        x //= p
        amount += 1
    return amount


def valuations(A, B, D, prime, count):
    # Equal lengths cancel the common scaling denominator.
    value = 0
    yield value
    for m in range(count-1):
        value += sum(vp(D*m+a, prime) for a in A)
        value -= sum(vp(D*m+b, prime) for b in B)
        yield value


def digit_tests():
    # Repeated and shifted parameters, and a defect delayed until digit four.
    cases = [
        ((-1,2,5,5), (1,4,3,6), 3, 37, 3),
        ((2,3), (1,5), 5, 13, 4),
        ((2,3), (1,5), 5, 53, 3),
        ((2,2,2,2), (1,1,1,3), 3, 29, 3),
        ((1,1,1), (2,4,4), 4, 37, 3)
    ]
    for A,B,D,p,s in cases:
        data = list(valuations(A,B,D,p,p**s))
        loss = 0
        jumps = []
        for j in range(1,s+1):
            jumps.append(walk(A,B,D,pow(p,-j,D)))
            loss += jumps[-1]
            assert loss == -min(data[:p**j])
        if p == 13:
            assert jumps == [0,0,0,1] and data.index(-loss) == 5746
        print("Prime, jumps and first maximizing index:", p,jumps,data.index(-loss))


def rank_four():
    A,B,D = (12,16,18,19), (25,25,25,15), 15
    ua = (2,6,8,9)
    ub = (5,15,15,15)
    U = [1,2,4,7,8,11,13,14]
    spectra = {}
    for k in U:
        assert walk(ua,ub,D,k) == 0
        assert walk(A,B,D,k) == (0 if k % 3 == 1 else 2)
        p = levels(ua,ub,D,k)
        sig = tuple(sorted(k*a % D for a in ua)), tuple(sorted(k*b % D for b in ub))
        spectra[sig] = tuple(p.count(i) for i in range(min(p), max(p)+1))
    assert Counter(spectra.values()) == {(1,1,2):2, (2,1,1):2}
    assert sum(h[0] for h in spectra.values()) == 6
    print("Distinct spectra and level counts:", spectra)
    for q in (7,8,11,13,16,17,19):
        xs = sorted((-a*pow(D,-1,q)) % q for a in A)
        y = (-25*pow(D,-1,q)) % q
        assert (xs[2] <= y < xs[3]) if q%3 == 1 else (xs[0] <= y < xs[1])
    primes = [p for p in range(2,102) if all(p % k for k in range(2,isqrt(p)+1))]
    for p in primes:
        count = 65537 if p in (2,11) else 4097
        current = expect = 0
        for n,v in enumerate(valuations(A,B,D,p,count)):
            current = max(current, -v)
            if n and p == 5:
                expect += 4 + vp(n,p) + 3*vp(3*n+2,p)
            elif n and p%3 == 2:
                t=3*n+2
                if t==p**vp(t,p) and vp(t,p)%2 == 1:
                    expect += 2
            assert current == expect, (p,n,current,expect)
        if p in (2,3,5,7,11,13,17):
            print("Prime, last index and maximum:",p,count-1,current)
    print("All prefixes checked at",len(primes),"primes through 101.")


def all_primes(N):
    # A different test using integer factorizations of the successive ratios.
    # At index m those have numerators 15m-3, 15m+1, 15m+3, 15m+4
    # and denominator 15m (15m+10)^3. Check every increase simultaneously.
    M = 15*N+10
    smallest = list(range(M+1))
    for d in range(2,isqrt(M)+1):
        if smallest[d]==d:
            for k in range(d*d,M+1,d):
                if smallest[k]==k:
                    smallest[k]=d

    vals,loss=Counter(),Counter()
    hits=0
    def charge(x,mult):
        while x>1:
            q=smallest[x]
            vals[q]+=mult
            x//=q
    for m in range(1,N+1):
        for offset in (-3,1,3,4):
            charge(15*m+offset,1)
        charge(15*m,-1)
        charge(15*m+10,-3)
        # Every new loss must divide the denominator of this one ratio.
        candidates={5}
        for f in (15*m,15*m+10):
            while f>1:
                candidates.add(smallest[f])
                f//=smallest[f]
        for q in candidates:
            excess=max(0,-vals[q]-loss[q])
            if q==5:
                expected=4+vp(m,5)+3*vp(3*m+2,5)
            elif q%3==2 and (3*m+2)%q==0:
                h=vp(3*m+2,q)
                expected=2 if h%2 and q**h==3*m+2 else 0
            else:
                expected=0
            assert excess==expected,(m,q,excess,expected)
            loss[q]+=excess
            hits+=int(excess>0)
    assert N==100000 and hits==113041
    print("All-prime record increases through",N,":",hits)


def boundary_controls():
    # Small primes need not have the periodic pattern from the first step.
    v=list(valuations((1,1),(6,2),2,3,9))
    assert [-min(v[:3**s]) for s in range(3)]==[0,1,1]
    # Cancelling matched residues misses the primitive of 1/(1-t).
    for p in (3,5,7,11):
        v=list(valuations((1,1),(1,2),1,p,p))
        assert v==[0]*(p-1)+[-1]
    print("Small-prime and nonsplit controls passed.")



grids()
digit_tests()
rank_four()
all_primes(100000)
boundary_controls()
