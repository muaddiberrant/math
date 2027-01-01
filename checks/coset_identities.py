"""Exact finite controls. Run with python3 -B coset_identities.py."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod

def factors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            a = 0
            while n % d == 0:
                n //= d
                a += 1
            yield d, a
        d += 1
    if n > 1:
        yield n, 1

def kernel(n):
    return prod((Q(-1,p**(2*a-1)) for p,a in factors(n)),start=Q(1))

def matrix(n):
    return [[kernel(n//gcd(n,i-j)) for j in range(n)] for i in range(n)]

def integral(u):
    # On [0,u] and [u,1], integrate 12(t-1/2)(t-b) directly.
    def piece(a,b,z):
        return (4*z**3 - 6*(a+b)*z**2 + 12*a*b*z)
    a = Q(1,2)
    return piece(a,u-a,u) + piece(a,u+a,Q(1)) - piece(a,u+a,u)

def average(n):
    vals = [integral(Q(a,n)) for a in range(n) if gcd(a,n)==1]
    return sum(vals)/len(vals)

def kernel_tests():
    for n in range(1,97):
        assert kernel(n)==average(n)
    for n in range(1,37):
        raw = matrix(n)
        components = [(p**a,matrix(p**a)) for p,a in factors(n)]
        for i,j in product(range(n),repeat=2):
            assert raw[i][j] == prod(g[i%d][j%d] for d,g in components)
    assert average(4) != Q(-1,2)
    print("PASS 96 exact sawtooth averages, full matrices through 36, rejected modified K(1/4)")

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def outer(A,v,c=Q(1)):
    for i,u in enumerate(v):
        if u:
            for j,w in enumerate(v):
                if w:
                    A[i][j] += c*u*w

def zero(n):
    return [[Q(0)]*n for _ in range(n)]

def tree_test(p,a):
    n = p**a
    gram = matrix(n)
    # Nodes (d,t) represent leaves i congruent to t modulo p**d.
    ground=(-1,0)
    root=(0,0)
    edges=[(d,t) for d in range(a+1) for t in range(p**d)]
    internal=[b for b in edges if b[0]<a]
    parent={b:(b[0]-1,b[1] % (p**(b[0]-1))) if b!=root else ground for b in edges}
    children=defaultdict(list)
    graph=defaultdict(list)
    mu={ground:(Q(0),)*n}
    D=zero(n)
    for b in edges:
        h=parent[b]
        children[h].append(b)
        graph[b].append(h)
        graph[h].append(b)
        m=p**b[0]
        mu[b]=tuple(Q(m,n) if i % m == b[1] else Q(0) for i in range(n))
        outer(D,sub(mu[b],mu[h]),Q(1) if b==root else Q(p+1,p))
    assert gram==D
    choices=p**len(internal)
    avg=zero(n)
    for inds in product(range(p),repeat=len(internal)):
        selected=dict(zip(internal,inds))
        Y={b:mu[b] for b in edges if b not in selected}
        Y[ground]=mu[ground]
        for b in reversed(internal):
            Y[b]=Y[children[b][selected[b]]]
        for b in edges:
            outer(avg,sub(Y[b],Y[parent[b]]),Q(1,choices))
    for i,j in product(range(n),repeat=2):
        assert avg[i][j] == 2*gram[i][j]-Q(i==j,n)
    def expectation(node,step):
        next_nodes=[v for v in graph[node] if v!=step]
        if not next_nodes:
            return mu[node]
        paths=[expectation(v,node) for v in next_nodes]
        return tuple(sum(vals)/len(paths) for vals in zip(*paths))
    for b in edges:
        u=parent[b]
        paths=sub(expectation(b,u),expectation(u,b))
        projected=tuple(sum(gram[i][j] for i in range(n) if mu[b][i]) for j in range(n))
        assert paths==projected
        assert sub(expectation(u,b),expectation(b,u))!=projected
    print("PASS p=%d depth=%d, %d assignments, %d projections and reversed-edge rejections"%(p,a,choices,len(edges)))

def minimum_tests():
    num=0
    for n in range(1,10):
        A=matrix(n)
        scale=n*n
        G=[[int(scale*x) for x in row] for row in A]
        assert all(scale*A[i][j]==G[i][j] for i,j in product(range(n),repeat=2))
        for x in product((-1,0,1),repeat=n):
            if any(x):
                num+=1
                val=sum(v*w*G[i][j] for i,v in enumerate(x) for j,w in enumerate(x))
                assert val>=scale
    print("PASS ternary nonzero vectors through order 9:",num)

def poch(a,n):
    return prod((a+j for j in range(n)),start=Q(1))
def coeff(A,B,n):
    return prod(poch(a,n) for a in A)/prod(poch(b,n) for b in B)

def shifts():
    A=(Q(1,2),Q(1,3),Q(-5,6),Q(9,7),Q(1,9))
    B=(Q(1),Q(3),Q(1),Q(-1,7),Q(5,9))
    assert all((a-b).denominator>1 for a in A for b in B)
    orig=[coeff(A,B,n) for n in range(33)]
    for d in range(1,5):
        for j in range(d):
            expanded=lambda X:tuple((a+j+k)/d for a in X for k in range(d))
            assert all(coeff(expanded(A),expanded(B),n)==orig[d*n+j]/orig[j] for n in range(8))
    aa=lambda z:prod(a+z for a in A)
    bb=lambda z:prod(b+z-1 for b in B)
    for i,a in enumerate(A):
        G=[coeff(A[:i]+(a+1,)+A[i+1:],B,n) for n in range(8)]
        for n,g in enumerate(G):
            assert g==(n+a)/a*orig[n]
            B1=(bb(n)-bb(-a))/(n+a)
            prev=G[n-1]*prod(n-1+c for j,c in enumerate(A) if j!=i) if n else Q(0)
            assert orig[n]== -a*(B1*g-prev)/bb(-a)
    for i,b in enumerate(B):
        if b==1:
            continue
        G=[coeff(A,B[:i]+(b-1,)+B[i+1:],n) for n in range(9)]
        for n,g in enumerate(G[:8]):
            assert g==(n+b-1)/(b-1)*orig[n]
            A1=(aa(n)-aa(1-b))/(n+b-1)
            nxt=G[n+1]*prod(n+c for j,c in enumerate(B) if j!=i)
            assert orig[n]==(b-1)*(nxt-A1*g)/aa(1-b)
    assert coeff(A,B[:1]+(Q(4),)+B[2:],1)!=orig[1]
    print("PASS 80 section coefficients, 64 reversible shifts, rejected modified lower parameter")

if __name__=="__main__":
    kernel_tests()
    for p,d in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1)):
        tree_test(p,d)
    minimum_tests()
    shifts()
