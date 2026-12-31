"""Full rational identities for the four changes of variable in M0044, Lemma 13.1.

The computations in Z[s] never truncate. Rows always use one common
denominator. A second test uses the original coefficient sums on a finite
range. Run with Python 3.11+ and assertions enabled.
"""
from math import comb, prod, isqrt
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

assert __debug__
class P(tuple):
    def __new__(cls, coeffs):
        a = list(coeffs)
        while a and a[-1] == 0:
            a.pop()
        return super().__new__(cls,a)
    def __neg__(self): return P(-x for x in self)
    def __add__(self,r):
        if isinstance(r,int): r=P([r])
        return P((self[i] if i<len(self) else 0)+(r[i] if i<len(r) else 0)
                 for i in range(max(len(self),len(r))))
    __radd__=__add__
    def __sub__(self,r): return self+(-r)
    def __rsub__(self,r): return -self+r
    def __mul__(self,r):
        if isinstance(r,int): return P(a*r for a in self)
        o=[0]*(len(self)+len(r))
        for i,x in enumerate(self):
            if x:
                for j,y in enumerate(r): o[i+j]+=x*y
        return P(o)
    __rmul__=__mul__
    def __pow__(self,k):
        assert type(k)==int and k>=0
        return prod([self]*k,start=P([1]))
    def theta(self):
        return P(i*x for i,x in enumerate(self))

s=P([0,1])
one=P([1])
zero=P([])
z=s*s
# Each list of operator coefficients encodes sum_i t^i P_i(theta_t)
# in ascending powers. We clear scalar factors at the outset.
ops={
    "A": [[0,0,0,1],[-5,-27,-51,-34],[1,3,3,1]],
    "S3": [[0,0,0,36],[-6,-32,-60,-40],[3,11,12,4]],
    "D3": [[0,0,0,8],[-2,-9,-15,-10],[2,6,6,2]],
    "B3": [[0,0,0,8],[-1,-6,-12,-8]]
}
r=(1-s)*(1+3*s)
maps={
    "A": (z*(1-9*z),1-z,1-z),
    "S3": (36*z*(1-z)*(1-9*z),(1-9*z*z)**2,1-9*z*z),
    "D3": (16*s*(1+s)*(1-3*s),r**2,r**2),
    "B3": (4*s*(1-s),one,one)
}

def reduced(name, perturb=False):
    n,d,g=maps[name]
    # theta_s^2 h = (a h + b theta_s h)/c
    a,b,c=(s,4*s,4*(1-s)) if name=="B3" else (
        4*z*(3-9*z),2*z*(10-18*z),(1-z)*(1-9*z))
    if perturb: g=g+s**2
    v=[g,zero,zero]
    w=one
    rows=[(v,w)]
    for _ in range(3):
        deriv=[(v[0].theta()*w-v[0]*w.theta())*c+w*a*v[1],
               (v[1].theta()*w-v[1]*w.theta())*c+w*(2*c*v[0]+b*v[1]+2*a*v[2]),
               (v[2].theta()*w-v[2]*w.theta())*c+w*(c*v[1]+2*b*v[2])]
        v=[n*d*x for x in deriv]
        w=w*w*c*(n.theta()*d-n*d.theta())
        assert w
        rows.append((v,w))
    op=ops[name]
    residual=[zero,zero,zero]
    for j,(row,den) in enumerate(rows):
        fac=prod((e for k,(_,e) in enumerate(rows) if j!=k),start=one)
        scalar=sum((p[j]*n**i*d**(len(op)-1-i) for i,p in enumerate(op)),zero)
        residual=[v+fac*scalar*x for v,x in zip(residual,row)]
    return residual

def multinomial_sq(n,m):
    v=[1]+[0]*n
    for _ in range(m):
        v=[sum(comb(i,j)**2*v[j] for j in range(i+1)) for i in range(n+1)]
    return v[n]

def raw(key,n):
    b=Q(comb(2*n,n),4**n)
    if key=="A":return Q(sum((comb(n,j)*comb(n+j,j))**2 for j in range(n+1)))
    if key=="S3":return b*Q(multinomial_sq(n,3),9**n)
    if key=="D3":return Q(multinomial_sq(n,4),16**n)
    if key=="B3":return b**3
    raise ValueError(key)

paper = Path(__file__).resolve().parents[1] / "preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30" / "build" / "main.tex"
print("M0044 source SHA256", sha256(paper.read_bytes()).hexdigest())
print("Checker SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
for key,op in ops.items():
    values=[raw(key,n) for n in range(31)]
    for n in range(1,len(values)):
        assert sum(sum(coef*(n-i)**j for j,coef in enumerate(p))*values[n-i]
                   for i,p in enumerate(op) if n>=i)==0
    assert not any(reduced(key)), key
    assert any(reduced(key,True)), key
    print(key, "exact operator residual (0,0,0), changed prefactor rejected, recurrence n=1..30")

# Pure polynomial check of the two maps to the same elliptic parameter.
a,b,f=maps["A"]
n,d,g=maps["S3"]
assert n*(a+b)**2==36*a*b*d and g*b==(a+b)*f
# At the boundary 1-18z+9z^2=0, check the factor by polynomial division.
# z=1-2sqrt(2)/3. Work with elements x+y sqrt(2).
def mul(u,v):
    x,y=u
    a,b=v
    return x*a+2*y*b,x*b+y*a
def val(p):
    u=(0,0)
    for c in reversed(p):
        x,y=mul(u,(1,Q(-2,3)))
        u=x+c,y
    return u
assert val(1-18*z+9*z*z)[0] != 0  # s and z are distinct parameters
assert val(1-18*s+9*s*s)==(0,0)
assert mul(val(1-s),(17,-12))==val(s*(1-9*s))
assert mul((18,-12),(Q(1,2),Q(1,3)))==(1,0)
print("Apéry/simple cubic substitution and exact boundary multiplier verified.")

# Ordinary arithmetic tests of the rational j-invariants and their supports.
def j(t): return 256*(1-t+t*t)**3/(t*t*(1-t)**2)
def support(d):
    fac=set()
    a=2
    while a*a<=d:
        while d%a==0:
            d//=a
            fac.add(a)
        a+=1
    if d>1:fac.add(d)
    return fac
seen=set()
for p in range(5,401):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    t=Q(1,p*p)
    for i,x in enumerate([j(t),Q(64*(4*p*p-1)**3,p*p)]):
        a=frozenset(support(x.denominator))
        assert max(a)==p and ((3 in a)==(i==0)) and a not in seen
        seen.add(a)
assert support(j(Q(1,9)).denominator)=={3}
print(len(seen),"distinct supports for primes 5..400. Prime 3 does not separate by this test.")
