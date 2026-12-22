# Falsifiers

A collection of mathematical claims put to the test. Each result identifies the precise
statement, gives a witness or a bound, and says which conclusions still hold.

**[Read the overview](overview.pdf)** · [Manuscript map](CONTENTS.md) · [Run the checks](verification/) · [History](history.md)

## First release

| Family | Question | Result |
|:--|:--|:--|
| [001 · Spectral graph theory](preprints/A-sharp-bound-on-smoothing-after-one-edge-addition-December-22-2026/) | Can one relational layer attain every smoothing rate promised by FoSR Theorem 3? | No. A square with one diagonal has a sharp ceiling of **3/4**, excluding the promised rate 4/5. |
| [002 · Graph curvature](preprints/Curvature-and-conductance-on-small-graphs-December-22-2026/) | Must conductance improve when an edge removes all negative curvature? | No. A six-vertex example drops from **1/2 to 2/5**. A separate printed inequality has its direction reversed. |
| [003 · Algebraic graph theory](preprints/Same-local-scores-different-expansion-December-22-2026/) | Do local curvature scores and first-step gains determine global expansion? | No. A matched pair has normalized spectral gaps **1,448× apart**. |

## Reading the evidence

The [catalogue](CONTENTS.md) groups related manuscripts under stable family numbers.
Each [preprint](preprints/) includes a PDF, source, build instructions and a citation.
The [verification directory](verification/) contains runnable checks and data.
The [Lean index](lean/) states exactly what has been machine-checked.

A counterexample to a theorem as written is different from a correction to a likely
typographical error. Both differ from rejecting a hypothesis proposed here.
None of the first three notes measures trained neural-network performance.

## Provenance and revisions

Maintained by Anthony W. Jung. The initial notes were developed with substantial
AI assistance in finding examples, deriving arguments, writing software and preparing
the manuscripts. They are research notes, not peer-reviewed articles or assertions of
priority. The catalogue format follows [OpenAI's math repository](https://github.com/openai/math);
this collection is independent.

[Open an issue](https://github.com/anthony0727/falsifiers/issues) with the family number
and the step or assumption in question. Corrections and withdrawals are recorded in
[history.md](history.md). See [adding a result](CONTRIBUTING.md) for the release format.
