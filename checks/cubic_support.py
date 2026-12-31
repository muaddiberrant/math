"""Recompute the small finite bounds in the cubic support argument."""
from itertools import combinations, combinations_with_replacement
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions.")

# A monomial ideal can retain a cubic only if all its quadratic divisors survive.
variables = range(5)
quad = list(combinations_with_replacement(variables, 2))
cubics = list(combinations_with_replacement(variables, 3))
required = [set(combinations(m, 2)) for m in cubics]
maxima = []
for count in range(6):
    maxima.append(max(sum(divisors.issubset(survive) for divisors in required)
                      for survive in map(set, combinations(quad, count))))
assert maxima == [0, 1, 2, 4, 5, 7]
assert max(y-x for x,y in enumerate(maxima)) == 2
print("Quadratic survivor sets:", sum(comb(15, i) for i in range(6)))
print("Maximum cubic counts:", maxima)

# Check the small integer alternatives after the ruling and adjunction bounds.
# For a = 3 use the rational-fibre bound only after excluding the plane case.
candidates = []
for k in range(1, 5):
    degree = 3*k
    gmax = 1 + 3*k*(k-1)//2
    for genus in range(6, gmax+1):
        for a in range(1, (gmax-1)//(genus-1)+1):
            assert a <= 3
            if a == 1:
                assert degree < 15
                continue
            if 2*a*(gmax-1-a*(genus-1)) >= degree*(a-1):
                candidates.append((k, genus, a))
assert candidates == [(4, g, 2) for g in range(6,9)]
print("Ruling candidates before the Fano surface test:", candidates)

# The constraints force Pluecker degree 15 and multiplier 2.
residual = []
for e in range(10):
    ell = 12 - 2*e
    if 2*e + 3*ell >= 0 and 3*e-12 > 0 and (3*e-12)%15 == 0:
        residual.append((e, ell, 3*e-12, 2*(3*e-12)//15))
assert residual == [(9, -6, 15, 2)]
print("Plane degree, conic twist, line degree, multiplier:", residual[0])
