"""Rebuild jets from the branch positions, using the period connection.
Standard Python, no dependencies. Use the fixed primes checked in the paper.
"""
if not __debug__:
    raise RuntimeError("Run this check with Python assertions enabled.")

from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from argparse import ArgumentParser

roots = [(0,0),(0,-3),(0,3),(1,-6),(1,-5),(1,-4),(6,-7)]

def transpose(A): return list(map(list,zip(*A)))
def multiply(A,B): return [[sum(t*u for t,u in zip(row,col)) for col in zip(*B)] for row in A]
def zero(n): return [[Q(0)]*n for _ in range(n)]
def unit(n,j): return [Q(i==j) for i in range(n)]
def identity(n): return [unit(n,i) for i in range(n)]
def inverse(A):
    n=len(A)
    aug=[row+col for row,col in zip(A,identity(n))]
    for i in range(n):
        r=next(j for j in range(i,n) if aug[j][i])
        aug[i],aug[r]=aug[r],aug[i]
        aug[i]=[x/aug[i][i] for x in aug[i]]
        for j in range(n):
            if j!=i:
                aug[j]=[a-aug[j][i]*b for a,b in zip(aug[j],aug[i])]
    return [r[n:] for r in aug]

def polynomial(slopes):
    z=[Q(1)]
    for t in slopes:
        z=[u+t*v for u,v in zip(z+[0],[0]+z)]
    return z

def canonical():
    # P_i = integral dx/((x-r_i)w), sum(P_i)=0. t P'=B(t)P.
    # Work on sum-zero space, first four directions are within the two triples.
    columns=[]
    for i in (0,3):
        for j in (0,1):
            col=unit(7,i+j)
            col[i+2]=-1
            columns.append(col)
    for i in (0,3):
        col=[Q(i<=j<i+3) for j in range(7)]
        col[6]=-3
        columns.append(col)
    C=transpose(columns)
    invC=inverse(C[:6])
    diffs=[]
    for i,j in combinations(range(7),2):
        a,b=roots[i][0]-roots[j][0],roots[i][1]-roots[j][1]
        diffs.append((i,j,Q(b,a) if a else None))
    slopes=sorted({t for _,_,t in diffs if t})
    D=polynomial(slopes)
    B=[zero(7) for _ in D]
    for i,j,t in diffs:
        coeff=D if t is None else [0]+[t*x for x in polynomial([s for s in slopes if s!=t])]
        for A,h in zip(B,coeff):
            for k in (i,j):
                A[k][k]-=h/Q(3)
                A[k][i+j-k]+=h/Q(3)
    A=[multiply(multiply(invC,W[:6]),C) for W in B]
    assert A[0]==[[Q(-1 if i==j and i<4 else 0) for j in range(6)] for i in range(6)]
    # New frame y=diag(t,t,t,t,1,1) C^{-1}P.
    H=[zero(6) for _ in range(len(A)+1)]
    for h,W in enumerate(A):
        for i in range(6):
            for j in range(6):
                k=h+int(i<4)-int(j<4)
                if k<0:
                    assert not W[i][j]
                else:
                    H[k][i][j]+=W[i][j]
            if i<4: H[h][i][i]+=D[h]
    D+=[Q(0)]
    L=[row[:4] for row in H[0][4:]]
    print("Initial lower left block",[[str(t) for t in r] for r in L])
    # Change to an adapted basis (f_0,f_1,h_0,h_1,e_0,e_1) with residue e_i -> f_i.
    for a,b in combinations(range(4),2):
        if L[0][a]*L[1][b]!=L[0][b]*L[1][a]: break
    else: raise AssertionError("rank below 2")
    LI=inverse([[r[a],r[b]] for r in L])
    bottom=[[Q(0)]*4+r for r in transpose([[v[a],v[b]] for v in L])]
    middles=[]
    for j in range(4):
        if j in (a,b): continue
        vec=unit(6,j)
        x,y=multiply(LI,[[-r[j]] for r in L])
        vec[a]=x[0]
        vec[b]=y[0]
        middles.append(vec)
    U=transpose(bottom+middles+[unit(6,a),unit(6,b)])
    Uinv=inverse(U)
    H=[multiply(multiply(Uinv,W),U) for W in H]
    R=zero(6)
    R[0][4]=R[1][5]=1
    assert H[0]==R
    # Standard V is dual to V' up to constants. Restore the same residue ordering.
    G=zero(6)
    for i in (0,1):
        G[i+4][i]=-1
        G[i+2][i+2]=G[i][i+4]=1
    dual=[multiply(multiply(transpose(G),[[-x for x in r] for r in transpose(W)]),G) for W in H]
    assert dual[0]==R
    return D,H,dual

