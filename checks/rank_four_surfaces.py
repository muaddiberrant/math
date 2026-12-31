"""Exact local data of the four-variable cycle and the auxiliary Jacobi curve.
Run python3 -B rank_four_surfaces.py with Python 3.11+ and assertions enabled.
"""
from itertools import product
from math import gcd, lcm
from collections import Counter, defaultdict
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions.")

A=(2,6,8,9)
B=(5,15,15,15)
U=[k for k in range(1,15) if gcd(15,k)==1]
assert 1+(15-gcd(15,5)-gcd(15,2)-gcd(15,3))//2==4
print("k  A'             B1  p  top  curve(1,0)  gamma list (v-at-0,1,infty)")
for k in U:
    a=[x*k%15 for x in A]
    b=[(x*k-1)%15+1 for x in B]
    p=int(a[0]<b[0])
    poles=[int(x<y) for x,y in zip(a,b)]
    # The following does not classify all forms. It constructs explicit ones.
    def toric(i,j,e):
        return a[j]-b[i]+15*(poles[j]+e[i]-e[j])
    slots=[]
    for e0 in range(-8,9):
        e=[e0,0,0,0]
        if all(toric(i,j,e)>0 for i,j in product(range(4),repeat=2) if i!=j):
            slots.append(e0)
    assert len(slots)==p*(1+(b[0]==5))
    # y^15=v^5/(1-v)^3; exponent at infinity is -2
    c=[x*k%15 for x in (5,-3,-2)]
    assert sum(c) in (15,30)
    h=int(sum(c)==15)
    assert p+h==1
    print(k,str(a).ljust(17),str(b[0]).rjust(2),p,str(slots).ljust(7),h,"         ",c)
# Direct Pochhammer vs indicial recurrence controls
def poch(x,n):
    v=1
    for j in range(n): v*=x+j
    return v
seq=[F(1)]
for n in range(1,41):
    coeff=F(1)
    rec=F(1)
    for a,b in zip(A,B):
        coeff*=poch(F(a,15),n)/poch(F(b,15),n)
        rec*=F(15*(n-1)+a,15*(n-1)+b)
    assert coeff==rec*seq[-1]
    seq.append(coeff)
print('K up to degree 5', *seq[:6])
print('41 exact coefficients validated')


# Hodge levels and multiplicities on the distinct coefficient rows
def hodge(k):
    b=(5*k)%15
    uppers=tuple(sorted((k*x)%15 for x in (2,6,8,9)))
    return (b,uppers),tuple(3+(x>b)-i for i,x in enumerate(uppers,1))
def units(n):return (j for j in range(1,n) if gcd(n,j)==1)
def row(k):return hodge(k)[0]
R={row(k):k for k in units(15)}
assert len(R)==4
sums=Counter()
top=[]
roots={0:[],1:[]}
for label,k in R.items():
    (b,uppers),h=hodge(k)
    sums.update(h)
    top.extend(a for a,u in zip(uppers,h) if u==2)
    e0=15-b
    e1=(-e0-sum(uppers))%15
    # Primitive corrections give degree delta(1)=-4+2-p.
    p=F(e0+e1+sum(uppers),15)-2
    if h.count(2)>1: roots[0].append(e0)
    if p==2:roots[1].append(e1)
assert sums=={0:6,1:4,2:6}
assert roots=={0:[10,10],1:[10]}
assert sorted(top)==[1,2,3,6,6,11]
print('Hodge multiplicities',dict(sums),'F2 numerators over 15 at 0,1,infty',roots[0],roots[1],sorted(top))
# Projected box inequality by directly enumerating classes, with the
# original lattice bound compared to the minimum-zero representative.
for box in product(range(1,5),repeat=4):
    lattice=set()
    for a,b,c,d in product(*(range(j+1) for j in box)):
        z=(a-d,b-d,c-d,0)
        lo=max(-e for e in z)
        hi=min(r-e for r,e in zip(box,z))
        if lo<hi:lattice.add(z)
    m,n,h,q=box
    assert len(lattice)==m*n*h*q-(m-1)*(n-1)*(h-1)*(q-1)
print('projected boxes checked',4**4)
for b in range(2,151):
    k0=list(units(lcm(15,b)))
    groups=defaultdict(set)
    for k in k0:groups[k%b].add(row(k))
    for a in units(b):
        iso=groups[(-pow(a,-1,b))%b]
        need=sum(hodge(R[x])[1].count(2) for x in iso)
        if gcd(b,15)==1:assert need==6
        if gcd(b,15) in (3,5):assert need>=2
print('cyclic root orders 2 through 150 checked')
# In the double-cover chart H=xy, B=x-H, d=r^5(1-q)^2/(1-w)^2.
count=0
for H,B,s in product(map(F,range(-5,6)),map(F,range(-6,7)),[F(1,2),F(-1),F(1,3)]):
    if not B*(1-B*s**3):continue
    d=(B+H)*(1-H-B)/(B*(1-B*s**3))
    y=2*(d*s**3-1)*B+1-2*H-d
    assert y*y==(1-d)**2+4*H*d-4*d*H*(1-H)*s**3
    count+=1
print('double cover identity',count,'specializations')
