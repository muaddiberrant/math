"""Exact check of the three denominator-24 simultaneous deformations.

Each row contains upper, lower and auxiliary entries with intercept numerator
over 72 followed by the integer slope. No search routines are imported.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from collections import Counter

SAMPLES = [
    ([(3,1),(6,-2),(9,-1),(21,3)],[(0,0),(18,2),(0,-4),(0,0)],
     [(63,1,51,-3),(55,0,34,0),(34,0,65,0),(66,0,59,-1),
      (59,-1,28,-2),(28,-2,46,-2),(46,-2,63,-3)]),
    ([(3,2),(6,1),(9,0),(24,1)],[(18,3),(0,-3),(0,3),(0,0)],
     [(69,1,54,0),(66,-1,57,-1),(57,-1,66,-4),(48,0,18,0),(30,-1,54,0)]),
    ([(3,0),(9,-1),(12,0),(48,0)],[(0,0),(0,1),(0,-2),(18,0)],
     [(63,1,51,1),(51,1,9,0),(24,0,42,0),(42,0,54,2),(54,2,63,2)])]
def certify(upper,lower,auxiliary):
    assert len(upper)==len(lower)==4 and len(auxiliary)%2==1
    assert sorted(r for r,k in lower)==[0,0,0,18]
    assert len(set(k for r,k in lower if r==0))>=2
    assert all(0<r<72 and r!=18 for r,k in upper)
    assert all(p!=q and 0<p<72 and 0<q<72 for p,i,q,j in auxiliary)
    def midpoints(walls):
        ends=sorted({F(0),F(1)}|walls)
        return [(x+y)/2 for x,y in zip(ends,ends[1:])]
    score=Counter()
    for j in range(1,72):
        if gcd(j,72)!=1:continue
        walls=set()
        for group in [upper+lower]+[[(p,i),(q,k),(0,0)] for p,i,q,k in auxiliary]:
            for (x,u),(y,v) in combinations(group,2):
                if v==u:continue
                for h in range(abs(u-v)):
                    walls.add(((F(j*(x-y),72)+h)/(v-u))%1)
        for theta in midpoints(walls):
            def at(a):return (F(j*a[0],72)+a[1]*theta)%1
            extra=sum(at((p,i))<at((q,k)) for p,i,q,k in auxiliary)
            A=list(map(at,upper));B=list(map(at,lower))
            assert set(A).isdisjoint(B)
            for s in midpoints(set(A+B)):
                outer=sum(0<(s-b)%1<(a-b)%1 for a,b in zip(A,B))
                w=2*(outer+extra)-4-len(auxiliary)
                if abs(w)>3:raise ValueError((j,theta,s,w))
                score[w]+=1
    assert set(score)=={-3,-1,1,3}
    return score
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled')
    for A,B,X in SAMPLES:
        s=certify(A,B,X)
        print(tuple(x//3 for x,k in A), 'auxiliary pairs',len(X),'cells',sum(s.values()),'twice centered index',sorted(s.items()))
    try:
        A,B,X=SAMPLES[0]
        certify(A,B,X[:-2])
    except ValueError as failure:print('Expected rejection after deleting two pairs',failure)
    else:raise AssertionError('Invalid control passed')
