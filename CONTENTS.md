# Manuscript map

**3 manuscripts in 3 families.** [Overview PDF](overview.pdf) · [Verification index](verification/) · [Revision history](history.md)

## Family 001

**Spectral graph theory · Smoothing rates of linear relational layers**

### [A sharp bound on smoothing after one edge addition](preprints/A-sharp-bound-on-smoothing-after-one-edge-addition-December-22-2026/paper.pdf)

[FoSR, Theorem 3](https://arxiv.org/pdf/2210.11790#page=5) makes an existence claim over
arbitrary weights. For one newly added edge, the exact ceiling is
$2a/(a+b)$, where $a,b$ are the smallest positive and largest normalized
Laplacian eigenvalues. The proof rules out alternative weight matrices, not just
the particular construction in the paper. The smallest example featured here is
a four-vertex diamond.

[Manuscript and citation](preprints/A-sharp-bound-on-smoothing-after-one-edge-addition-December-22-2026/) · [Source](preprints/A-sharp-bound-on-smoothing-after-one-edge-addition-December-22-2026/build/source/paper.tex) · [Spectral checks](verification/graph-rewiring/)

## Family 002

**Graph curvature · Conductance under edge addition**

### [Curvature and conductance on small graphs](preprints/Curvature-and-conductance-on-small-graphs-December-22-2026/paper.pdf)

One edit changes the minimum curvature from $-1/8$ to $1/2$ while both
conductance and the normalized gap fall. The output also violates the first
inequality in [Topping et al., Proposition 5](https://arxiv.org/pdf/2111.14522#page=5)
as printed. The intended curvature lower bound survives. An exhaustive census
covers 994 connected simple graphs on 3–7 vertices, including 989 with legal additions.

[Manuscript and citation](preprints/Curvature-and-conductance-on-small-graphs-December-22-2026/) · [Source](preprints/Curvature-and-conductance-on-small-graphs-December-22-2026/build/source/paper.tex) · [Census](verification/graph-rewiring/audit.csv) · [Lean cut certificate](lean/Conductance.lean)

## Family 003

**Algebraic graph theory · Local observations versus global expansion**

### [Same local scores, different expansion](preprints/Same-local-scores-different-expansion-December-22-2026/paper.pdf)

The question is ours. We construct two signed lifts with indistinguishable
unlabeled, edge-rooted one-hop records. Every available local score and target gain
agrees, but the conductances tend to zero and one half respectively. On one pair
there are 619,482 edges per graph and the normalized gaps differ by a factor
of about 1,448. The result does not refute a bound on local two-layer derivatives.

[Manuscript and citation](preprints/Same-local-scores-different-expansion-December-22-2026/) · [Source](preprints/Same-local-scores-different-expansion-December-22-2026/build/source/paper.tex) · [Construction and checks](verification/graph-rewiring/twins.py)
