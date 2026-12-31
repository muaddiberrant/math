"""Exact arithmetic controls for the smooth Legendre example. Python 3.11+."""
from fractions import Fraction as F
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")

# Taylor coefficients from the ODE alone.
limit=520
a=[F(1),F(1,4)]
for n in range(limit-1):
    a.append((3*(n+1)**2*a[n+1]-F((2*n+1)**2,4)*a[n])/(2*(n+2)*(n+1)))

# Independent evaluation from the quadratic substitution in the hypergeometric germ.
def transformed(N):
    values=[F(0)]*(N+1)
    c=F(1)
    for m in range(N//2+1):
        u=c/4**m
        for j in range(N-2*m+1):
            values[j+2*m]+=u
            u*=F(4*m+1+2*j,4*(j+1))
        c*=F((4*m+1)**2,8*(2*m+1)*(m+1))
    return values

assert transformed(128) == a[:129]
print("Matching coefficients through degree 128")
counts=[0,0]
for p in range(3,limit,2):
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    first=next((i for i,v in enumerate(a) if v.denominator%p==0),None)
    assert first == (p+1 if p%4==3 else None), (p,first)
    # Check the independent Hasse-invariant formula for y^2=x^3-x.
    m=(p-1)//2
    ha=0 if m%2 else (-1)**(m//2)*comb(m,m//2)%p
    assert (ha==0)==(p%4==3)
    counts[(p%4)//2]+=1
print("Split and inert prime counts:",*counts)
print("The all-prime assertions use the proof, not extrapolation.")
