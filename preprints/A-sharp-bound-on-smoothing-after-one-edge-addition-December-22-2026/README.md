# [A sharp bound on smoothing after one edge addition](paper.pdf)

Anthony W. Jung · December 22, 2026 · [Family 001](../../CONTENTS.md#family-001) · Version 1

**Result.** A square with a new diagonal rules out [FoSR Theorem 3](https://arxiv.org/pdf/2210.11790#page=5)
as written. Its proposed interval includes 4/5, but the largest attainable
smoothing rate is **3/4**. The statement concerns a linear layer and the
specific ratio of suprema in Definition 2, not trained GNN accuracy.

### Why changing the weights cannot rescue this example

Let $a$ and $b$ denote the smallest positive and largest normalized Laplacian
eigenvalues of the output graph. A finite smoothing rate requires the layer
to preserve the zero-energy subspace: adding any multiple of a zero-energy
input leaves the denominator of the energy quotient unchanged. Unless the
fraction of newly added edges is constant across vertices, this forces the
old and new weight matrices to agree.

Each eigenmode then sees an affine matrix function $F(t)$. Interpolation gives
$F(0)=(bF(a)-aF(b))/(b-a)$ for $a<b$. Bounding its norm by the two endpoints
gives the sharp ceiling $2a/(a+b)$. The construction $I-2L/(a+b)$ attains it.
The diamond has $a=1$ and $b=5/3$. See the [proof](paper.pdf#page=2) for
arbitrary feature width and the equal-eigenvalue case.

**Sources.** Karhadkar, Banerjee and Montúfar,
[FoSR, Theorem 3 and the step before Eq. 2](https://arxiv.org/pdf/2210.11790#page=5)
([conference copy](https://par.nsf.gov/servlets/purl/10399584#page=5)).
The scalar balancing step also occurs in
[Xiao and Boyd, Eq. 23](https://web.stanford.edu/~boyd/papers/pdf/fastavg.pdf#page=6).

**Evidence.** [Graph spectra and witnesses](../../verification/graph-rewiring/).
The matrix argument is a written proof, not a Lean formalization.

## Build

From this directory with [Tectonic](https://tectonic-typesetting.github.io/)
(tested with 0.16.9), compile the [source](build/source/paper.tex):

```sh
tectonic -o . build/source/paper.tex
```

## Citation

```bibtex
@misc{Jung:Falsifiers001,
  author = {Jung, Anthony W.},
  title = {A sharp bound on smoothing after one edge addition},
  year = {2026},
  month = dec,
  note = {Falsifiers, family 001, version 1. AI-assisted research note},
  url = {https://github.com/anthony0727/falsifiers/blob/main/preprints/A-sharp-bound-on-smoothing-after-one-edge-addition-December-22-2026/paper.pdf}
}
```

## Versions

- **2026-12-22 · v1.** Initial public release. [Collection history](../../history.md).
