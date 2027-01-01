"""Certificate that a specific line of plane quartics is a good projection
direction from F0 = XYZ(X+Y+Z). Standard library only, no root finder.
"""
from math import factorial

if not __debug__:
    raise RuntimeError("Use Python without -O or -OO.")
prime=1009
F0={(2,1,1):1,(1,2,1):1,(1,1,2):1}
G={(4,0,0):1,(0,4,0):1,(0,0,4):1,(3,1,0):1,(0,3,1):-1}


def monomials(degree):
    return [(i,j,degree-i-j) for i in range(degree+1)
            for j in range(degree-i+1)]


def add_column(f,beta,d):
    col={e:0 for e in monomials(7)}
    for e,v in f.items():
        if not e[d]:continue
        power=tuple(x+y-int(j==d) for j,(x,y) in enumerate(zip(e,beta)))
        col[power]+=v*e[d]
    return list(col.values())


def matrix(f):
    return [add_column(f,beta,d) for d in range(3) for beta in monomials(4)]


def det(A):
    # Gaussian elimination in the residue field with determinant sign.
    n=len(A)
    v=1
    for j in range(n):
        i=next((i for i in range(j,n) if A[i][j]%prime),None)
        if i is None:return 0
        if i!=j:
            A[i],A[j]=A[j],A[i]
            v=-v
        p=A[j][j]
        v=v*p%prime
        u=pow(p,-1,prime)
        for i in range(j+1,n):
            c=A[i][j]*u%prime
            if c:
                for k in range(j+1,n):
                    A[i][k]=(A[i][k]-c*A[j][k])%prime
    return v


def trim(a):
    a=[x%prime for x in a]
    while a and a[-1]==0:a.pop()
    return a


def remainder(a,b):
    v=pow(b[-1],-1,prime)
    while len(a)>=len(b):
        i=len(a)-len(b)
        c=a[-1]*v%prime
        a=trim(a[:i]+[x-c*y for x,y in zip(a[i:],b)])
    return a


def gcd(a,b):
    while b:
        a,b=b,remainder(a,b)
    return trim([x*pow(a[-1],-1,prime) for x in a])


def interpolation(values):
    # The forward-difference coefficient of (t)_j counting descending factors
    # is Delta^j f(0)/j!. All j! with 0<=j<=36 are units modulo 1009.
    a=[0]*len(values)
    term=[1]
    for j in range(len(values)):
        lead=values[0]*pow(factorial(j),-1,prime)%prime
        for k,b in enumerate(term):
            a[k]=(a[k]+lead*b)%prime
        values=[(y-x)%prime for x,y in zip(values,values[1:])]
        term=trim([x-j*y for x,y in zip([0]+term,term+[0])])
    return trim(a)


def evaluate(f,t):
    v=0
    for x in reversed(f):
        v=(v*t+x)%prime
    return v


def certify(columns,G):
    A,B=matrix(F0),matrix(G)
    def minor(t):
        return det([[x+t*y for x,y in zip(A[i],B[i])] for i in columns])
    lead=det([B[i][:] for i in columns])
    if not lead:return
    f=interpolation([minor(i) for i in range(37)])
    assert len(f)==37 and f[-1]==lead
    for t in (-1,37,53,329):
        assert evaluate(f,t)==minor(t)
    order=next(i for i,b in enumerate(f) if b)
    q=f[order:]
    g=gcd(q,trim([i*x for i,x in enumerate(q)][1:]))
    return order,g,q


def mac_columns():
    # Choose one derivative for each degree-seven monomial divisible by z_i^3.
    all_monomials=monomials(4)
    for v in monomials(7):
        i=next(i for i,j in enumerate(v) if j>=3)
        b=tuple(k-3*(i==l) for l,k in enumerate(v))
        yield i*15+all_monomials.index(b)



def weighted_matrix(f):
    B=matrix(f)
    # Integer row combinations W_{ji}=(i+1)^j, indices starting at zero.
    W=[[pow(i+1,j,prime) for i in range(45)] for j in range(36)]
    return [[sum(W[j][i]*B[i][k] for i in range(45))%prime for k in range(36)] for j in range(36)]


def proof():
    assert all(prime%i for i in range(2,32))
    U,V=weighted_matrix(F0),weighted_matrix(G)
    def at(t):
        return det([[x+t*y for x,y in zip(a,b)] for a,b in zip(U,V)])
    a=interpolation([at(i) for i in range(37)])
    assert len(a)==37 and a[-1]!=0
    assert a[:6]==[0]*6 and a[6]!=0
    recorded=[422,979,863,542,497,860,113,283,285,526,428,88,698,
              969,21,848,392,29,371,489,0,238,210,952,862,101,
              807,870,543,19,695]
    assert a[6:]==recorded
    assert all(evaluate(a,t)==at(t) for t in (-1,37,45,118,755))
    Q=a[6:]
    qprime=trim([k*x for k,x in enumerate(Q)][1:])
    assert gcd(Q,qprime)==[1]
    print('prime',prime,'direction G', G)
    print('weighted determinant order 6, leading',a[-1])
    print('quotient ascending coefficients', Q)
    print('gcd with derivative',gcd(Q,qprime))
    b,e,extra=certify(sorted(mac_columns()),G)
    assert b==15 and e==[1] and len(extra)==22
    assert len(gcd(Q,extra))==22
    print('second minor order',b,'remaining degree',len(extra)-1)
    print('monic common factor of reduced quotients',gcd(Q,extra))
    points=[(1,0,0),(0,1,0),(0,0,1),(0,1,-1),(1,0,-1),(1,-1,0)]
    def val(f,pt):
        return sum(a*pt[0]**e[0]*pt[1]**e[1]*pt[2]**e[2] for e,a in f.items())
    assert all(val(F0,pt)==0 and val(G,pt) for pt in points)
    print('values at nodes',[val(G,pt) for pt in points])
    print('PASS')


if __name__=='__main__':
    proof()
