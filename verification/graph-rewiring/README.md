# Reproduce families 001–003

From a clean checkout, using [uv](https://docs.astral.sh/uv/) and Python 3.13:

```sh
cd verification/graph-rewiring
uv run --locked python audit.py
uv run --locked python twins.py
MPLBACKEND=Agg uv run --locked python figures.py
```

The first run resolves the pinned environment from [uv.lock](uv.lock).
Do not pass `-O` to Python: the verifiers use assertions. No GPU or private
package is required. The figure command writes a fresh `edits.png` and
`lifts.png` in this directory, separate from the released manuscripts.

## What to expect

- [audit.py](audit.py) reproduces the entire checked-in [audit.csv](audit.csv)
  in memory and compares all rows. Expected: 994 graphs, 10,663 edges,
  989 noncomplete inputs, 11,725 legal pairs and 5,012 maximizing pairs.
  The three inputs where every greedy pair flips the minimum curvature from
  negative to positive while **both** conductance and gap decrease are
  991, 1182 and 1216.
- [twins.py](twins.py) constructs all six graphs. At $p=67$ expect gaps
  **0.0004202564** and **0.6083938507**. The check is numerical to
  $10^{-9}$ for these printed values. The five gain multiplicities on an
  incidence edge are checked exactly.
- [figures.py](figures.py) replays the three single-edge edits and checks
  the four-vertex characteristic polynomial and the extreme nonzero
  eigenvalues for the six-vertex output before drawing the figures.
- The [Lean check](../../lean/) is separate and has no Python dependencies.

## What is being checked?

The original search used GANA's native Balanced Forman scoring engine.
These are standalone verifiers; the first-step replay reproduces the
reported table independently of that engine. The scripts do not train a
GNN or run the FoSR algorithm.

**Curvature.** [curvature.py](curvature.py) enumerates induced squares by
four-vertex subsets and separately counts edges between exclusive neighbor
sets. Both use rational arithmetic for the census. The only floating-point
choice is the seeded replay using the original evaluation and insertion
order, inverse temperature 100 and NumPy seed 0 per graph. Mathematical
ties instead retain every maximizing pair.

**Transport.** For Lin–Lu–Yau curvature on $uv$, the
[Laplacian dual](https://arxiv.org/pdf/1712.00875#page=7) minimizes
$\Delta f(u)-\Delta f(v)$ for $\Delta=D^{-1}A-I$ over 1-Lipschitz
potentials pinned at $0,1$. The program uses full-graph distances on the
two neighborhoods. Any feasible assignment extends by the minimum of
$f(w)+d(w,x)$ over assigned $w$. Adding a shared uniform shift in $[0,1)$
and rounding down preserves the pins and Lipschitz condition, and the
objective in expectation. Thus integer potentials suffice. Independently
we solve min-cost flow for half-lazy walks and check $2(1-W_1)$ on every
edge; see [Bourne et al., Theorem 4.4](https://arxiv.org/pdf/1704.04398#page=11).

**Spectra.** Every cut up to complement is enumerated. For each Atlas
graph we isolate real roots of the rational characteristic polynomial
$p(x)$ of $I-D^{-1}A$. Ordering them jointly with those of $p(2-x)$
compares $\lambda_2$ with $2-\lambda_{\max}$ exactly. Decimal CSV columns
are for display, never for a tie decision.

**Lifts.** On triangle-free graphs the number of squares through $u,v,x$
is the number of common neighbors of $u,x$ minus one. Sparse block products
verify this pattern on both orientations of every edge, including the
absence of triangles. We compute the complete trial histogram for one
representative of each edge type per graph. The written proof explains
why those representatives suffice. Full sparse eigenvalue calculations
are checked against the small sign matrices.

## Table key

Each row is one isomorphism class in the
[NetworkX Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html).
`h` is conductance; `cut` gives one minimizing side. `tight_edges` counts
equalities in the curvature bound. `prop5_fails` flags a strict violation
of the first printed inequality for positive curvature. `sum_above_two`
tests the current spectrum. The `greedy_*` columns count target–addition
pairs by the property of the **output**. `obstruction` means the gap and
largest eigenvalue sum to more than two; `interior` also requires gap
below one. `flip` denotes the joint reversal described above. `seed0_output`
is the output's isomorphism class. Complete graphs have blank move columns.

Software from the graph analysis project retains its [MIT notice](LICENSE).