def exterior(H,d):
    words=list(combinations(range(6),d))
    dest={w:i for i,w in enumerate(words)}
    matrices=[]
    for B in H:
        W=zero(len(words))
        for j,w in enumerate(words):
            for h,q in enumerate(w):
                for a in range(6):
                    if a!=q and a in w: continue
                    v=w[:h]+(a,)+w[h+1:]
                    sign=(-1)**sum(r>s for i,r in enumerate(v) for s in v[i+1:])
                    W[dest[tuple(sorted(v))]][j]+=sign*B[a][q]
        matrices.append(W)
    return words,matrices

def evaluate(D, matrices, words, xword, side, p, depth):
    # M_i is numerator for B(t) in D(t)t du/dt = M(t)u. Work mod p^L.
    from math import gcd
    n=1 if len(xword)==1 else 2
    k=-sum((a>=4)-(a<2) for a in xword)
    assert k>=0
    alpha=sum(a>=2 for a in xword)-max(0,len(xword)-2)
    beta=sum(a>=4 for a in xword)
    expected=[(s//2)*(n-k)+(s%2)*(alpha if side=="V" else beta) for s in range(depth)]
    denom=lcm(*(t.denominator for t in D),*(t.denominator for A in matrices for r in A for t in r))
    assert denom%p
    mat=[[[ (ix,int(t*denom)) for ix,t in enumerate(row) if t] for row in A] for A in matrices[1:]]
    residue=[[(ix,int(t)) for ix,t in enumerate(row) if t] for row in matrices[0]]
    den=[int(t*denom) for t in D]
    d=len(words)
    X=[int(w==xword) for w in words]
    assert all(not sum(X[j]*a for j,a in row) for row in residue)
    cutoff=p**depth
    # Store z_j=p^((n+1)v_p(j!))*u_j. Then every update is integral even at j=0 mod p.
    total=(n+1)*sum((cutoff-1)//p**a for a in range(1,depth))
    mod=p**(total+2)
    invden=pow(denom,-1,mod)
    scales=[1]
    Z=[X]
    records=[]
    norm=first=0
    for j in range(1,cutoff):
        a=j
        while a%p==0: a//=p
        power=j//a
        rhs=[0]*d
        for h,W in enumerate(mat[:j],1):
            old=Z[j-h]
            correction=(j-h)*den[h]
            delta=scales[-1]//scales[j-h]
            for i,row in enumerate(W):
                rhs[i]+=(sum(old[y]*c for y,c in row)-correction*old[i])*delta
        # Invert jI-R via a finite geometric series.
        inva=pow(a,-1,mod)
        vec=[0]*d
        for b in range(n+1):
            coeff=pow(inva,b+1,mod)*power**(n-b)
            vec=[x+coeff*t for x,t in zip(vec,rhs)]
            rhs=[sum(rhs[y]*c for y,c in row) for row in residue]
        assert not any(rhs)
        vec=[x%mod*invden%mod for x in vec]
        Z.append(vec)
        scales.append(scales[-1]*power**(n+1))
        common=gcd(*vec,mod)
        while common*p**norm < scales[-1]:
            norm+=1
            first=j
        if j+1==p**(len(records)+1):
            records.append((norm,first))
    print(f'{p=} target={side} deg={len(xword)} vector={xword} {k=} expected={expected} actual_norm_exponent_and_first={records}',flush=True)
    assert [u for u,_ in records]==expected

if __name__=='__main__':
    D,H,dual=canonical()
    print('D degree, lcm of denominators',len(D)-2,lcm(*(t.denominator for A in H+dual for row in A for t in row)))
    parser=ArgumentParser()
    parser.add_argument('--primes',type=int,nargs='+',default=[11])
    parser.add_argument('--degrees',type=int,nargs='+',default=[1,3])
    parser.add_argument('--depth',type=int,default=3)
    args=parser.parse_args()
    # These cases use only the prescribed good primes, jet cutoffs and basis words.
    if args.depth not in (2, 3) or not set(args.degrees) <= {1, 3}:
        parser.error("choose degree 1 or 3, depth 2 or 3")
    if not set(args.primes) <= ({11} if args.depth == 3 else {11,17,23}):
        parser.error("use 11 at depth 3, or 11,17,23 at depth 2")
    for side,curve in [("V'",H),("V",dual)]:
        for d in args.degrees:
            words,mat=exterior(curve,d)
            tests=[(0,),(2,)] if d==1 else [(0,1,2),(0,2,3),(0,1,4),(0,2,4)]
            for p in args.primes:
                for xword in tests:
                    evaluate(D,mat,words,xword,side,p,args.depth)
