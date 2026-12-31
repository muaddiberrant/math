"""Finite checks for Symmetry of zero-cycles on K3 surfaces with cyclotomic action.

All arithmetic takes place in Z or Q[z]/(1+...+z^(p-1)).
Run with assertions enabled. These checks are not Chow computations.
"""
from itertools import product


def character_sum(p, exponents):
    counts = [0]*p
    for sign, j in exponents:
        counts[j % p] += sign
    return tuple(c-counts[-1] for c in counts[:-1])


def age_check(p):
    # Only use the three isolated types shared by Tables 6 and 7 of AST.
    num = {t: min(((i+1)*t) % p + (-i*t) % p for i in (5, 6, 7))
           for t in range(1, p)}
    B = {t for t, a in num.items() if a == t}
    assert B == {3, *range(5, p)}
    for a in range(1, p-1):
        candidates = {t for t in num if t + a*t % p < p}
        assert len(candidates) == (p-1)//2
        good = {t for t in candidates if t in B and a*t % p in B}
        assert good and len(candidates-good) <= 6
        assert all(num[t]+num[a*t % p] < p for t in good)
    return p-2


def cross_check(p):
    # Sum the character of (sigma,sigma^a) over its cyclic group.
    pairs = 0
    for i, j in product(range(1,p), repeat=2):
        survivors = []
        for a in range(1,p):
            s = character_sum(p, ((1, k*(i+a*j)) for k in range(p)))
            if any(s):
                assert s == (p,)+(0,)*(p-2)
                survivors.append(a)
        assert survivors == [(-i*pow(j, -1, p)) % p]
        assert (survivors[0] == p-1) == (i == j)
        pairs += i != j
    return pairs


def diagonal_check(p):
    # (parity, exponent) labels a character of mu_2 x mu_p.
    chars = list(product(range(2), range(p)))
    # Basis T^j dT/V and its complex conjugate, in the compensated action.
    D = [(1, (sign*(j+1)) % p)
         for j in range((p-1)//2) for sign in (-1, 1)]
    assert sorted(D) == [(1,j) for j in range(1,p)]
    sums = {(e,j): character_sum(p, (((-1)**(e*u), j*v) for u,v in chars))
            for e,j in chars}
    for key, seq in sums.items():
        assert seq == ((2*p if key == (0,0) else 0),)+(0,)*(p-2)

    def norm(c,d):
        return sums[((c[0]+d[0]) % 2, (c[1]+d[1]) % p)][0]

    kept = 0
    for c1,c2,d in product(chars,chars,D):
        trace = norm(c1,d)*norm(c2,d)
        assert trace == ((2*p)**2 if c1 == c2 == (1,(-d[1]) % p) else 0)
        kept += trace != 0
    assert kept == p-1
    return len(chars)**2*len(D), kept


if __name__ == '__main__':
    # Sum each fourth-root character, using i^2 = -1.
    def gaussian_sum(k):
        powers = [k*t % 4 for t in range(4)]
        return (powers.count(0)-powers.count(2), powers.count(1)-powers.count(3))
    keep = [(x,y,d) for x,y,d in product(range(4), range(4), (1,3))
            if gaussian_sum(x+d) == gaussian_sum(y+d) == (4,0)]
    assert keep == [(1,1,3),(3,3,1)]
    print('Gaussian triples:',keep)
    print('Isolated fixed-point slopes:', sum(age_check(p) for p in (17,19)))
    print('Ordered distinct pairs:', sum(cross_check(p) for p in (3,5,7,11,13,17,19)))
    results = [diagonal_check(p) for p in (3,5,7,11)]
    print('Triple character cases:', sum(n for n,_ in results))
    print('Surviving triples:', sum(k for _,k in results))
