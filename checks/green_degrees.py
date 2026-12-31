"""Exact finite degree checks at a common center in Section 11.

For three lists of three series, build truncations at primes specified below
and count the joint field degree and degree of the sum. No symbolic packages.
The independent test for index is enumeration at small primes.
"""
from math import comb, factorial, gcd, isqrt
from itertools import product, combinations
from hashlib import sha256
from pathlib import Path

assert __debug__
paper = Path(__file__).resolve().parents[1] / "preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30" / "build" / "main.tex"
print("M0044 source SHA256", sha256(paper.read_bytes()).hexdigest())
print("Checker SHA256", sha256(Path(__file__).read_bytes()).hexdigest())

def trim(a):
    while a and a[-1]==0: a.pop()
    return a

def norm(a):
    if not a: return []
    return [(k*pow(a[-1],-1,p))%p for k in a]

def divide(a,b):
    assert b
    r=a.copy()
    q=[0]*max(0,len(a)+1-len(b))
    u=pow(b[-1],-1,p)
    while len(r)>=len(b):
        j=len(r)-len(b)
        q[j]=c=r[-1]*u%p
        for i,x in enumerate(b): r[i+j]=(r[i+j]-c*x)%p
        trim(r)
    return trim(q),r

def exact(a,b):
    q,r=divide(a,b)
    assert not r
    return q

def common(a,b):
    while b:
        a,b=b,divide(a,b)[1]
    return norm(a)

def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def support_rows(polys):
    # Aggregate all distinct geometric roots by their joint multiplicities.
    union=[1]
    for a in polys:
        assert a[0]==1 and len(a)<=p
        derivative=trim([i*a[i]%p for i in range(1,len(a))])
        radical=norm(exact(a,common(a,derivative)))
        union=multiply(union,exact(radical,common(union,radical)))
    entries=[((),union)] if len(union)>1 else []
    for a in polys:
        next_entries=[]
        for indices,block in entries:
            rem=norm(a)
            k=0
            while len(block)>1:
                divisor=common(rem,block)
                equal=exact(block,divisor)
                if len(equal)>1: next_entries.append((indices+(k,),equal))
                rem=exact(rem,divisor)
                block=divisor
                k+=1
        entries=next_entries
    for i,a in enumerate(polys):
        result=[1]
        for indices,block in entries:
            for _ in range(indices[i]):
                result=multiply(result,block)
        assert norm(a)==result
    return [v for v,block in entries]

def det(rows):
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def audit(polys,enum=False):
    rows=support_rows(polys)
    m=p-1
    # Annihilator size equals index of the lattice of rows plus m I.
    index=gcd(*(abs(det(trip)) for trip in combinations(
        rows+[(m,0,0),(0,m,0),(0,0,m)],3)))
    if enum:
        explicit=sum(all((a*x+b*y+c*z)%m==0 for x,y,z in rows)
                     for a,b,c in product(range(m),repeat=3))
        assert index==explicit
    assert m**3%index==0
    assert len({tuple(r[i]%m for r in rows) for i in range(3)})==len({tuple(a) for a in polys})
    # Equal characters here mean equal A_i by degree and constant term.
    # A repeated term has multiplicity at most 3 < p. The sum still
    # generates by linear independence of its distinct eigencharacters.
    return m**3//index,index,rows

def H(r,n):
    return factorial(r*n)//(factorial(n)**r)

def series(key,n):
    if key.startswith("H"): return H(int(key[1:]),n)
    if key=="A":
        return sum((comb(n,k)*comb(n+k,k))**2 for k in range(n+1))
    b=comb(2*n,n)*pow(4,-n,p)%p
    if key=="B2": return b*b
    if key=="B3": return b**3
    P3=sum(comb(n,j)**2*comb(2*j,j) for j in range(n+1))*pow(9,-n,p)%p
    if key=="D2": return P3
    if key=="S3": return b*P3
    raise ValueError(key)

lists=[("B2","B3","A"),("D2","S3","B2"),("H6","H7","H8")]
print("Each cell gives field and sum degree, then index in (p-1)^3.")
print("p",*lists)
for p in [11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]:
    assert all(p%d for d in range(2,isqrt(p)+1))
    def trunc(key):
        return trim([series(key,n)%p for n in range(p)])
    values=[]
    for group in lists:
        polys=list(map(trunc,group))
        degree,index,rows=audit(polys,enum=(p<=19))
        values.append((degree,index))
        if p>=71:
            assert index < p-1
    assert audit(list(map(trunc,["B2"]*3)))[0]==p-1
    assert audit([[1],[1],[1]])[0]==1
    print(p,*values)
print("Repeated B2 and all-constant controls verified. Character counts cross-checked by enumeration at p=11,13,17,19.")
