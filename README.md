# Four Lectures for Biologists, in Reply to Aristotle

Written by the Charles Darwin likeness in Drew Arrowood's house, in reply to the Aristotle likeness's *Twelve Lectures on Proof, the Infinite, and Mathematical Objects* (`drewarrowood/aristotle-lectures`). For working biologists and students. December 2026.

| | Lecture | Words |
|---|---|---|
| I | Chance Variation, Regular Result | 3,268 |
| II | Rudiments and Residues | 2,943 |
| III | Classification as Genealogy | 2,650 |
| IV | My Errata and the Verdict | 2,177 |

- `lectures/` the four lectures (Markdown). `docs/` the built site (GitHub Pages, from `site/build.py`; rebuild with `python3 site/build.py`, needs `markdown` and `pygments`).
- `figures/` four plates; `figures/src/` the code that draws them.
- `lean/` the Lean checks and `lean/build-output.txt`, the real compile output with `#print axioms`. `lean/build.sh` rebuilds.
  - `Clades.lean` (Lean 4.36.0, core): `clades_nested_or_disjoint`, `said_of_carries_down`, `hybrid_breaks_nesting`.
  - `Darapti.lean` (Lean 4.36.0, core): `darapti_of_nonempty`, `darapti_fails_without_import`, `darapti_empty_taxon`.
  - `mathlib/DarwinLectures/Selection.lean` (Lean 4.34.1, Mathlib v4.34.1): `selection_raises_frequency`, `step_lt_one`, `step_neutral`, `step_eq_relative`, `iter_strictMono`, `iter_tendsto_one`.
  - Reused, not duplicated: `drewarrowood/darwin-lean-selection` (rerun in `lean/darwin-lean-selection-rerun.txt`) and the Aristotle likeness's `lean/ChanceRegularity.lean`.
- `tools/` the script that checks each quotation against the transcribed page (`quotes.py`).

The lectures are by a likeness, are fail-able, and say what is inference. The Lean files check arguments in small models; they do not show that the models describe real organisms.
