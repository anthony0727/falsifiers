"""Exhaustive graph-atlas checks for the Falsifiers graph collection."""

import csv
import io
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
from pathlib import Path

import networkx as nx
import sympy as sp

from curvature import candidates, exact_edge, neighborhood_score, replay

HERE = Path(__file__).parent
X = sp.Symbol("x")


def conductance(g):
    """One cut per complementary pair. Atlas labels are 0,...,n-1."""
    rows = [sum(1 << w for w in g[v]) for v in range(len(g))]
    total = 2 * g.number_of_edges()

    def ratio(mask):
        inside = [a for i, a in enumerate(rows) if mask >> i & 1]
        volume = sum(a.bit_count() for a in inside)
        cut = sum((a & ~mask).bit_count() for a in inside)
        return F(cut, min(volume, total - volume))

    return min((ratio(mask), mask) for mask in range(1, 1 << (len(g) - 1)))


def lly(g, dist, u, v):
    """Minimize Δf(u)−Δf(v) over integer 1-Lipschitz f with f(u)=0, f(v)=1."""
    nodes = sorted((set(g[u]) | set(g[v])) - {u, v})
    domains = [range(0 if w in g[v] else -1, 2 if w in g[u] else 3) for w in nodes]
    constraints = [
        (i, j, dist[a][b])
        for (i, a), (j, b) in combinations(enumerate(nodes), 2)
        if dist[a][b] < 3
    ]
    du, dv = g.degree(u), g.degree(v)
    coef = [dv * (w in g[u]) - du * (w in g[v]) for w in nodes]
    value = min(
        sum(c * z for c, z in zip(coef, f))
        for f in product(*domains)
        if all(abs(f[i] - f[j]) <= d for i, j, d in constraints)
    )
    return 1 + F(dv + value, du * dv)


