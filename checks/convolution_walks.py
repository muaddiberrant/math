"""Exact tests for the order-four example and the single-binomial criterion."""
from fractions import Fraction as Fr
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")

# The height-three example with implicit factorial included.
upper = tuple(Fr(n, 15) for n in (2, 6, 8, 9))
lower = (Fr(1, 3), Fr(1), Fr(1), Fr(1))
D = lcm(*(x.denominator for x in upper + lower))


def unit_cuts(A, B, k):
    h = B.count(1)
    jumps = {}
    for data, sign in ((A, 1), (B, -1)):
        for x in data:
            if x != 1:
                jumps[k*x % 1] = jumps.get(k*x % 1, 0) + sign
    level = 0
    last_start, first_finish = Fr(0), Fr(1)
    for x, change in sorted(jumps.items()):
        if level == 0 and change > 0:
            last_start = x
        level += change
        if change > 0 and level == h:
            first_finish = min(first_finish, x)
        if not (0 <= level <= h):
            return None
    assert level == h
    return last_start, first_finish


def verify(A, B):
    den = lcm(*(x.denominator for x in A + B))
    intervals = {k: unit_cuts(A, B, k) for k in range(1,den) if gcd(k,den)==1}
    assert all(intervals.values())
    tested, passed = 0, []
    for d in range(2,den+1):
        for a in range(1,d):
            if gcd(a,d) != 1:
                continue
            q = Fr(a,d)
            tested += 1
            shortened = B[:-1] + (q,)
            works = True
            for k in range(1,lcm(d,den)):
                if gcd(k,lcm(d,den)) != 1:
                    continue
                left,right = intervals[k % den]
                fits = left <= k*q % 1 <= right
                walk = unit_cuts(A,shortened,k)
                assert fits == (walk is not None)
                works = works and fits
            if works:
                passed.append(q)
    return tested, passed


total, good = verify(upper,lower)
assert D == 15 and total == 71 and not good
print("Rank four:", total, "candidates,", len(good), "successful.")
# Positive control with all upper parameters repeated and equality at the cut.
assert verify((Fr(1,2),)*3, (Fr(1),)*3) == (1,[Fr(1,2)])
print("Repeated-parameter control passed.")
