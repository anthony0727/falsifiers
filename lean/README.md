# Lean verification

| Family | File | Statement checked |
|:--|:--|:--|
| [002](../CONTENTS.md#family-002) | [Conductance.lean](Conductance.lean) | Exact cut minima on the two explicitly listed six-vertex graphs, and their strict decrease. |

From the repository root with Elan installed:

```sh
cd lean
lean Conductance.lean
```

The [pinned toolchain](lean-toolchain) uses Lean's standard library only.
The declaration `Falsifiers.Atlas166.decrease` checks the effect of inserting
edge (2,5). Fixing vertex 5 outside the selected side leaves exactly 31
nonempty masks. The certificate uses integer cross multiplication, with
mask 25 representing {0,3,4}. It checks every denominator is positive and
that the witness attains each lower bound.

The proof uses `decide +kernel`. The final `#print axioms` reports
`propext`, `Classical.choice` and `Quot.sound`. It does **not** verify the
identification of the graph with its Atlas number, the interpretation of masks
as cuts, any curvature or eigenvalue calculation, or the other manuscripts.
No manuscript is claimed to be fully formalized.
