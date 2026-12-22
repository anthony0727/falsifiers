# Adding a result

1. **Identify the target.** Cite the exact version, page, statement and hypotheses.
   Distinguish a published theorem, a likely typo, an informal claim, and a conjecture
   introduced here. For a proposed conjecture, say what would refute it.
2. **Give the decisive example.** Show the input, verify the hypotheses, compute the
   claimed value and compare it with the witness. For a negative search, give the
   search space and limits. Do not equate a finite check with a proof.
3. **Assign a stable family number.** Related arguments may share a family. Append a
   new number in [CONTENTS.md](CONTENTS.md) for a distinct question. Never renumber
   earlier families. Keep the heading `## Family NNN` so inbound links still work.
4. **Package the note.** Use `preprints/Short-descriptive-title-Month-D-YYYY/` with
   `paper.pdf`, `build/source/paper.tex` and any figure assets. The folder README
   should contain the result, scope, author and date, version, evidence, citation,
   source references and exact build command. The directory name is a permanent link.
5. **Ship evidence.** Put standalone code, pinned dependencies and expected outputs
   under `verification/`. A fresh clone must work without private imports or credentials.
   Place proof-assistant artifacts in `lean/` and document the exact theorem proved,
   toolchain, axioms and any remaining human argument.
6. **Publish the revision.** Update the index, `overview.tex`, `overview.pdf` and
   `history.md`. Build the overview with `tectonic overview.tex`. Check all links and
   re-run the advertised commands. Preserve previous editions via commit links.
   If a claim fails, record the precise gap and narrow or withdraw the claim.

For corrections, an issue with a specific formula, counterexample or failing command is enough.
