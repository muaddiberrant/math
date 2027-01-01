"""Finite checks for the connected construction of M0090, Sections 9 to 12, using only the standard library.

We truncate rays and private ladders beyond the events and retain a finite
interval of the spine containing all slots for the three possible attachments
under test. The precise boundary degrees are asserted separately. This
checks finite instances of the construction, not the computability argument.
"""
from collections import defaultdict, deque
from itertools import product


def check(n, m, choices, positions):
    # n=None omits both joins. m=None omits the second join.
    assert n is None or n >= 6
    assert m is None or (n is not None and m >= 3*n + 5)
    assert (m is None) == (positions is None)
    depth = (n or 6) + 2
    clauses, values, boundary = {}, {}, {}

    def add(key, *lits):
        assert key not in clauses
        assert len(lits) == len({v for v, _ in lits}) == 3, (key, lits)
        clauses[key] = lits

    def pos(v):
        return (v, True)

    def neg(v):
        return (v, False)

    def ray(p, kind, j, i):
        return (kind, p, j, i)

    def ladder(b, i):
        return ('t', b, i)

    slots = []
    targets = {}
    selected = {}
    paths = {}
    for p, (j, k) in enumerate(choices):
        q, a = ('q', p), ('a', p)
        values[q], values[a] = True, False
        slots.extend([pos(q), pos(a)])
        z = [ray(p, 'F', r, 1) for r in range(1, 5)]
        add(('source', p, 0), neg(z[0]), neg(z[1]), pos(q))
        add(('source', p, 1), neg(z[2]), neg(z[3]), neg(q))
        if n is not None:
            paths[p] = ([ray(p, 'F', j, i) for i in range(1, n+1)]
                        + [ray(p, 'G', k, i) for i in range(n, 0, -1)])
            targets[p] = (ray(p, 'G', k, n+1), 3)
        if m is not None:
            selected[p] = paths[p][positions[p]]
    if m is not None:
        targets[2] = (selected[1], m+3)

    # Construct the original rays and ladders first, then apply the changes.
    for p in range(2):
        for kind, count in [('F', 4), ('G', 2)]:
            for j in range(1, count+1):
                if kind == 'F':
                    cut = ray(p, kind, j, depth+1)
                    boundary[cut], values[cut] = 1, False
                else:
                    boundary[ray(p, kind, j, depth)] = 2
                for i in range(1, depth+1):
                    b = ray(p, kind, j, i)
                    values[b] = kind == 'G'
                    if kind == 'F':
                        right = neg(ray(p, kind, j, i+1))
                    elif i > 1:
                        right = neg(ray(p, kind, j, i-1))
                    else:
                        right = (('a', p), j == 1)
                    add(('H', b), pos(b), right, neg(ladder(b, 1)))
                    top = m+5 if b == selected.get(p) else 5
                    high = b != ray(0, 'F', choices[0][0], n)
                    for r in range(1, top+1):
                        v = ladder(b, r)
                        values[v] = high
                        prev = b if r == 1 else ladder(b, r-1)
                        add(('T', b, r), pos(v), pos(prev), neg(ladder(b, r+1)))
                    values[ladder(b, top+1)] = high
                    boundary[ladder(b, top)] = 2
                    boundary[ladder(b, top+1)] = 1

    if n is not None:
        for p, (j, k) in enumerate(choices):
            left = ('H', ray(p, 'F', j, n))
            right = ('H', ray(p, 'G', k, n+1))
            l, r = clauses[left], clauses[right]
            clauses[left], clauses[right] = (l[0], r[1], l[2]), (r[0], l[1], r[2])
            # Each path condition tests a zero-to-one transition.
            for i, b in enumerate(paths[p]):
                x, y, z = clauses[('H', b)]
                assert x == pos(b) and z == neg(ladder(b, 1))
                expected = (neg(paths[p][i+1]) if i+1 < 2*n
                            else (('a', p), k == 1))
                assert y == expected

    if m is not None:
        for p in range(2):
            b, other = selected[p], selected[1-p]
            clauses[('T', b, m)] = (pos(ladder(b, m)), pos(ladder(b, m-1)),
                                     pos(ladder(other, m)))
            clauses[('T', b, m+1)] = (pos(ladder(b, m+1)), neg(ladder(other, m+1)),
                                       neg(ladder(b, m+2)))

    for j in range(3):
        d = ('d', j)
        values[d] = True
        slots.extend([neg(d), pos(d), pos(d)])
        if j in targets:
            b, r = targets[j]
            key = ('T', b, r)
            old = clauses[key]
            assert old[0] == pos(ladder(b, r))
            clauses[key] = (pos(d), old[1], old[2])
            slots[-1] = old[0]
    assert len(slots) == 13
    for i in range(14):
        values[('b', i)] = True
    for i, slot in enumerate(slots):
        add(('spine', i), pos(('b', i)), neg(('b', i+1)), slot)
    for i in range(0, 12, 3):
        add(('triple', i), *(pos(('b', i+k)) for k in range(3)))
    boundary.update({('b', 0): 2, ('b', 12): 2, ('b', 13): 1})

    incidences = defaultdict(list)
    failed = []
    for key, lits in clauses.items():
        assert len(lits) == len({v for v, _ in lits}) == 3
        if not any(values[v] == sign for v, sign in lits):
            failed.append(key)
        for v, sign in lits:
            incidences[v].append((key, sign))
    assert incidences.keys() == values.keys()
    for v, occ in incidences.items():
        assert len(occ) == boundary.get(v, 3), (v, occ)
        if v not in boundary:
            assert {sign for _, sign in occ} == {False, True}, (v, occ)
    expected = [] if n is None else [('H', ray(1, 'F', choices[1][0], n))]
    assert failed == expected, (failed, expected)

    # Connectivity follows by actual traversal, including both detached tails.
    def distances(starts):
        dist = dict.fromkeys(starts, 0)
        queue = deque(dist)
        while queue:
            key = queue.popleft()
            for v, _ in clauses[key]:
                for new, _ in incidences[v]:
                    if new not in dist:
                        dist[new] = dist[key] + 1
                        queue.append(new)
        return dist

    assert len(distances([('spine', 0)])) == len(clauses)
    if n is not None:
        dist = distances([key for key in clauses if key[0] in ('spine', 'triple')])
        assert dist[failed[0]] >= n-1
    return len(clauses)


def main():
    cases = size = 0
    for choices in product(product(range(1, 5), range(1, 3)), repeat=2):
        for n, m, positions in [(None, None, None), (6, None, None), (6, 23, (5, 5))]:
            size += check(n, m, choices, positions)
            cases += 1
    for n in (6, 7, 8):
        for i, j in product(range(2*n), repeat=2):
            choices = ((1 + i % 4, 1 + j % 2), (1 + j % 4, 1 + i % 2))
            size += check(n, 3*n+5, choices, (i, j))
            cases += 1
    print(f'Passed {cases:,} finite instances with {size:,} clauses in total.')


if __name__ == '__main__':
    main()
