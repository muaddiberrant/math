"""Exact checks for the split Tate jet law, with no third-party packages."""
from fractions import Fraction as Q
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions.")


def valuation(x,p):
    assert x != 0
    v=0
    a,b=abs(x.numerator),x.denominator
    while a%p==0:
        v+=1
        a//=p
    while b%p==0:
        v-=1
        b//=p
    return v


def elliptic():
    # A and the holomorphic part B of the log companion by recurrence.
    nmax=342
    a=[Q(1)]
    b=[Q(0)]
    for m in range(1,nmax+1):
        z=Q(2*m-1,2)
        a.append(z*z*a[-1]/(m*m))
        b.append((z*z*b[-1]+2*z*a[m-1]-2*m*a[m])/(m*m))
        assert a[m]==Q(comb(2*m,m)**2,16**m)
    count=0
    for c in (2,4,-1):
        seq=[sum(c**i*(a[n-i]*b[i]-b[n-i]*a[i]) for i in range(n+1))
             for n in range(nmax+1)]
        for p in (3,5,7,11,13,17):
            s=1
            while p**s<=nmax+1:
                v,index=min((valuation(q,p),i) for i,q in enumerate(seq[:p**s]) if q)
                if (c-1)%p:
                    assert v==1-s
                    if s>=2: assert index==p**(s-1)
                    count+=1
                if s>=2:
                    y=seq[p**(s-1)]*p**(s-1)
                    assert y.denominator%p
                    assert (2*y.numerator*pow(y.denominator,-1,p)-c+1)%p==0
                    if (c-1)%p==0: assert v>1-s
                s+=1
    print("Legendre product maxima checked:",count,"plus the p=3, c=4 control.")


def triangular():
    # Model of the grade-preserving unit and Frobenius column exponents.
    # Grades -4,-2,0 with n=4 give exponents 0,1,2.
    total=0
    def norm_exp(z,p,h):
        return max(h*i-valuation(x,p) for i,x in enumerate(z) if x)
    for p in (3,5,11):
        for a,b,c in product((-1,0,2),repeat=3):
            for x in product((Q(0),Q(1),Q(p),Q(1,p)),repeat=3):
                if not any(x): continue
                y=x
                for j in range(6):
                    assert norm_exp(y,p,0)==norm_exp(x,p,j)
                    total+=1
                    # Undo the unit triangular factor, then the diagonal.
                    z=y[2]
                    m=y[1]-c*z
                    y=(y[0]-a*m-b*z,m/p,z/p**2)
        # A lower shear would violate the filtration and the claimed norm.
        assert norm_exp((Q(1),Q(0),Q(-1,p**2)),p,0)!=norm_exp((1,0,0),p,1)
        # A two-step orbit with alternating normalized exponents 0 and 2.
        v=(Q(1),Q(0))
        d=[0]
        for j in range(12):
            v=(v[1],v[0]/p**2)
            d.append(norm_exp(v,p,0))
        assert [y-x for x,y in zip(d,d[1:])]==[2,0]*6
    print("Triangular norm comparisons:",total,"with wrong-shear and cyclic controls.")


elliptic()
triangular()
