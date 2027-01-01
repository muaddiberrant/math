"""Independent exact verification of coset_example.json at all generic angles and cuts."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
import json

def lines(rows):
    return [(tuple(a),tuple(b)) for a,b in rows]

def replay(data):
    assert (data["D"],data["d"])==(48,8)
    ordinary=lines(data["ordinary_initial"])
    # Compare the actual normalized divisors, independently taking inverse images.
    assert Counter(a for (a,_),b in ordinary)==Counter([6*j for j in range(8)]*3)
    assert Counter(b for a,(b,_) in ordinary)==Counter([6*j+2 for j in range(8)]+[6*j+3 for j in range(8)]*2)
    for i,a,b in data["insertions"]:
        l,u=ordinary[i]
        assert a[0]==b[0] and a[1]!=b[1] and a[0] not in (l[0],u[0])
        ordinary[i:i+1]=[(l,tuple(a)),(tuple(b),u)]
    lower,upper=zip(*ordinary)
    assert Counter(lower)==Counter([(6*j,2) for j in range(8)]+[(6*j,0) for j in range(8)]*3)
    assert Counter(upper)==Counter([(3*j,1) for j in range(16)]+[(6*j+2,1) for j in range(8)]+[(6*j+3,0) for j in range(8)])
    assert not set(lower)&set(upper)
    assert all(l[0]!=u[0] for l,u in ordinary)
    aux=lines(data["auxiliary"])
    assert all(0<a[0]<48 and 0<b[0]<48 and a[0]!=b[0] for a,b in aux)
    assert (len(ordinary)+len(aux))%2==1
    slopes={a[1] for edge in ordinary for a in edge}
    assert len(slopes)>1
    return ordinary,aux

def crossings(l,u,j):
    slope=l[1]-u[1]
    if slope:
        for k in range(abs(slope)):
            yield Fraction(48*k+j*(u[0]-l[0]),48*slope)%1

def check(ordinary,aux):
    endpoints={(0,0),(16,8)}
    endpoints.update(x for edge in ordinary for x in edge)
    checks=set(combinations(endpoints,2))
    for a,b in aux:
        checks.update(((a,b),((0,0),a),((0,0),b)))
    tally=Counter()
    bad=None
    chambers=0
    units=0
    for j in range(48):
        if gcd(j,48)!=1:
            continue
        units+=1
        stops={Fraction(0),Fraction(1)}
        for a,b in checks:
            stops.update(crossings(a,b,j))
        grid=sorted(stops)
        for lo,hi in zip(grid,grid[1:]):
            chambers+=1
            theta=(lo+hi)/2
            # MOD scales both endpoint intercepts and theta to integers.
            MOD=lcm(48,theta.denominator)
            T=int(theta*MOD)
            C=j*(MOD//48)
            def value(x):
                return (x[0]*C+x[1]*T)%MOD
            extra=sum(value(a)<value(b) for a,b in aux)
            assert all(value(a)*value(b) and value(a)!=value(b) for a,b in aux)
            arcs=[(value(a),value(b)) for a,b in ordinary]
            assert not {a for a,b in arcs}&{b for a,b in arcs}
            for endpoint in sorted({z for arc in arcs for z in arc}):
                # Half a lattice unit beyond each endpoint represents every open interval.
                S=2*endpoint+1
                count=sum(0 < (S-2*a)%(2*MOD) < 2*((b-a)%MOD) for a,b in arcs)
                normalized=2*(count+extra)-len(arcs)-len(aux)
                # Evaluate the compressed Hodge function directly, independent of triangles.
                # Inputs use modulus 2*MOD. The doubled sawtooth scaled by MOD is r-MOD.
                def psi(argument):
                    r=argument%(2*MOD)
                    assert r
                    return r-MOD
                h=(psi(16*S-32*T)-psi(8*S-32*T)-3*psi(8*S)
                   +psi(8*S-32*C-16*T)+psi(8*S-48*C)
                   +psi(32*C+16*T)+psi(48*C))
                assert normalized*MOD==h, (j,theta,S,MOD,normalized,h)
                assert abs(normalized)<=3
                tally[normalized]+=1
                if bad is None and abs(2*count-len(arcs))>3:
                    bad=(j,str(theta),str(Fraction(S,2*MOD)),2*count-len(arcs))
    assert bad is not None and units==16
    print("PASS units=%d angle chambers=%d cut chambers=%d"%(units,chambers,sum(tally.values())))
    print("Twice centered counts",dict(sorted(tally.items())))
    print("Rejected after removing auxiliary pairs at (j,theta,sigma,value)",bad)

if __name__=="__main__":
    with open("coset_example.json",encoding="utf-8") as source:
        case=json.load(source)
    check(*replay(case))
