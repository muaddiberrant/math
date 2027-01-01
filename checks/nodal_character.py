"""Exact independent test for the local comparison of the two character rows.

Use y^2=(x^2-s)(1+x), z=y/x and the sheet x -> z^2-1. The loop
at z=1 normalizes dx/y. For the punctures z=2,-2 let c be their
common x-coordinate. Subtract the loop multiple of dx/y from the
third-kind differential 2c dx/((x-c)y). Check both exponentials at
the anchor z=0, across the node, and at z=2+s. All arithmetic is exact.
Only the standard Python library is used.  Increase the truncation by giving
an integer argument, e.g. python3 nodal_character.py 24.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import sys

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled, without -O or -OO.")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
if N < 3:
    raise ValueError("The truncation order must be at least three.")

# Sparse polynomials in u=1/(z^2-1), multiplied only over Q.
def add(a, b):
    out = a.copy()
    for j, x in b.items():
        out[j] = out.get(j, 0) + x
        if out[j] == 0:
            del out[j]
    return out

def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] = out.get(i+j, 0) + x*y
    return {i:v for i,v in out.items() if v}

def times(a, x):
    return {i:v*x for i,v in a.items() if v*x}

def shift(a, k):
    return {i+k:v for i,v in a.items()}

def ev(a, x):
    return sum((v*x**j for j,v in a.items()), F(0))

def acc(terms):
    out = {}
    for term in terms:
        out = add(out, term)
    return out

def unit_test(x, primes):
    x = F(x)
    d = x.denominator
    for p in primes:
        while d % p == 0:
            d //= p
    assert d == 1, (x, primes)

def exps(a):
    # Coefficient recurrence exp(sum_{k>=1} a[k] s^k).
    out = [F(1)]
    for n in range(1,len(a)):
        out.append(sum(k*a[k]*out[n-k] for k in range(1,n+1))/n)
    return out

def prod(a, b):
    return [sum(a[k]*b[n-k] for k in range(n+1)) for n in range(N+1)]

# x = z^2-1 + s(x+1)/x^2.  If v=1/x then v=u-su(v^2+v^3).
v = [{1:F(1)}]
v2 = [{2:F(1)}]
c = [F(3)]
for n in range(1,N+1):
    v3_last = acc(mul(v[k],v2[n-1-k]) for k in range(n))
    v.append(times(shift(add(v2[n-1],v3_last),1), -1))
    v2.append(acc(mul(v[k], v[n-k]) for k in range(n+1)))
    c.append(ev(add(v[n-1],v2[n-1]), F(1,3)))
w = [ev(vn, F(1,3)) for vn in v]
assert prod(c,w) == [1]+[0]*N

# omega=dx/y=2u^2 v_u/v dz.  Lagrange inversion supplies this separate
# formula for omega; we also verify it directly against the implicit v.
omega = []
for n in range(N+1):
    omega.append({3*n+1-j: F(2*(-1)**n*comb(n,j)*comb(3*n-j,n))
                  for j in range(n+1)})
    assert acc(mul(v[k],omega[n-k]) for k in range(n+1)) == {
        i+1: 2*i*val for i,val in v[n].items()}

def residue1(a):
    # Res_{z=1} f(z) dz.
    return sum((val*F((-1)**(i-1)*comb(2*i-2,i-1), 2**(2*i-1))
                for i,val in a.items()), F(0))

R = [residue1(o) for o in omega]
assert R == [F(comb(4*n,2*n)*comb(2*n,n),64**n) for n in range(N+1)]
theta = []
for n in range(N+1):
    theta.append(add(omega[n],acc(times(theta[n-k],-R[k])
                                   for k in range(1,n+1))))
    assert residue1(theta[n]) == int(n==0)

# lambda=2c(s)*omega/(x-c(s)), with c(s) the x-coordinate at z=2.
# lambda= P(s,u)/(z^2-4) dz where P=2 omega [c+s(v+v/c+v^2)].
# The degree-zero part of lambda is 4/(z^2-4)-4u.
fac = [{0:2*c[0]}]
lam_p = [{1:F(-4)}]
for n in range(1,N+1):
    t = acc(times(v[k],w[n-1-k]) for k in range(n))
    fac.append(times(acc([{0:c[n]},v[n-1],v2[n-1],t]),2))
    P = acc(mul(omega[k],fac[n-k]) for k in range(n+1))
    assert ev(P,F(1,3)) == 0
    # lambda_n=u P_n/(1-3u) is polynomial for n>0.
    L = {}
    G = shift(P,1)
    for i in range(1, max(G)+1):
        h = G.get(i,0)+3*L.get(i-1,0)
        if h:
            L[i] = h
    assert mul(L,{0:1,1:-3}) == G
    lam_p.append(L)
C = [residue1(t) for t in lam_p]
assert C[0] == -2
eta = [add(lam_p[n],acc(times(theta[n-k],-C[k]) for k in range(n+1)))
       for n in range(N+1)]
assert eta[0] == {}  # the original 4/(z^2-4) survives at degree zero

def primitive(a):
    # Find z * sum_r P_r u^r for the anchored primitive of a dz.
    # d(z u^r) = ((1-2r)u^r - 2r u^(r+1)) dz.
    rem = a.copy()
    poly = {}
    while rem and max(rem) > 1:
        r = max(rem)-1
        val = -F(rem.pop(r+1),2*r)
        poly[r] = val
        rem = add(rem,{r:(2*r-1)*val})
    assert not rem, rem
    return poly

def arithmetic_exp(polys, primes):
    # exp(z sum_{n>=1} P_n(u) s^n).  Its nth coefficient is
    # even(u) + z * odd(u).  Reduce z^2=1+1/u coefficientwise.
    out = [({0:F(1)}, {})]
    count = 0
    for n in range(1,N+1):
        even = acc(times(mul(polys[k],out[n-k][1]), k)
                   for k in range(1,n+1))
        even = times(add(even,shift(even,-1)), F(1,n))
        odd = acc(times(mul(polys[k],out[n-k][0]), F(k,n))
                  for k in range(1,n+1))
        for part in (even, odd):
            for i,x in part.items():
                assert i>=0
                unit_test(x,primes)
                count += 1
        out.append((even,odd))
    return out, count

hol = [{}] + [primitive(a) for a in theta[1:]]
third = [{}] + [primitive(a) for a in eta[1:]]
H, n1 = arithmetic_exp(hol, [2])
T, n2 = arithmetic_exp(third,[2,3])
print("exact order",N,"sparse exponential coefficients checked", n1, n2)
for label, polys in (("proper",hol), ("punctured",third)):
    # Track cancellation in the exponential by exhibiting primes that
    # actually divide a primitive coefficient denominator.
    primes = [p for p in range(5,N+1) if all(p%j for j in range(2,p))]
    present = [p for p in primes if any(x.denominator%p == 0
                                      for row in polys for x in row.values())]
    print(label,"primitive denominator primes from 5 through",N,*present)
print("R through s^3",*[str(r) for r in R[:4]])
print("C through s^3",*[str(r) for r in C[:4]])

@lru_cache(None)
def half(d):
    if not d:
        return F(1)
    return half(d-1)*F(3-2*d,2*d)

def binom(n,k):
    if k < 0:
        return 0
    if n < 0:
        return (-1)**k*comb(-n+k-1,k)
    return comb(n,k)

@lru_cache(None)
def coeff(k,plus,minus):
    # [b^k] (1+b)^plus (1-b)^minus
    return sum(binom(plus,i)*(-1)**(k-i)*binom(minus,k-i)
               for i in range(k+1))

@lru_cache(None)
def monomial(k,r):
    # [s^k X^0] z(s,X) u(s,X)^r in the node chart.
    # Set b=s/X^2 so that z=sqrt(1+X(1+b)/2) (1-b)/(1+b).
    assert r>0 and k>=0
    t = F(0)
    for j in range(k+1):
        d = 2*k+r+j
        t += (F(2**(r+3*j), 2**d)*comb(r+j-1,j)*half(d)
              *coeff(k-j, 2*k+2*r-1, 1-2*r-2*j))
    return t

@lru_cache(None)
def coeff3(k, n, i):
    # [b^k] (1+b)^(2n) (1-b)^(2i) / (3+10b+3b^2)^(i+1)
    out = F(0)
    for j in range(k+1):
        a = sum(F((-1)**j*comb(i+r,r)*comb(i+j-r,j-r)*3**(j-r),3**(i+1+r))
                for r in range(j+1))
        out += a * coeff(k-j,2*n,2*i)
    return out

def central(n,c0):
    # Constant term of [s^n] log W0(z(s,X)) in the outer Laurent sheet.
    # n times it is 2*c0 [b^(n-1) X^(2n)] z_b/(z^2-c0^2).
    out = F(0)
    if c0==1:
        for j in range(n):
            d=2*n+1+j
            e=n-1-j
            coef=(d-2)*coeff(e,2*n,-2-2*j)-d*coeff(e-1,2*n,-2-2*j)
            out += F(2**(1+3*j),2**d)*half(d)*coef
    else:
        assert c0==2
        for i in range(2*n+1):
            d = 2*n-i
            coef=(d-2)*coeff3(n-1,n,i)-d*coeff3(n-2,n,i)
            out -= F(1,2**(2*n))*half(d)*coef
    return out*F(2*c0,n)

def passage(polys,c0):
    # Hyperelliptic involution swaps X,Y and inverts both exponentials.
    # Thus the positive powers of log(C_X/C_Y) are twice those of log C_X.
    out = [0]
    for n in range(1,N+1):
        t = central(n,c0)
        for m in range(1,n+1):
            t += sum(val*monomial(n-m,r) for r,val in polys[m].items())
        out.append(2*t)
    return out

qhol, qthird = passage(hol,1), passage(third,2)
# The Picard-Fuchs Wronskian fixes (s d/ds) log q_hol.
assert prod(prod(prod(R,R), [1,-1]+[0]*(N-1)),
            [1]+[n*qhol[n] for n in range(1,N+1)]) == [1]+[0]*N
# Riemann reciprocity predicts the third-kind b-period from holomorphic
# transport from z=-2 to z=+2, up to a constant and integral periods.
assert qthird == [4*ev(poly, F(1,3)) for poly in hol]
for vec, primes in ((qhol,[2]), (qthird,[2,3])):
    for x in exps(vec):
        unit_test(x,primes)
print("normalized head-to-tail exponentials through s^3")
print("proper q /(s/64)", *map(str,exps(qhol)[:4]))
print("punctured q /(1/9)", *map(str,exps(qthird)[:4]))

# Endpoint z=2+s collides with the puncture z=2.  On blowing up, the
# log coefficient along the new bridge is 1 for eta and 0 for theta.
# W_third,0(2+s)=-s/(4+s), W_hol,0(2+s)=-(1+s)/(3+s).
@lru_cache(None)
def endpoint_coeff(k,r):
    # [s^k] ((2+s)^2 - 1)^(-r) = [s^k] ((1+s)(3+s))^(-r).
    return sum(F(binom(-r,i)*binom(-r,k-i), 3**(r+k-i))
               for i in range(k+1))

def endpoint(a, pole):
    out = []
    for n in range(N+1):
        t = F(0)
        for k in range(n+1):
            even,odd = a[k]
            t += sum(x*endpoint_coeff(n-k,r) for r,x in even.items())
            t += sum(2*x*endpoint_coeff(n-k,r) for r,x in odd.items())
            if n>k:
                t += sum(x*endpoint_coeff(n-k-1,r) for r,x in odd.items())
        out.append(t)
    centralunit = [F((-1)**i, (4 if pole else 3)**i) for i in range(N+1)]
    if not pole:
        centralunit = prod(centralunit, [1,1]+[0]*(N-1))
    out = prod(out,centralunit)
    assert out[0] == 1
    for x in out:
        unit_test(x,[2,3])
    return out

print("proper endpoint /(-1/3)",*map(str,endpoint(H,False)[:4]))
print("punctured endpoint /(-s/4)",*map(str,endpoint(T,True)[:4]))
print("PASS")
