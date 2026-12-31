"""Finite controls for the one-column note, using only Python integers.
Caveats: specialization at u=2 is not a generic computation in F_p(u).
The p-dependent matrices are local controls only, not fixed global examples.
"""
from math import factorial, gcd
from itertools import product
if not __debug__:
    raise RuntimeError('Run with assertions enabled')
primes=(5,7,11,13,17,19,23,29,31)

def valuation(a,p):
    if a==0:return 10**6
    e=0
    while a%p==0:a//=p;e+=1
    return e

def mv(A,v):
    return [sum(t*a for t,a in zip(row,v)) for row in A]

def gauss(A,p):
    X=[[x%p for x in row] for row in A]
    n=len(X)
    pivots=[]
    for j in range(n):
        pivot=next((i for i in range(len(pivots),n) if X[i][j]),None)
        if pivot is None: continue
        k=len(pivots)
        X[k],X[pivot]=X[pivot],X[k]
        v=pow(X[k][j],-1,p)
        X[k]=[(v*x)%p for x in X[k]]
        for i in range(n):
            if i!=k and X[i][j]:
                v=X[i][j]
                X[i]=[(x-v*y)%p for x,y in zip(X[i],X[k])]
        pivots.append(j)
    return pivots,X

def kernel(A,p):
    piv,X=gauss(A,p)
    assert len(piv)==len(A)-1
    j=next(i for i in range(len(A)) if i not in piv)
    v=[0]*len(A); v[j]=1
    for i,t in enumerate(piv):v[t]=-X[i][j]%p
    assert all(x%p==0 for x in mv(A,v))
    return v

def symbol(p,b,u):
    # Matrix of z M_b - (1-z) Delta at z^p=u on the basis z^i e_j.
    n=2*p
    X=[[0]*n for k in range(n)]
    for i,j in product(range(p),range(2)):
        x=2*i+j
        X[x][x]-=i
        t=2*((i+1)%p)
        w=1 if i+1<p else u
        X[t+j][x]+=w*i
        X[t+1-j][x]+=w*(b if j==0 else 1)
    return X

def obstruction(p,b):
    S=symbol(p,b,2)
    # The normalized right kernel mod p is constant as a function of u.
    w=kernel(S,p)
    assert w==[1]+[0]*(2*p-1)
    assert all(x%p==0 for x in mv(symbol(p,b,3),w))
    ell=kernel(list(zip(*S)),p)
    val=mv(S,w)
    return sum(z*(x//p) for x,z in zip(val,ell))%p

def test(p,b):
    # Unscaled polynomial derivative numerator for the logarithmic system.
    W=[[1,0],[0,1]]
    first=None
    values=[]
    for j in range(1,6*p+1):
        x,y=W
        W=[[(j-1)*u+v for u,v in zip(x,y)],[b*u+(j-1)*v for u,v in zip(x,y)]]
        if first is None and min(valuation(r[0],p) for r in W)<valuation(factorial(j),p):first=j
        if j%p==0:values.append(min(valuation(v,p) for r in W for v in r))
    return first,values

for p in primes:
    assert obstruction(p,0)==0 and obstruction(p,p)!=0
    a,v=test(p,0)
    b,w=test(p,p)
    assert a is None and b==2*p
    assert v[0]==0 and all(x>=i for i,x in enumerate(v))
    assert w==[i//2 for i in range(1,7)]
    print('prime',p,'lift / no lift, numerator valuations',v,w,'first failure for b=p',b)

# A single irreducible hypergeometric control: Legendre t=2+z.
# q = 4t(1-t), A=[[0,q],[1,8t-4]].
def legendre(p):
    Y=[[[1,0],[0,1]]]
    q=(-8,-12,-4)
    A=(((0,-8),(1,12)),((0,-12),(0,8)),((0,-4),(0,0)))
    for n in range(p):
        new=[[[0]*2 for _ in range(2)] for _ in range(len(Y)+1)]
        for i,m in enumerate(Y):
            for a,b in product(range(2),repeat=2):
                for j,c in enumerate(q):
                    if i+j:
                        new[i+j-1][a][b]+=c*(i-n*j)*m[a][b]
                    if i+j>=len(new):new.append([[0]*2 for _ in range(2)])
                    new[i+j][a][b]+=sum(m[a][k]*A[j][k][b] for k in range(2))
        Y=[[[x%p for x in row] for row in m] for m in new]
    H=Y[0]
    assert any(x for row in H for x in row)
    assert all(sum(H[i][k]*H[k][j] for k in range(2))%p==0 for i,j in product(range(2),repeat=2))
    return tuple(i for i in range(2) if any(H[j][i] for j in range(2)))

print('Legendre H_p(2) nonzero and square-zero. Basis columns use indices 0 and 1.')
for p in primes:print(p,legendre(p))

# Check the fixed factorial obstruction via partial sums and Euler's ODE recurrence.
count=0
for p,c in product(primes,range(-4,5)):
    T=c
    # Work to 4p inclusive so v_p((jp)!)=j.
    for n in range(1,4*p+1):
        T+=factorial(n-1)
        if n%p==0:
            j=n//p
            S=c+sum(factorial(i) for i in range(4*p))
            assert (T-S)%p**j==0
            assert (T%p**j==0)==(factorial(n)//gcd(T,factorial(n))%p!=0)
            count+=1
print(count,'factorial-series tests passed.')
