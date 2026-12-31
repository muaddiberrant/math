"""Finite controls for the rank and tensor estimates. Python 3.11+."""
from itertools import product
from math import gcd, comb
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5)+1))


def direct(g, p):
    """Multiply out the trinomial-free hyperelliptic equation modulo p."""
    pol = {0:1}
    for _ in range((p-1)//2):
        nxt = Counter()
        for i,c in pol.items():
            nxt[i + 2*g+1] += c
            nxt[i + 1] -= c
        pol = {k:v % p for k,v in nxt.items() if v % p}
    return {(i,j) for i in range(1,g+1) for j in range(1,g+1)
            if pol.get(i*p-j,0)}


def expected(g,k):
    return {(i,j) for i in range(1,g+1) for j in range(1,g+1)
            if ((2*i-1)*k-2*j+1) % (4*g) == 0}


samples = pairs = 0
for g in range(1,17):
    for k in range(1,4*g):
        if gcd(k,4*g) != 1:
            continue
        pos,neg = expected(g,k), expected(g,-k)
        assert len({i for i,j in pos}) == len({j for i,j in pos}) == len(pos)
        counts = Counter(j for i,j in list(pos)+list(neg))
        assert counts == Counter(range(1,g+1))
        pairs += 1
    for p in range(4*g+1,182):
        if prime(p):
            assert direct(g,p) == expected(g,p)
            samples += 1
print("Unit labels tested with their negatives:", pairs)
print("Cartier matrices by direct expansion:", samples)

def jets(g,t):
    if g==1:
        for j in range(t+1):
            yield (j,)
    else:
        for j in range(t+1):
            for w in jets(g-1,t-j):
                yield (j,)+w


def valuation(j,p):
    n=0
    while j:
        j //= p
        n += j
    return n


bounds=0
for g,t in product(range(1,6),range(1,13)):
    words=list(jets(g,t))
    M=comb(g+t,g)
    S=g*comb(g+t,g+1)
    assert len(words)==M
    assert all(sum(a[i] for a in words)*g==S for i in range(g))
    for p in (2,3,5,7,11,13):
        factorial=sum(valuation(j,p) for a in words for j in a)
        for rho in range(g+1):
            saving=sum(j//p for a in words for j in a[:g-rho])
            # Multiply the upper bound in the finite-place estimate by gp(p-1).
            assert g*p*(p-1)*(factorial-saving)<=rho*p*S+g*S+g*g*p*(p-1)*M
            bounds+=1
print("Full-jet finite-place inequalities:",bounds)
