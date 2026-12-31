"""Inspect exactly the quotient by the all-ones line on 3 and 6 letters."""
from itertools import permutations, product
from math import comb

def quotient(v):
    return min(v, tuple(1 - a for a in v))

def sizes(n, group):
    # Build the full list of vectors modulo complementation.
    remaining = {quotient(v) for v in product([0, 1], repeat=n)}
    remaining.remove((0,) * n)
    lengths = []
    while remaining:
        v = min(remaining)
        orbit = {quotient(tuple(v[i] for i in perm)) for perm in group}
        assert v in orbit and orbit <= remaining
        lengths.append(len(orbit))
        remaining -= orbit
    assert sum(lengths) == 2 ** (n - 1) - 1
    return sorted(lengths)

if not __debug__:
    raise RuntimeError("Use Python without -O")
C3 = [(0,1,2), (1,2,0), (2,0,1)]
S6 = list(permutations(range(6)))
assert len(S6) == 720
c3, s6 = sizes(3, C3), sizes(6, S6)
assert c3 == [3] and s6 == [6, 10, 15]
# Independent count by weights and complements.
assert s6 == sorted(comb(6, k) // (1 + int(2*k == 6)) for k in [1,2,3])
def odd_witness_at_most(lengths, bound):
    return any(length % 2 and length <= bound for length in lengths)
assert odd_witness_at_most(s6, 15)
assert not odd_witness_at_most(s6, 14)
assert odd_witness_at_most(c3, 3)
assert not odd_witness_at_most(c3, 1)
print("Nonzero quotient orbits:", "C3", c3, "S6", s6)
print("Accepted odd bound 15, rejected 14 for S6. No geometric claim.")
