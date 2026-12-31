"""Check the elliptic product in M0069, Section 8.3. Python 3.11+.

The finite range is index 0 through 257, five dilations, and every odd
prime up to 257. The proof for all primes is given in the manuscript.
"""
from math import comb, isqrt
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

# Compute both series from the differential equations.
limit=257
a=[Q(1)]
b=[Q(0)]
harm=[Q(0)]
for k in range(1,2*limit+1):
    harm.append(harm[-1]+Q(1,k))
for m in range(1,limit+1):
    h=Q(2*m-1,2)
    a.append(h*h*a[-1]/(m*m))
    b.append((h*h*b[-1]+2*h*a[m-1]-2*m*a[m])/(m*m))
    assert a[m]==Q(comb(2*m,m)**2,16**m)
    assert b[m]==4*a[m]*(harm[2*m]-harm[m])
print("Equations vs closed forms for both Legendre series through",limit)

def oddprime(p):
    return p>2 and p%2 and all(p%d for d in range(2,isqrt(p)+1))
primes=[p for p in range(3,limit+1) if oddprime(p)]
passed=0
controls=[]
for c in [2,3,-1,4,5]:
    def coeff(n):
        return sum((a[n-j]*b[j]-b[n-j]*a[j])*c**j for j in range(n+1))
    vector=list(map(coeff,range(limit+1)))
    for p in primes:
        assert all(x.denominator%p!=0 for x in vector[:p])
        scaled=p*vector[p]
        assert scaled.denominator%p
        assert (2*scaled.numerator*pow(scaled.denominator,-1,p)-(c-1))%p==0
        if (c-1)%p==0:
            assert vector[p].denominator%p
            controls.append((p,c))
        else:
            assert vector[p].denominator%p==0
            passed+=1
    assert vector[1]==Q(c-1,2)
assert len(primes)==54 and passed==269 and controls==[(3,4)]
print("Cancellation control (prime, dilation):",controls[0])
print("All",len(primes),"odd primes through",limit,"and 5 dilations.",passed,"exact first failures.")
