"""Exact tests for Proposition 8.1. Marked point -1 and global polynomial coefficients."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')

def vp(a,p):
    if not a:return 10000
    i=0
    while not a%p:i+=1;a//=p
    return i

def nextnum(Y,n):
    # q=t(1-t), 4A=[[0,4(1-t)],[t,4t]]. Store 4^n H_n.
    out=[[0,0,0,0] for i in range(len(Y)+1)]
    for i,M in enumerate(Y):
        for j in range(4):
            out[i][j]+=4*(i-n)*M[j]
            out[i+1][j]+=4*(2*n-i)*M[j]
        for j in (0,2):
            out[i][j+1]+=4*M[j]
            out[i+1][j]+=M[j+1]
            out[i+1][j+1]+=4*(M[j+1]-M[j])
    return out

if not __debug__:raise RuntimeError('Use assertions')
Y=[[1,0,0,1]]
primes=(3,5,7,11,13,17,19)
first={p:None for p in primes}
worst={p:0 for p in primes}
f=[F(1),F(1,4)]
for n in range(1,max(primes)**2+1):
    Y=nextnum(Y,n-1)
    # Independent scalar recurrence at t=-1 with x=t+1.
    if n>=2:
        f.append((3*(n-1)**2*f[n-1]-(F(n-2)+F(1,2))**2*f[n-2])/(2*n*(n-1)))
    # y(-1)=(1,-1/4) in (f,t f'), q(-1)=-2.
    val=[sum((-1)**i*(4*a[j]-a[j+1]) for i,a in enumerate(Y)) for j in (0,2)]
    den=4*(-8)**n*factorial(n)
    assert F(val[0],den)==f[n]
    for p in primes:
        if n>p*p:continue
        if any(vp(t,p)<vp(den,p) for t in val) and first[p] is None:first[p]=n
        v=min(vp(c,p) for y in Y for c in y)
        if n%p==0:assert v==n//p-1
        worst[p]=max(worst[p],vp(factorial(n),p)-v)
        assert worst[p]==int(n>=p)+int(n>=p*p)
for p in primes:
    assert first[p]==(p if p%4==3 else None)
    print(f'p={p}  checked_through={p*p}  first_bad_order={first[p]}  max_log_p_norm={worst[p]}')
