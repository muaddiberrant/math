"""Exact small character sums for When a Schur functor detects Kimura finiteness."""
from functools import cache
from itertools import permutations
from math import factorial, prod
from fractions import Fraction as F


@cache
def shapes(n, cap):
    if not n:
        return ((),)
    return tuple((i,)+rest for i in range(1, min(n, cap)+1)
                 for rest in shapes(n-i, i))


def cycles(p):
    unused = set(range(len(p)))
    sizes = []
    while unused:
        i = min(unused)
        k = 0
        while i in unused:
            unused.remove(i)
            k += 1
            i = p[i]
        sizes.append(k)
    return tuple(sizes)


@cache
def char(shape, lengths):
    # Frobenius coefficient of the Vandermonde times a product of power sums.
    # Conjugating long partitions reduces the number of variables.
    m = len(shape)
    if m > shape[0]:
        dual = tuple(sum(x >= j for x in shape) for j in range(1,shape[0]+1))
        return (-1)**(sum(lengths)-len(lengths))*char(dual,lengths)
    exps = tuple(k+m-1-i for i,k in enumerate(shape))

    @cache
    def visit(rem, labels):
        if not labels:
            if sorted(rem) != list(range(m)):
                return 0
            return (-1)**sum(rem[i]<rem[j] for i in range(m) for j in range(i+1,m))
        L = labels[0]
        return sum(visit(rem[:i]+(t-L,)+rem[i+1:], labels[1:])
                   for i,t in enumerate(rem) if t >= L)
    return visit(exps, lengths)


def trace_poly(p,q,z):
    a,b = 1+z,z-1
    shape = (q+1,)*(p+1)
    n = sum(shape)
    coeff = [0]*(n+1)
    for pi in permutations(range(n)):
        c = cycles(pi)
        coeff[c[0]] += char(shape,tuple(sorted(c)))*prod(
            p*a**j-q*b**j for j in c[1:])
    expected = [0,1]
    for root in [a]*p+[b]*q:
        expected = [-root*x+y for x,y in zip(expected+[0],[0]+expected)]
    expected.extend([0]*(len(coeff)-len(expected)))
    assert coeff[1] and expected[1]
    assert all(x*expected[1] == y*coeff[1] for x,y in zip(coeff,expected))


def ranks(n,p,q):
    # Supertrace after applying the parity involution equals ordinary rank.
    totals = {}
    for pi in permutations(range(n)):
        c = tuple(sorted(cycles(pi)))
        totals[c] = totals.get(c,0) + prod(p-(-1)**j*q for j in c)
    answer = {}
    for shape in shapes(n,n):
        f = char(shape,(1,)*n)
        rank = F(f*sum(v*char(shape,c) for c,v in totals.items()),factorial(n))
        assert rank.denominator == 1 and rank >= 0
        assert (rank>0) == (len(shape)<=p or shape[p]<=q)
        answer[shape] = rank
    assert sum(answer.values()) == (p+q)**n
    return answer

def superdim(shape,d):
    # Hook-content formula for one copy, times the Specht dimension.
    f=char(shape,(1,)*sum(shape))
    return F(f*f*prod(d+j-i for i,k in enumerate(shape) for j in range(k)),
             factorial(sum(shape)))


if __name__ == '__main__':
    traces = 0
    for p in range(8):
        for q in range(8):
            if (p+1)*(q+1) <= 8:
                for z in (0,2):
                    trace_poly(p,q,z)
                    traces += 1
    print('Rectangular trace polynomials:', traces)
    total = strict = 0
    for n in range(1,8):
        for p in range(4):
            for q in range(4):
                base, larger = ranks(n,p,q), ranks(n,p+1,q+1)
                for shape,x in base.items():
                    diff = superdim(shape,p-q)
                    assert (x+diff)%2 == 0 and abs(diff)<=x
                    total += 1
                    if x:
                        # Superdimension is unchanged, so both parities grow.
                        assert larger[shape] > x
                        strict += 1
    print('Hook range checks:',total)
    print('Strict increases:',strict)
