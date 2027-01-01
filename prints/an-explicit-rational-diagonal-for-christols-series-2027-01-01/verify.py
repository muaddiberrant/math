#!/usr/bin/env python3
"""Independent exact checks for the paper (standard library only).

 1. the certificate identity (Lemma 2.2), as an identity of polynomials in h,g,n,r
 2. the coefficient formula (Theorem 1.1), symbolically in rho for small n,
    and for rho=4/9 and other rationals for larger n
 3. equation (3.4): the coefficient of x^(3n) Y^n Z^n in P/Q, with (P,Q) as
    printed in Theorems 1.2 and 1.3, including negative powers of W.
Only check 1 is used in the proof.

    python3 -B verify.py            indices up to 5, a few seconds
    python3 -B verify.py --long     rho=4/9 through n=24 and n=12, under a minute
    python3 -B verify.py --compare christol.json
        compare the trace with the expanded quotient of M0081 at 20 random
        points modulo 2^61-1 (a probabilistic test)
"""
import sys
from fractions import Fraction as F
from math import comb
if not __debug__: raise SystemExit("run without -O")

# ---------- sparse polynomials, dict exponent tuple -> Fraction ----------
def add(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def mul(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            k=tuple(i+j for i,j in zip(a,b)); r[k]=r.get(k,0)+x*y
    return {k:v for k,v in r.items() if v}
class P:
    def __init__(s,d): s.d=d
    @staticmethod
    def c(x): return x if isinstance(x,P) else P({(0,0,0,0):F(x)} if x else {})
    def __add__(s,o): return P(add(s.d,P.c(o).d))
    __radd__=__add__
    def __neg__(s): return P({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return P(add(s.d,P.c(o).d,-1))
    def __rsub__(s,o): return P.c(o)-s
    def __mul__(s,o): return P(mul(s.d,P.c(o).d))
    __rmul__=__mul__
    def __pow__(s,e):
        r=P.c(1)
        for _ in range(e): r=r*s
        return r
    def diff(s,i):
        r={}
        for k,v in s.d.items():
            if k[i]:
                l=list(k); l[i]-=1; r[tuple(l)]=v*k[i]
        return P(r)
h,g,n,r=[P({tuple(int(i==j) for i in range(4)):F(1)}) for j in range(4)]

def certificate():
    K=1+3*h**2-g*h*(h**2+3); E=h**2+3; M=1-g**2
    A=(n+2-r)*(h**6-4*g*h**5+9*h**4)-8*(n+3-2*r)*g*h**3-(5*n+19*r-14)*h**2+12*(n+r)*g*h-(5*n+3*r+2)
    B=(3*n+3*r-1)*g*h*E**3-(3*(5*n+3*r+1)*h**6+(63*n+57*r-13)*h**4+3*(23*n+33*r-21)*h**2+9*(5*n+3*r+1))
    A=2*(n+1)*A; B=(n+2-r)*B
    # K^-(n+1-r) E^(3n+5) M^(n+2) K * 3 * { d_h[w A/(E^2 M)] + d_g[w B/E^3] },
    # w = K^(n+1-r)/(E^(3n+2) M^(n+1))
    lhs=K*E*A.diff(0)+A*((n+1-r)*K.diff(0)*E-(3*n+4)*E.diff(0)*K) \
       +M*K*B.diff(1)+B*((n+1-r)*K.diff(1)*M+2*(n+1)*g*K)
    rhs=h*K*(32*(n+1)**2*(3*n+4)*K-(3*n+3*r-1)*(n+r)*(n+2-r)*E**3*M)
    assert not (lhs-rhs).d
    assert (lhs-rhs+h).d           # the comparison can fail
    return len(lhs.d)

# ---------- Q(beta)=Q(zeta), zeta^2=zeta-1; numbers are pairs p+q*zeta ----------
def zm(a,b): p,q=a;s,t=b; return (p*s-q*t, p*t+q*s+q*t)
def za(a,b): return (a[0]+b[0],a[1]+b[1])
def sc(c,a): return (c*a[0],c*a[1])
Z0=(F(0),F(0)); Z1=(F(1),F(0)); ZT=(F(0),F(1))
BETA=(F(2),F(-1)); BBAR=(F(1),F(1))      # beta=2-zeta, conjugate 1+zeta
assert za(BETA,BBAR)==(3,0) and zm(BETA,BBAR)==(3,0) and zm(ZT,BETA)==BBAR

def target(N,rho):
    c=[F(1)]
    for i in range(N): c.append(c[-1]*(rho-F(1,3)+i)*(rho+i)*(1-rho+i)/((F(1,3)+i)*(1+i)**2))
    return c
def smul(a,b,L):
    r=[Z0]*(L+1)
    for i,x in enumerate(a):
        if x!=Z0:
            for j in range(L+1-i):
                if b[j]!=Z0: r[i+j]=za(r[i+j],zm(x,b[j]))
    return r
def binpow(b,e,L):   # (1+b x)^e
    r=[Z1]
    for k in range(1,L+1): r.append(zm(sc((e-k+1)/k,r[-1]),b))
    return r
def compact(n,rho):
    """[u^(3n) m^n] A_u A^(n-rho)/(3 beta (1+u)^(3n+1)(1-m)^(n+1)),
    A^(n-rho)=sum_k C(n-rho,k) (1-m)^(n-rho-k) m^k p^(3(n-rho-k)) q^(3k)."""
    L=3*n; tot=[Z0]*(L+1)
    def gb(x,k):
        r=F(1)
        for i in range(k): r=r*(x-i)/(i+1)
        return r
    e=n-rho
    for k in range(n+1):
        base=gb(e,k)
        # A_u/(3 beta) = (1-m)p^2 + zeta m q^2 ; total (1-m)-power after division
        for (dm,dk,cf,ep,eq) in ((1,0,Z1,3*(e-k)+2,3*k),(0,1,ZT,3*(e-k),3*k+2)):
            j=n-k-dk
            if j<0: continue
            w=e-k+dm-n-1
            co=base*gb(w,j)*(-1)**j
            if co==0: continue
            s=smul(binpow(BETA,F(ep),L),binpow(BBAR,F(eq),L),L)
            for i in range(L+1): tot[i]=za(tot[i],zm(sc(co,cf),s[i]))
    return smul(tot,binpow(Z1,F(-3*n-1),L),L)[L]

# ---------- Theorem 1.2 ----------
def pm(a,b,X,Y):
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if i+k<=X and j+l<=Y:
                t=(i+k,j+l); r[t]=za(r.get(t,Z0),zm(x,y))
    return {k:v for k,v in r.items() if v!=Z0}
def pa(a,b,c=1):
    r=dict(a)
    for k,v in b.items(): r[k]=za(r.get(k,Z0),sc(c,v))
    return {k:v for k,v in r.items() if v!=Z0}
def pw(a,e,X,Y):
    if e<0: return pw(inv(a,X,Y),-e,X,Y)
    r={(0,0):Z1}
    for _ in range(e): r=pm(r,a,X,Y)
    return r
def inv(a,X,Y):
    c=a[0,0]; nn=c[0]**2+c[0]*c[1]+c[1]**2; ci=((c[0]+c[1])/nn,-c[1]/nn)
    assert zm(c,ci)==Z1
    b={k:sc(-1,zm(ci,v)) for k,v in a.items() if k!=(0,0)}
    r={}
    for i in range(X+1):
        for j in range(Y+1):
            v=ci if (i,j)==(0,0) else Z0
            for (k,l),x in b.items():
                if k<=i and l<=j and (i-k,j-l) in r: v=za(v,zm(x,r[i-k,j-l]))
            if v!=Z0: r[i,j]=v
    return r
def data(l,m0,X,Y):
    k=3*m0
    K=lambda c:{(0,0):c}
    S={(0,0):Z1,(1,0):Z1}; W={(0,0):Z1,(1,0):Z1,(1,1):Z1}
    Sm=pw(S,m0,X+1,Y)
    u=pm(K(sc(F(1,3),BBAR)),pa(Sm,K(Z1),-1),X+1,Y)          # u=(S^m0-1)/beta
    R=pa(K(Z1),pm(K(BBAR),u,X+1,Y))
    e=pm(u,pa(K(Z1),u),X+1,Y); assert all(i for i,j in e)
    e={(i-1,j):v for (i,j),v in e.items()}
    v2=pa(K(Z1),u,2)
    c=sc(3,pa({0:BETA},{0:BBAR},-1)[0])
    B={}
    for i in range(k): B=pa(B,pm(pw(W,k-1-i,X,Y),pw(S,i,X,Y),X,Y))
    y={(0,1):Z1}
    C=pa(pm(K(c),pm(e,v2,X,Y),X,Y),pm(y,B,X,Y))
    Sp={(i-1,j):sc(i,v) for (i,j),v in Sm.items() if i}
    br=pa(pm(C,pw(Sm,2,X,Y),X,Y),pm(pm(K(ZT),y,X,Y),pm(B,pw(R,2,X,Y),X,Y),X,Y),-1)
    num=pm(pm(K(sc(F(k,3),BBAR)),Sp,X,Y),pm(pw(W,k-l-1,X,Y),br,X,Y),X,Y)
    eBC=pm(pm(e,B,X,Y),C,X,Y)
    z1=pm(pw(W,k,X,Y),pw(v2,2,X,Y),X,Y)
    return num,eBC,z1
def rational(N,l,m0):
    X,Y=3*N,N
    num,eBC,z1=data(l,m0,X,Y); I=inv(eBC,X,Y)
    V=pm(z1,I,X,Y); T=pm(num,I,X,Y); out=[]
    for n_ in range(N+1):
        out.append(T.get((3*n_,n_),Z0)); T=pm(T,V,X,Y)
    return out

def longer():
    t=target(24,F(4,9))
    for n_ in range(25): assert compact(n_,F(4,9))==(27**n_*t[n_],0)
    print("compact formula: rho=4/9, indices 0..24")
    assert rational(12,4,3)==[(x,0) for x in t[:13]]
    print("equation (3.4): rho=4/9, indices 0..12")

def compare(name):
    import json,random
    d=json.load(open(name)); p=2**61-1; random.seed(1)
    inv=lambda a:pow(a,p-2,p)
    w=next(c for c in (pow(g_,(p-1)//3,p) for g_ in range(2,99)) if c!=1)
    for _ in range(20):
        x0,Y,Z=[random.randrange(1,p) for _ in range(3)]; X=pow(x0,3,p); s=0
        for z in (-w%p,-w*w%p):
            assert (z*z-z+1)%p==0
            b,bb,th=2-z,1+z,1-2*z
            for i in range(3):
                x=x0*pow(w,i,p)%p; S=1+x; W=(1+x+x*Y)%p
                u=(S**3-1)*inv(b)%p; q=1+bb*u; e=u*(1+u)*inv(x)%p; c=1+2*u
                B=(pow(W,9,p)-pow(S,9,p))*inv(x*Y)%p; C=(3*th*e*c+Y*B)%p
                P_=9*bb*S*S*pow(W,4,p)*(C*pow(S,6,p)-z*Y*B*q*q)%p
                Q_=(e*B*C-Z*pow(W,9,p)*c*c)%p
                s+=P_*inv(Q_)
        s=s*inv(6)%p
        ev=lambda L:sum(k*pow(X,i,p)*pow(Y,j,p)*pow(Z,l,p) for i,j,l,k in L)%p
        assert s*ev(d["denominator"])%p==ev(d["numerator"])
        assert (s+1)*ev(d["denominator"])%p!=ev(d["numerator"])
    print("trace equals the expanded quotient at 20 random points modulo 2^61-1;",
          len(d["numerator"]),"and",len(d["denominator"]),"terms")

if __name__=="__main__":
    N=5
    if sys.argv[1:2]==["--compare"] and len(sys.argv)==3: compare(sys.argv[2]); raise SystemExit
    if sys.argv[1:]==["--long"]: longer(); raise SystemExit
    if sys.argv[1:]: raise SystemExit(__doc__)
    print("certificate identity holds; terms",certificate())
    for rho in (F(4,9),F(3,7),F(-5,11),F(1,2)):
        t=target(N,rho)
        for n_ in range(N+1):
            v=compact(n_,rho); assert v==(27**n_*t[n_],0),(rho,n_,v)
    print("compact formula: indices 0..%d at four values of rho"%N)
    # degree in rho of both sides at index n is <=3n: 3n+1 values prove the index
    for n_ in range(4):
        for j in range(3*n_+2):
            rho=F(j)+F(1,5); assert compact(n_,rho)==(27**n_*target(n_,rho)[n_],0)
    print("compact formula: all rho for n<=3 by interpolation")
    for l,m0 in ((4,3),(1,2),(2,3),(1,1),(-2,3),(13,3),(7,2)):
        rho=F(l,3*m0); t=target(N,rho); got=rational(N,l,m0)
        assert got==[(x,0) for x in t],(l,m0,got[:3],t[:3])
        print("equation (3.4): rho=%s, indices 0..%d"%(rho,N))
