"""Stress test of the paired decoder, independent of the oracle construction."""
from itertools import combinations, product
from random import Random


def encode(depth, seed):
    rng = Random(seed)
    words = list(product(range(2), repeat=depth))
    streams = {w: [] for w in words}
    positions = {w: [0] for w in words}
    for n in range(depth):
        for sigma in product(range(2), repeat=n):
            # A common extension on one cylinder, with no delimiters.
            k = rng.randrange(1, 14)
            active = [rng.randrange(0, 14) for _ in range(k-1)] + [0]
            for w in words:
                streams[w].extend(active if w[:n] == sigma else [k])
        for w in words:
            streams[w].append(w[n])
            positions[w].append(len(streams[w]))
    return streams, positions


def decode(left, right, x, y, i, j, depth):
    assert len(x) == len(y) and x != y
    for n in range(len(x), depth):
        for sigma in product(range(2), repeat=n):
            if x == sigma:
                i += right[j]
                j += 1
            elif y == sigma:
                j += left[i]
                i += 1
            else:
                assert left[i] == right[j]
                i += 1
                j += 1
        assert (left[i], right[j]) in ((0,0),(0,1),(1,0),(1,1))
        x += (left[i],)
        y += (right[j],)
        i += 1
        j += 1
    return x, y, i, j


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    depth, count = 7, 0
    for seed in range(4):
        streams, pos = encode(depth, seed)
        for x, y in combinations(streams, 2):
            d = next(k for k in range(depth) if x[k] != y[k]) + 1
            assert pos[x][d] == pos[y][d]
            result = decode(streams[x], streams[y], x[:d], y[:d],
                            pos[x][d], pos[y][d], depth)
            assert result == (x, y, len(streams[x]), len(streams[y]))
            count += 1
    print(f"Verified {count:,} paired finite decodings, depth {depth}.")
