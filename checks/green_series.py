"""Replay with python3 -B green_series.py and assertions enabled. No external packages.

The input is the displayed list in parameters below. The certificate tests
the polynomial in §10.3 on a unisolvent grid, exact coefficients on stated
ranges, and bounded-degree relations for eleven single-center series.
No finite computation here establishes full algebraic independence.
"""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import comb, isqrt
from hashlib import sha256
from pathlib import Path

assert __debug__
paper = Path(__file__).resolve().parents[1] / "preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30" / "build" / "main.tex"
print("M0044 source SHA256", sha256(paper.read_bytes()).hexdigest())
print("Checker SHA256", sha256(Path(__file__).read_bytes()).hexdigest())

def apery(n):
    return sum((comb(n,j)*comb(n+j,j))**2 for j in range(n+1))

def telescoper(n,j,change=0):
    # After clearing denominators, degrees <=7 in n and <=6 in j.
    m=2*n+1
    def p(k):
        return 4*m*(k*(2*k+1+change)-m*m)
    a=(n-j+1)**2
    b=(n+j)**2
    return (n+1)**3*(n+j+1)**2*b-m*(17*n*n+17*n+5)*a*b+n**3*(n-j)**2*a - p(j)*a*b+p(j-1)*j**4

grid=list(product(range(8,16),range(7)))
assert all(telescoper(n,j)==0 for n,j in grid)
assert any(telescoper(n,j,1)!=0 for n,j in grid)
for n in range(1,81):
    assert (n+1)**3*apery(n+1)+n**3*apery(n-1)==(2*n+1)*(17*n*n+17*n+5)*apery(n)
    assert -4*(2*n+1)*(n*(2*n+1)-(2*n+1)**2)*comb(2*n,n)**2 == (n+1)**3*comb(2*n+2,n+1)**2
print("Apéry polynomial identity on 8 x 7 grid, endpoint and recurrence n=1..80. Perturbed polynomial rejected.")

def b(n):
    return Q(comb(2*n,n),4**n)

def five(n):
    # First geometric power i, second n-i. bw shift r, third n-r.
    return sum(b(i)**2 * 2**(n-i) * comb(i,r)*Q(1,2**r)*b(n-r)
               for i in range(n+1) for r in range(i+1))

def shifted(n,den):
    # [x^j t^(n-j)] E_2(x+t/den)/(1-2x)
    return sum(b(j)*2**(j-i)*b(i+n-j)**2*comb(i+n-j,i)*Q(1,den**(n-j))
               for j in range(n+1) for i in range(j+1))

assert all(five(n)==shifted(n,2) for n in range(17))
assert five(2)!=shifted(2,3)
print("Five-variable diagonal and shifted expansion agree n=0..16. Incorrect shift rejected.")

weights=[(1,1),(1,3),(1,1,1),(1,2,3),(1,1,1,1),(1,1,2,3),(1,1,1,1,1)]
def probability(w,n):
    # Coefficient sum using separation of the last coordinate
    row=[1]+[0]*n
    for v in w:
        row=[sum(comb(j,r)**2*v**(2*r)*row[j-r] for r in range(j+1))
             for j in range(n+1)]
    return Q(row[n],sum(w)**(2*n))

