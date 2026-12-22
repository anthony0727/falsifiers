"""Independent, small-graph verifier for Eq. (3) and one add-only SDRF step."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

import networkx as nx
import numpy as np


def exact_edge(g, u, v):
    """Direct induced-square count, with one occurrence per four-vertex set."""
    low, high = sorted((g.degree(u), g.degree(v)))
    if low == 1:
        return F(0)
    rest = [w for w in g if w != u and w != v]
    triangles = sum(w in g[u] and w in g[v] for w in rest)
    used = Counter()
    for a, b in combinations(rest, 2):
        if g.has_edge(a, b):
            sides = (a in g[u], b in g[u], a in g[v], b in g[v])
            if sides in ((1, 0, 0, 1), (0, 1, 1, 0)):
                used.update((a, b))
    score = F(2, low) + F(2, high) - 2 + triangles * (F(2, high) + F(1, low))
    return score + F(len(used), high * max(used.values(), default=1))


def neighborhood_score(neighbors, u, v, *, floating=False):
    """Alternative count via the bipartite graph between exclusive neighbors."""
    a, b = neighbors[u] - {v}, neighbors[v] - {u}
    low, high = sorted((len(a) + 1, len(b) + 1))
    if low == 1:
        return 0.0 if floating else F(0)
    common = a & b
    a -= common
    b -= common
    degrees = [len(neighbors[x] & b) for x in a]
    degrees.extend(len(neighbors[x] & a) for x in b)
    touched = sum(i > 0 for i in degrees)
    gamma = max(degrees, default=0)
    # Only the seeded replay uses the floating-point evaluation order of GANA.
    div = (lambda n, d: n / d) if floating else F
    score = div(2, high) + div(2, low) - 2 + (div(2, high) + div(1, low)) * len(common)
    return score + div(touched, high * gamma) if gamma else score


def candidates(g, edge):
    """Keep first appearance in the ordered product for the seeded draw."""
    u, v = edge
    seen = set()
    for a, b in product([*g[u], u], [*g[v], v]):
        key = frozenset((a, b))
        if a != b and not g.has_edge(a, b) and key not in seen:
            seen.add(key)
            yield a, b


def replay(g):
    """Reproduce one step with seed 0 and inverse temperature 100."""
    h = nx.Graph(g)
    nbr = {v: set(h[v]) for v in h}

    def score(e):
        return neighborhood_score(nbr, *e, floating=True)

    target = min(h.edges, key=score)
    options = list(candidates(h, target))
    gains = []
    before = score(target)
    for u, v in options:
        nbr[u].add(v)
        nbr[v].add(u)
        gains.append(score(target) - before)
        nbr[u].remove(v)
        nbr[v].remove(u)
    mass = np.exp(100 * (np.asarray(gains) - max(gains)))
    index = int(np.random.default_rng(0).choice(len(options), p=mass / mass.sum()))
    h.add_edge(*options[index])
    return h
