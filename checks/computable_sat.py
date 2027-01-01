"""Finite regression tests for the two coding steps in Sections 2, 10 and 13."""
from collections import Counter
from itertools import product


def rises(chain):
    return [i for i,(a,b) in enumerate(zip(chain,chain[1:])) if a == 0 and b == 1]


def paths():
    total = 0
    for n in range(2, 150):
        for code in range(2*n):
            r = 1+code//2
            z = [int(i>r) if code%2 == 0 else 0 for i in range(1,n+1)]
            w = [1 if code%2 == 0 else int(i<r) for i in range(1,n+1)]
            # On selected rays with predicted false terminal literal,
            # read the bit string left to right including its final complement.
            hit, = rises(z + w[::-1] + [1])
            assert (2*hit if hit<n else 2*(2*n-hit)-1) == code
            total += 1
    print(total, "individual template positions")


def pairs():
    total = 0
    for n in range(6,32):
        for u,v in product(range(2*n),repeat=2):
            # A joined pair is safe exactly when the two constant sequences
            # do not both vanish. Test the target and single-coordinate changes.
            for i,j in [(u,v),((u+1)%(2*n),v),(u,(v+1)%(2*n)),
                        ((u+1)%(2*n),(v+1)%(2*n))]:
                a,b = (i!=u),(j!=v)
                holds = all([a or a or b,b or b or a,
                             a or not b or not a,b or not a or not b])
                assert holds == ((i,j)!=(u,v))
                total += 1
    print(total, "second join cases")


def width_two():
    # A literal is a (line, position, satisfying bit) triple.
    total = 0
    for n in range(2,9):
        for prediction in product((0,1),repeat=2):
            marked,other,original = [],[],[]
            for p,bit in enumerate(prediction):
                i = -n-1 if bit else n
                c = ((p,i,1),(p,i+1,0))
                marked.append(c[bit])
                other.append(c[1-bit])
                original.extend(c)
                for tail in product((0,1), repeat=n):
                    seq = (bit,)+tail if not bit else tail+(bit,)
                    if not rises(seq):
                        assert (seq[0] if bit else seq[-1]) != marked[-1][2]
                    total+=1
            assert Counter(original)==Counter(marked+other)
            assert {m[0] for m in marked} == {0,1}
    print(total, "width-two line assignments")


def switch():
    # Ordinary H is the inactive block's sole failed clause.
    # T2 has true first literal. Interchange just the two signs of t1.
    for activated in [True,False]:
        H = [False,False,not activated]
        T2 = [True,activated,False]
        assert any(H) == (not activated) and any(T2)
        assert (H[2],T2[1]).count(True)==1
    print("inactive switch verified")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    width_two()
    paths()
    pairs()
    switch()
