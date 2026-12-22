"""Two lifts with the same first-step options but different spectral gaps."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt, sqrt

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh

from curvature import neighborhood_score


def signs(p, fast):
    # Largest power of two <= sqrt(p). H is the Sylvester Hadamard matrix.
    h = np.ones((1, 1), dtype=np.int8)
    while 2 * len(h) <= isqrt(p):
        h = np.block([[h, h], [h, -h]])
    r = len(h)
    if fast:
        index = np.arange(p) % r
        return h[np.ix_(index, index)], r
    s = np.ones((p, p), dtype=np.int8)
    s[0, 0] = -1
    return s, r


def edges(p, s):
    # Vertex IDs: sheet, kind (point, line), x or slope, y or intercept.
    n = p * p
    for sheet in (0, 1):
        for x in range(p):
            for m in range(p):
                dest = sheet ^ int(s[x, m] < 0)
                for y in range(p):
                    yield (
                        2 * sheet * n + x * p + y,
                        (2 * dest + 1) * n + m * p + (y - m * x) % p,
                    )
    # In each of the 4p groups, join consecutive last coordinates in a cycle.
    for base in range(0, 4 * n, p):
        for j in range(p):
            yield (base + j, base + (j + 1) % p)


def verify_squares(a, p):
    """Verify the two curvature classes on all directed edges, in small blocks.

    For u-v and x in N(v) minus u, the common neighbors of u and x
    other than v complete the squares through u-v-x. First check triangle
    freeness, so all of these squares are induced.
    """
    n, d = a.shape[0], p + 2
    nbr = a.indices.reshape(n, d)
    for start in range(0, n, 128):
        us = np.arange(start, min(start + 128, n))
        vs = nbr[us]
        common = (a[us] @ a).toarray()
        row = np.arange(len(us))[:, None]
        assert not common[row, vs].any()
        xs = nbr[vs]
        counts = common[row[:, :, None], xs] - 1
        counts[xs == us[:, None, None]] = 0
        assert counts.min() == 0 and counts.max() == 1
        assert np.array_equal(
            counts.sum(axis=2), np.where(us[:, None] // p == vs // p, p, 2)
        )


def sample_trials(a, target):
    """Enumerate every candidate for a representative of one edge class."""
    u, v = target
    nodes = set(a[u].indices.tolist()) | set(a[v].indices.tolist())
    nbr = {x: set(a[x].indices.tolist()) for x in nodes}
    initial = neighborhood_score(nbr, u, v)
    pairs = {
        tuple(sorted((x, y)))
        for x in nbr[u] | {u}
        for y in nbr[v] | {v}
        if x != y and y not in nbr[x]
    }
    histogram = Counter()
    for x, y in pairs:
        nbr[x].add(y)
        nbr[y].add(x)
        histogram[neighborhood_score(nbr, u, v) - initial] += 1
        nbr[x].remove(y)
        nbr[y].remove(x)
    return histogram


def check(p, fast):
    assert p >= 5 and all(p % i for i in range(2, isqrt(p) + 1))
    d, n = p + 2, 4 * p * p
    s, r = signs(p, fast)
    e = list(edges(p, s))
    assert len(e) == n * d // 2
    split = 2 * p**3
    expected = F(8, d) - 2
    u, v = np.asarray(e, dtype=np.int32).T
    a = csr_matrix((np.ones(len(e), dtype=np.int16), (u, v)), shape=(n, n))
    a = a + a.T
    assert np.all(a.data == 1) and np.all(np.diff(a.indptr) == d)
    assert connected_components(a, directed=False, return_labels=False) == 1
    if not fast:
        assert (a[: n // 2, n // 2 :]).nnz == 2 * p
    verify_squares(a, p)
    trial = [sample_trials(a, e[i]) for i in (0, split)]
    assert [sum(t.values()) for t in trial] == [d * d - 3, d * d - 1 - p]

    # Independent numerical check on the *full* graph, not the sign matrix.
    real = a.astype(float)
    ev, vec = eigsh(
        real, k=2, which="LA", v0=np.random.default_rng(0).normal(size=n), tol=1e-12
    )
    assert np.max(np.abs(real @ vec - vec * ev)) < 1e-8
    gap = 1 - ev[0] / d
    if fast:
        bound = max(((p + r - 1) // r) * sqrt(r), sqrt(r * p))
        assert gap >= (p - bound) / d - 1e-10
    else:
        assert 0 < gap <= 2 / (p * d) + 1e-10
    # For both sign matrices, the top nontrivial mode is group-constant.
    predicted = (p - np.linalg.svd(s, compute_uv=False)[0]) / d
    assert abs(predicted - gap) < 1e-10
    print(
        f"p={p} {'fast' if fast else 'slow'}: {n:,} vertices, {len(e):,} edges, "
        f"{split:,} at {expected}, {len(e) - split:,} at 0; gap {gap:.10f}"
    )
    return gap, trial


if __name__ == "__main__":
    for p, slow_gap, fast_gap in [
        (5, 0.0426339830, 0.1428571429),
        (17, 0.0055712045, 0.3969349245),
        (67, 0.0004202564, 0.6083938507),
    ]:
        low, slow = check(p, False)
        high, fast = check(p, True)
        assert abs(low - slow_gap) < 1e-9 and abs(high - fast_gap) < 1e-9
        assert slow == fast
        if p == 67:
            assert slow[0] == {
                F(-2, 69): 2,
                F(-1, 46): 264,
                F(32, 2415): 4,
                F(2, 69): 4356,
                F(101, 2415): 132,
            }
        print(
            "Same trial gains. Incidence edge:",
            {str(g): n for g, n in sorted(slow[0].items())},
        )
