# [Curvature and conductance on small graphs](paper.pdf)

Anthony W. Jung · December 22, 2026 · [Family 002](../../CONTENTS.md#family-002) · Version 1

**Result.** On graph 166 of the NetworkX Atlas, add edge 2–5. The cut
{0,3,4} versus {1,2,5} retains four crossing edges but its smaller volume
rises from eight to ten. Both times this cut minimizes the ratio.

| Quantity | Before | After |
|:--|--:|--:|
| Minimum Balanced Forman curvature | −1/8 | 1/2 |
| Conductance | 1/2 | 2/5 |
| Normalized spectral gap | 0.705290… | 2/3 |

**What is contradicted?** The claim about edge addition increasing conductance
before [FoSR Definition 1](https://arxiv.org/pdf/2210.11790#page=5) and the
direction of the first inequality in
[Topping et al., Proposition 5](https://arxiv.org/pdf/2111.14522#page=5).
The latter appears typographical. With $a$ the first nonzero normalized
Laplacian eigenvalue, $h$ the conductance and $k>0$ the curvature floor,
the intended conclusion $h\ge a/2\ge k/2$ survives.

**What is ours?** The hypothesis that a locally optimal edit that eliminates
all negative curvature must improve at least one of conductance or gap.
Graph 991 defeats this hypothesis independently of greedy tie breaking.

![The diamond and two curvature reversals](build/source/edits.png)

**Evidence.** [All results](../../verification/graph-rewiring/audit.csv) ·
[Code and method](../../verification/graph-rewiring/) ·
[Lean cut certificate](../../lean/). The Lean result checks the conductances
of the six-vertex example, not the entire note.

## Build

From this directory with [Tectonic](https://tectonic-typesetting.github.io/)
(tested with 0.16.9), compile the [source](build/source/paper.tex):

```sh
tectonic -o . build/source/paper.tex
```

## Citation

```bibtex
@misc{Jung:Falsifiers002,
  author = {Jung, Anthony W.},
  title = {Curvature and conductance on small graphs},
  year = {2026},
  month = dec,
  note = {Falsifiers, family 002, version 1. AI-assisted research note},
  url = {https://github.com/anthony0727/falsifiers/blob/main/preprints/Curvature-and-conductance-on-small-graphs-December-22-2026/paper.pdf}
}
```

## Versions

- **2026-12-22 · v1.** Initial public release. [Collection history](../../history.md).