def moment(w,k,J):
    # Direct integral via the one-angle moments, no subset-flip recurrence.
    row=[1]+[0]*k
    for i,v in enumerate(w):
        m=[Q(0) if (r+((J>>i)&1))%2 else b((r+((J>>i)&1))//2) for r in range(k+1)]
        row=[sum(comb(j,r)*v**r*m[r]*row[j-r] for r in range(j+1))
             for j in range(k+1)]
    return Q(row[k],sum(w)**k)

count=0
for w in weights:
    row=[moment(w,0,J) for J in range(1<<len(w))]
    for k in range(1,13):
        new=[]
        for J in range(len(row)):
            left=moment(w,k,J)
            right=Q(k,(k+bin(J).count("1"))*sum(w))*sum(v*row[J^(1<<i)] for i,v in enumerate(w))
            assert left==right
            new.append(left)
            count+=1
        row=new
        if k%2==0:
            assert row[0]==probability(w,k//2)*b(k//2)
    delta=Q(min(w),sum(w))
    signs=list(product([-1,1],repeat=len(w)))
    spectrum={s:Q(sum(x*y for x,y in zip(s,w)),sum(w))**2 for s in signs}
    level=max(x for x in spectrum.values() if x<1)
    assert level==(1-2*delta)**2
    if level>0:
        assert sum(x==level for x in spectrum.values())==2*w.count(min(w))
assert all(probability((1,1),n)*b(n)==b(n)**2 for n in range(31))
assert probability((1,3),1)*b(1)!=b(1)**2
print(count,"subset and moment identities for k=1..12. First interior level and multiplicity checked.")
print("S2 = B2 through n=30. Unequal weights separate at n=1.")

# Modular coefficient generation is independent of the subset recurrences.
# The integer numerators use repeated binomial-square convolution.
def coefficients(p,N):
    assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
    bvals=[comb(2*n,n)*pow(4,-n,p)%p for n in range(N+1)]
    binoms=[[comb(n,j)**2%p for j in range(n+1)] for n in range(N+1)]
    rows={():[1]+[0]*N}
    def weighted(w):
        if w not in rows:
            prev=weighted(w[:-1])
            powers=[pow(w[-1],2*j,p) for j in range(N+1)]
            rows[w]=[sum(v*powers[j]*prev[n-j] for j,v in enumerate(binoms[n]))%p for n in range(N+1)]
        return rows[w]
    def D(w):
        return [v*pow(sum(w),-2*n,p)%p for n,v in enumerate(weighted(w))]
    def S(w):
        return [x*y%p for x,y in zip(bvals,D(w))]
    def B(d):
        return [pow(x,d,p) for x in bvals]
    return {"B2":B(2),"B3":B(3),"B4":B(4),"S3":S((1,1,1)),"S4":S((1,1,1,1)),
            "D2":D((1,1,1)),"D3":D((1,1,1,1)),"A":[apery(n)%p for n in range(N+1)],
            "S13":S((1,3)),"D123":D((1,2,3)),"S123":S((1,2,3))}

for p in (5,7,11,13,17):
    values=coefficients(p,6*p-1)
    for v in values.values():
        assert all(v[j]==v[j//p]*v[j%p]%p for j in range(len(v)))
print("Lucas congruences for all 11 series at p=5,7,11,13,17 through index 6p-1.")

def rank(vectors,p):
    pivots={}
    for v in vectors:
        for j,x in enumerate(v):
            if x==0: continue
            if j not in pivots:
                scale=pow(x,-1,p)
                pivots[j]=[c*scale%p for c in v]
                break
            r=pivots[j]
            for k in range(j,len(v)):
                v[k]=(v[k]-x*r[k])%p
    return len(pivots)

p=1000003
N=270
columns=coefficients(p,N)
print("Finite rank list",",".join(columns))
def matrix(extra_duplicate=False):
    base=[[1]+[0]*N,*columns.values()]
    if extra_duplicate:
        base.append(columns["B2"])
    for a,c in combinations_with_replacement(base,2):
        row=[sum(a[j]*c[n-j] for j in range(n+1))%p for n in range(N+1)]
        for shift in range(3):
            yield [0]*shift+row[:N+1-shift]
expected=3*comb(len(columns)+2,2)
assert rank(matrix(),p)==expected==234
assert rank(matrix(True),p)==234 < 3*comb(len(columns)+3,2)
print("Rank 234/234 modulo 1000003 on n=0..270. Duplicate control 234/273.")
print("No relation of total function degree <=2 with polynomial coefficient degrees <=2 over C for this eleven-series list at zero.")
