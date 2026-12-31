"""Independent exact checks on tensor words, without tableau or Jordan algorithms.
Run with python3 -B unitary_schur.py. These are synthetic lattice checks only.
"""
if not __debug__:
    raise RuntimeError("Run this check with Python assertions enabled.")

from collections import Counter
from functools import reduce
from itertools import permutations, product
from math import gcd
from random import Random

def combine(x, a, y, b):
    d = {w: a * t for w, t in x.items()}
    for w, t in y.items():
        d[w] = d.get(w, 0) + b * t
    return {w: t for w, t in d.items() if t}

def primitive(x):
    g = reduce(gcd, x.values(), 0) if x else 1
    return {w: t // g for w, t in x.items()}

def reduce_against(v, pivots, trace=None):
    while v and (k := min(v)) in pivots:
        r, pre = pivots[k]
        a, b = r[k], -v[k]
        v = combine(v, a, r, b)
        if trace is not None:
            trace = combine(trace, a, pre, b)
    return v, trace

def basis(vectors):
    pivots = {}
    for v in vectors:
        v, _ = reduce_against(v, pivots)
        if v:
            pivots[min(v)] = (primitive(v), None)
    return pivots

def young(word, rows):
    groups = []
    offset = 0
    for lam in rows:
        row = []
        for n in lam:
            row.append(list(range(offset, offset+n)))
            offset += n
        col = [[r[j] for r in row if j < len(r)] for j in range(lam[0])]
        groups.extend((g, False) for g in row if len(g)>1)
        groups.extend((g, True) for g in col if len(g)>1)
    result = {word: 1}
    for positions, alt in groups:
        values = Counter()
        for perm in permutations(positions):
            inv = sum(i>j for a, i in enumerate(perm) for j in perm[a+1:])
            for w, t in result.items():
                new = list(w)
                for dest, src in zip(positions, perm):
                    new[dest] = w[src]
                values[tuple(new)] += t * (-1 if alt and inv%2 else 1)
        result = {w: t for w, t in values.items() if t}
    return result

def lowering(x, slots):
    out = Counter()
    for w, t in x.items():
        for j, (m, c) in enumerate(slots):
            if w[j] >= m-c:
                out[w[:j] + (w[j]-m+c,) + w[j+1:]] += t
    return {w: t for w, t in out.items() if t}

def mat(m, entry):
    return [[int(entry(i,j)) for j in range(m)] for i in range(m)]

def tr(A):
    return [list(t) for t in zip(*A)]

def scale(a, A):
    return [[a*t for t in row] for row in A]

def mul(A, B):
    return [[sum(t*u for t,u in zip(row,col)) for col in zip(*B)] for row in A]

def inverse_step(m, c, p, rng):
    # Pairing is [[0,G],[-G^t,0]], and both residues have N_{i,m-c+i}=1.
    G = mat(m, lambda i,j: (i<c and j==m-c+i) - (j<c and i==m-c+j)
            + (c<=i<m-c and i==j))
    N = mat(m, lambda i,j: i<c and j==m-c+i)
    I = mat(m, lambda i,j: i==j)
    U = mat(m, lambda i,j: (rng.randint(-2,2) if i<j else int(i==j)))
    for i in range(c):
        for j in range(c):
            U[m-c+i][m-c+j] = U[i][j]
    inv = mat(m, lambda i,j: i==j)
    for i in reversed(range(m)):
        for j in range(i+1,m):
            inv[i][j] = -sum(U[i][k]*inv[k][j] for k in range(i+1,j+1))
    F = mul(mat(m,lambda i,j: (i==j)*(p if i>=m-c else 1)), U)
    B = mul(inv,mat(m,lambda i,j: (i==j)*(1 if i>=m-c else p)))
    partner = scale(-1,mul(mul(G,tr(B)),G))
    otherB = scale(-1,mul(mul(tr(G),tr(F)),tr(G)))
    assert mul(mul(tr(F),tr(G)),partner) == scale(-p,G)
    for A,C in [(F,B),(partner,otherB)]:
        assert mul(N,A)==scale(p,mul(A,N))
        assert mul(A,C)==scale(p,I)
    return B,otherB  # p times each inverse

def apply_slot(x, slot, A):
    out = Counter()
    for w, t in x.items():
        for i, row in enumerate(A):
            if row[w[slot]]:
                out[w[:slot]+(i,)+w[slot+1:]] += t * row[w[slot]]
    return {w: t for w, t in out.items() if t}

def valuation(x,p):
    t = reduce(gcd,x.values(),0)
    assert t>0
    n=0
    while t%p==0:
        t//=p
        n+=1
    return n

def run_case(factors):
    slots=[(m,c) for m,c,lam,_ in factors for _ in range(sum(lam))]
    words=product(*(range(m) for m,_ in slots))
    rows=[lam for _,_,lam,_ in factors]
    start = basis(young(w,rows) for w in words)
    chain=[start]
    while True:
        next_space = basis(lowering(v,slots) for v,_ in chain[-1].values())
        if not next_space: break
        chain.append(next_space)
    n=len(chain)-1
    assert n==sum(sum((lam+(0,)*m)[i]-(lam+(0,)*m)[m-1-i] for i in range(c))
                  for m,c,lam,_ in factors)
    kernel=[]
    pivots={}
    for v,_ in start.values():
        y,x=reduce_against(lowering(v,slots),pivots,v)
        if y:
            pivots[min(y)]=(y,x)
        else:
            assert x and not lowering(x,slots)
            kernel.append(primitive(x))
    def depth(x):
        return max(k for k,S in enumerate(chain) if not reduce_against(x,S)[0])
    histogram=Counter(map(depth,kernel))
    checks=0
    for p in (47,59):
        rng=Random(p)
        matrices=[inverse_step(m,c,p,rng) for m,c,_,_ in factors]
        samples=kernel+[
            primitive(reduce(lambda v,u: combine(v,1,u,rng.choice([-2,-1,1,2])),kernel,{}))
            for _ in range(2)]
        for x in samples:
            k=depth(x)
            y=x
            normal=0
            support={w:0 for w in x}
            for step in range(1,5):
                j=0
                for (m,c,lam,target),arrows in zip(factors,matrices):
                    eps=(target+step)%2
                    d=sum(lam)
                    cutoff=c if eps else m-c
                    b=sum(lam[cutoff:])
                    normal+=d-b
                    for w in support:
                        support[w]+=sum(a>=cutoff for a in w[j:j+d])-b
                    for idx in range(j,j+d):
                        y=apply_slot(y,idx,arrows[eps])
                    j+=d
                assert y and not lowering(y,slots)
                actual=normal-valuation(y,p)
                assert actual==max(support.values())
                if step%2==0:
                    assert actual==(step//2)*(n-k)
                checks+=1
    print(f'{factors} ranks={[len(S) for S in chain]} depth_basis={dict(sorted(histogram.items()))} inverse_checks={checks}')
    return checks

if __name__=='__main__':
    cases=[
        [(6,2,(1,1,1),0)],
        [(6,2,(1,1,1),1)],
        [(4,1,(2,1),1)],
        [(4,2,(2,2),0)],
        [(2,1,(1,1),1)],
        [(2,1,(3,),0)],
        [(3,1,(1,),1),(4,1,(1,1),0)],
        [(4,1,(1,1),1),(3,1,(1,),0)],
    ]
    print('Total inverse checks',sum(run_case(case) for case in cases))