def transport(g, u, v):
    """Independent check: 2(1−W₁) of the two half-lazy walks, by integer flows."""
    mass = lcm(g.degree(u), g.degree(v))
    h = nx.DiGraph()
    h.add_nodes_from(g, demand=0)
    h.add_edges_from(g.edges, weight=1)
    h.add_edges_from(((b, a) for a, b in g.edges), weight=1)
    for vertex, sign in ((u, -1), (v, 1)):
        h.nodes[vertex]["demand"] += sign * mass
        for w in g[vertex]:
            h.nodes[w]["demand"] += sign * (mass // g.degree(vertex))
    cost, _ = nx.network_simplex(h)
    return 2 - F(cost, mass)


def ranks(p, q):
    """Order the joint real roots exactly, retaining shared roots and multiplicities."""
    ordered = [[], []]
    for j, (_, multiplicity) in enumerate(sp.intervals([p, q])):
        for index, count in multiplicity.items():
            ordered[index].extend([j] * count)
    assert len(ordered[0]) == p.degree() and len(ordered[1]) == q.degree()
    return ordered


@dataclass
class Spectrum:
    poly: sp.Poly
    gap: tuple
    top: tuple
    obstruction: bool

    def vs(self, q):
        """Compare λ₂ to a rational or another graph's λ₂, including equality."""
        if isinstance(q, Spectrum):
            if self.gap[1] < q.gap[0]:
                return -1
            if self.gap[0] > q.gap[1]:
                return 1
            a, b = ranks(self.poly, q.poly)
            return (a[1] > b[1]) - (a[1] < b[1])
        if self.gap[1] < q:
            return -1
        if self.gap[0] > q:
            return 1
        assert self.poly.eval(q) == 0
        return 0


def spectrum(g):
    # L is similar to I−D^(-1)A. Avoid square roots and floating-point spectra.
    matrix = sp.Matrix(
        [[int(i == j) - sp.Rational(int(j in g[i]), g.degree(i)) for j in g] for i in g]
    )
    p = sp.Poly(matrix.charpoly(X).as_expr(), X)
    eig = [
        interval
        for interval, mult in p.intervals(eps=sp.Rational(1, 10**11))
        for _ in range(mult)
    ]
    assert len(eig) == len(g) and eig[0] == (0, 0)
    left, reflected = ranks(p, p.compose(sp.Poly(2 - X, X)))
    # Compare λ₂ with 2−λ_max. Strictly greater means the FoSR endpoint fails.
    return Spectrum(p, eig[1], eig[-1], left[1] > reflected[0])


def inspect(g):
    score = {e: exact_edge(g, *e) for e in g.edges}
    nbr = {v: set(g[v]) for v in g}
    assert all(neighborhood_score(nbr, *e) == v for e, v in score.items())
    dist = dict(nx.all_pairs_shortest_path_length(g))
    ll = {e: lly(g, dist, *e) for e in g.edges}
    assert all(ll[e] == transport(g, *e) for e in g.edges)
    assert all(score[e] <= ll[e] for e in g.edges)
    k = min(score.values())
    spec = spectrum(g)
    h, cut = conductance(g)
    diameter = nx.diameter(g)
    assert k * diameter <= 2
    assert spec.vs(min(ll.values())) >= 0 and spec.vs(2 * h) <= 0
    row = {
        "n": len(g),
        "m": len(score),
        "min_bfc": k,
        "min_lly": min(ll.values()),
        "tight_edges": sum(score[e] == ll[e] for e in g.edges),
        "diameter": diameter,
        "h": h,
        "cut": " ".join(str(i) for i in g if cut >> i & 1),
        "gap": f"{float(spec.gap[0]):.9f}",
        "top": f"{float(spec.top[0]):.9f}",
        "prop5_fails": int(k > 0 and spec.vs(2 * h) < 0),
        "gap_below_one": int(spec.vs(1) < 0),
        "sum_above_two": int(spec.obstruction),
    }
    return score, spec, row


def signature(g):
    return tuple(sorted((g.degree(v), nx.triangles(g, v)) for v in g))


def check_moves(i, g, score, buckets, data):
    additions = {}
    for edge in sorted(nx.non_edges(g)):
        h = g.copy()
        h.add_edge(*edge)
        j = next(
            j
            for j, candidate in buckets[signature(h)]
            if nx.is_isomorphic(h, candidate)
        )
        additions[tuple(sorted(edge))] = h, j
    winners = []  # retain repetitions: the same edit can win for several targets
    trials = 0
    for t, k in score.items():
        if k != min(score.values()):
            continue
        rational = {}
        for e in candidates(g, t):
            edge = tuple(sorted(e))
            h = additions[edge][0]
            val = exact_edge(h, *t)
            assert val == neighborhood_score({u: set(h[u]) for u in h}, *t)
            rational[edge] = val
        trials += len(rational)
        best = max(rational.values())
        winners.extend(e for e, v in rational.items() if v == best)
    h = replay(g)
    (chosen,) = set(h.edges) - set(g.edges)
    drawn = tuple(sorted(chosen))
    assert h.number_of_edges() == g.number_of_edges() + 1
    _, before, old = data[i]

    def falls(e):
        return data[additions[e][1]][2]["h"] < old["h"]

    def flip(e):
        _, after, new = data[additions[e][1]]
        return old["min_bfc"] < 0 < new["min_bfc"] and falls(e) and after.vs(before) < 0

    def fails(e):
        return data[additions[e][1]][1].obstruction

    def interior(e):
        return fails(e) and data[additions[e][1]][1].vs(1) < 0

    return {
        "missing": len(additions),
        "missing_h_down": sum(map(falls, additions)),
        "trials": trials,
        "greedy": len(winners),
        "greedy_h_down": sum(map(falls, winners)),
        "greedy_obstruction": sum(map(fails, winners)),
        "greedy_interior": sum(map(interior, winners)),
        "greedy_flip": sum(map(flip, winners)),
        "seed0_edge": f"{drawn[0]}-{drawn[1]}",
        "seed0_output": additions[drawn][1],
        "seed0_h_down": int(falls(drawn)),
        "seed0_obstruction": int(fails(drawn)),
        "seed0_flip": int(flip(drawn)),
    }


def main():
    graphs = {
        i: g
        for i, g in enumerate(nx.graph_atlas_g())
        if len(g) >= 3 and nx.is_connected(g)
    }
    buckets = defaultdict(list)
    data = {}
    for i, g in graphs.items():
        buckets[signature(g)].append((i, g))
        data[i] = inspect(g)
    rows = [{"atlas": i, **row} for i, (_, _, row) in data.items()]
    print(
        "Connected:",
        len(rows),
        "edges:",
        sum(r["m"] for r in rows),
        "LLY ties:",
        sum(r["tight_edges"] for r in rows),
    )
    print(
        "Positive BFC:",
        sum(r["min_bfc"] > 0 for r in rows),
        "Prop. 5 violations:",
        sum(r["prop5_fails"] for r in rows),
    )
    sources = []
    for row in rows:
        i = row["atlas"]
        if nx.density(graphs[i]) < 1:
            row.update(check_moves(i, graphs[i], data[i][0], buckets, data))
            sources.append(row)
    totals = Counter()
    for r in sources:
        totals.update({k: v for k, v in r.items() if isinstance(v, int)})
    print("Noncomplete:", len(sources))
    for k in (
        "missing",
        "missing_h_down",
        "trials",
        "greedy",
        "seed0_h_down",
        "seed0_obstruction",
        "seed0_flip",
    ):
        print(k, totals[k])
    assert (len(sources), totals["trials"], totals["greedy"]) == (989, 11725, 5012)
    for k in ("greedy_h_down", "greedy_obstruction", "greedy_interior", "greedy_flip"):
        ids = [r["atlas"] for r in sources if r[k] == r["greedy"]]
        print(
            k,
            "pairs",
            totals[k],
            "any",
            sum(r[k] > 0 for r in sources),
            "all",
            len(ids),
            ids[:10],
        )
    assert [r["atlas"] for r in sources if r["greedy_flip"] == r["greedy"]] == [
        991,
        1182,
        1216,
    ]
    file = io.StringIO()
    writer = csv.DictWriter(file, fieldnames=sources[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    assert file.getvalue() == (HERE / "audit.csv").read_text(encoding="utf-8")
    print("Matched all rows and columns of audit.csv.")


if __name__ == "__main__":
    main()
