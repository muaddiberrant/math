"""Finite examples for the generalized-inverse and numerical Lefschetz tests."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product


def rank(columns):
    pivots = {}
    for c in columns:
        v = {i: Fraction(1) for i in c}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = {j: a/v[i] for j,a in v.items()}
                break
            factor = v[i]
            for j, a in pivots[i].items():
                v[j] = v.get(j,0) - factor*a
                if not v[j]:
                    del v[j]
    return len(pivots)


def pair(i,j):
    # J_i tensor 1 plus 1 tensor J_j in each total position.
    levels = [[] for _ in range(i+j)]
    for a,b in product(range(i),range(j)):
        levels[a+b].append((a,b))
    ranks = [rank([[(c,d) for c,d in ((a+1,b),(a,b+1))
                    if c<i and d<j] for a,b in block]) for block in levels]
    kernel = Counter()
    cokernel = Counter()
    for k, block in enumerate(levels):
        kernel[2*k] = len(block)-ranks[k]
        cokernel[2*k] = len(block)-ranks[k-1]
    assert kernel == Counter(2*(i+j-2-t) for t in range(min(i,j)))
    assert cokernel == Counter(2*t for t in range(min(i,j)))
    return +kernel,+cokernel


def signed(strings, pairs):
    ker,cok = Counter(),Counter()
    for (i,a),(j,b) in product(strings,repeat=2):
        for table,target in zip(pairs[i,j],(ker,cok)):
            for weight,dim in table.items():
                target[weight+a+b] += (-1)**(i+j)*dim
    passes = all(w>=0 or not c for w,c in ker.items())
    passes &= all(w<=0 or not c for w,c in cok.items())
    assert passes == all(a==1-i for i,a in strings)


def partitions(n,cap):
    if not n:
        yield ()
    for i in range(1,min(n,cap)+1):
        for rest in partitions(n-i,i):
            yield (i,)+rest


def costs(n):
    examples=0
    parts=list(partitions(n,n))
    for a,b in product(parts,repeat=2):
        if any(sum(max(0,l-k) for l in a)<sum(max(0,l-k) for l in b)
               for k in range(n)):
            continue
        # All choices of parity on the associated graded.
        for signs in product((1,-1),repeat=len(b)):
            cost=sum((-1)**(n-l)*s*l*l for l,s in zip(b,signs))
            full=sum(l*l for l in a)
            assert cost<=full
            assert (cost==full)==(a==b and all(s==(-1)**(n-l)
                                              for l,s in zip(b,signs)))
            examples+=1
    return examples


if __name__ == '__main__':
    pairs={(i,j):pair(i,j) for i,j in product(range(1,9),repeat=2)}
    print('Jordan pairs:',len(pairs))
    count=0
    cases=[(l,1-l+c) for l in range(1,6) for c in range(-2,3)]
    for size in range(1,5):
        for strings in combinations_with_replacement(cases,size):
            signed(strings,pairs)
            count+=1
    print('Signed supports:', count)
    print('Scalar comparisons:', sum(costs(n) for n in range(1,9)))
