# [Same local scores, different expansion](paper.pdf)

Anthony W. Jung · December 22, 2026 · [Family 003](../../CONTENTS.md#family-003) · Version 1

**Question posed here.** Given an unlabeled multiset of induced
neighborhoods around edges, including the complete first-step SDRF gain
profile at each edge, can one estimate conductance up to a constant factor?

**No.** Two signed lifts of the same augmented incidence graph give the
same records. In one family conductance tends to zero and in the other to
one half. This says nothing about a method that sees the full labeled
adjacency or observes later edits.

![A small example, contracting each five-cycle](build/source/lifts.png)

### The pair at p = 67

| Quantity | Sparse cut | Well connected |
|:--|--:|--:|
| Vertices | 17,956 | 17,956 |
| Edges of curvature −130/69 | 601,526 | 601,526 |
| Edges of curvature 0 | 17,956 | 17,956 |
| Legal additions at a weakest edge | 4,758 | 4,758 |
| Best target gain | 101/2415 | 101/2415 |
| Normalized gap (numerical) | 0.0004202564 | 0.6083938507 |
| Conductance (proved) | ≤ 1/4623 | ≥ $(67-9\sqrt8)/138$ |

**Sources and limits.** The construction uses a
[biaffine plane](https://arxiv.org/pdf/1706.06583#page=3) and
[signed graph lifts](https://arxiv.org/abs/math/0312022).
[Expander Graph Propagation, `4](https://arxiv.org/pdf/2210.02997#page=6)
already discusses negative curvature on expanders. The added restriction
here is matching the entire local record. This does not contradict
[Topping et al., Theorem 4](https://arxiv.org/pdf/2111.14522#page=5),
which bounds average two-layer sensitivity, not global conductance.

**Evidence.** [Proof](paper.pdf) · [Numerical checks and local enumeration](../../verification/graph-rewiring/twins.py).
The asymptotic statement is a written proof. Numerical experiments use
$p=5,17,67$.

## Build

From this directory with [Tectonic](https://tectonic-typesetting.github.io/)
(tested with 0.16.9), compile the [source](build/source/paper.tex):

```sh
tectonic -o . build/source/paper.tex
```

## Citation

```bibtex
@misc{Jung:Falsifiers003,
  author = {Jung, Anthony W.},
  title = {Same local scores, different expansion},
  year = {2026},
  month = dec,
  note = {Falsifiers, family 003, version 1. AI-assisted research note},
  url = {https://github.com/anthony0727/falsifiers/blob/main/preprints/Same-local-scores-different-expansion-December-22-2026/paper.pdf}
}
```

## Versions

- **2026-12-22 · v1.** Initial public release. [Collection history](../../history.md).
