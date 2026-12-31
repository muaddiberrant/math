"""Small exact controls. No general theorem is certified by these finite computations."""
from fractions import Fraction as F
from math import factorial
if not __debug__:
    raise RuntimeError("Enable assertions.")

def matrix(rows):
    return tuple(tuple(F(z) for z in row) for row in rows)
def eye(v):
    return matrix([[a if i==j else 0 for j in range(len(v))] for i,a in enumerate(v)])
def lin(terms):
    terms=list(terms)
    n=len(terms[0][1])
    return matrix([[sum(c*m[i][j] for c,m in terms) for j in range(n)] for i in range(n)])
def mul(m,n):
    return matrix([[sum(x*y for x,y in zip(row,col)) for col in zip(*n)] for row in m])
def symmetric_square(m):
    (a,b),(c,d)=m
    return matrix([[2*a,2*b,0],[c,a+d,b],[0,2*c,2*d]])
def horizontal(q,A,ini,N,adjoint=False):
    # Solve q U'=A U or q U'=A U-U A.
    out=[ini]
    for n in range(1,N+1):
        terms=[]
        for i in range(min(len(A),n)):
            v=out[n-1-i]
            terms.append((1,mul(A[i],v)))
            if adjoint:terms.append((-1,mul(v,A[i])))
        terms.extend((-(n-j)*q[j],out[n-j]) for j in range(1,min(len(q),n)))
        out.append(lin([(F(1,n*q[0]),lin(terms))]))
    return out
def numerators(q,A,N):
    # H recurrence in polynomial coefficient lists in z, independent from horizontal().
    dim=len(A[0])
    pol=[eye([1]*dim)]
    terms=[pol[0]]
    for n in range(N):
        M=[[] for j in range(len(pol)+max(len(A)-1,len(q)-2))]
        for j,Y in enumerate(pol):
            for i,B in enumerate(A):
                M[i+j].append((1,mul(Y,B)))
            for i,c in enumerate(q):
                if i+j:M[i+j-1].append(((j-n*i)*c,Y))
        pol=[lin(t) for t in M]
        terms.append(pol[0])
    return terms
def bad(series,p):
    return next((j for j,M in enumerate(series) if any(x.denominator%p==0 for row in M for x in row)),None)
def pole_exponent(m,p):
    k=0
    while any(x.denominator % p**(k+1)==0 for r in m for x in r):
        k+=1
    return k
primes=(5,7,11,13,17,19,23,29,31)
# Legendre equation at lambda=2+z. First order basis y,y'.
q=(-8,-12,-4)
A=[matrix([[0,q[j]],[int(j==0),[12,8,0][j]]]) for j in range(3)]
B=list(map(symmetric_square,A))
y=horizontal(q,A,eye([1,1]),3*max(primes))
H=numerators(q,A,3*max(primes))
for i,m in enumerate(y):
    assert H[i]==lin([(q[0]**i*factorial(i),m)])
print('Legendre at 2. Direct series and polynomial numerator recurrence agree in orders 0..93.')
for rep,v in [(A,[0,1]),(B,[0,0,1])]:
    endo=horizontal(q,rep,eye(v),max(primes),True)
    scalar=horizontal(q,rep,eye([1]*len(v)),max(primes),True)
    for p in primes:
        assert bad(endo,p)==p and pole_exponent(endo[p],p)==1
        assert bad(scalar,p) is None
    print('Endomorphism',v,'first denominator at p for all nine primes. Identity has integral coefficients through order 31.')
# Test the sparse multiples j=1,2,3,4 against all intermediate coefficients of exp(z^m).
for m in (1,2,3,4):
    for p in primes:
        vals=[F(1,factorial(i//m)) if i%m==0 else F(0) for i in range(4*p+1)]
        assert next(i for i,x in enumerate(vals) if x.denominator%p==0)==m*p
        for j in range(1,5):
            tests=all((factorial(k*p)*vals[k*p])%p**k==0 for k in range(1,j+1))
            assert tests==all(x.denominator%p for x in vals[:j*p+1])
print('Exponential controls m=1..4. Sparse and complete tests agree for 144 prefixes.')
print('Primes',primes)
