---
name: research/g0_cycles/nonaffine_words/phase_certificates/evidence
desc: "Exact integer replay of phase-pair and sparse-combination failures, successful repairs, boundary identities and anchors."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/evidence

[[research/g0_cycles/nonaffine_words/phase_certificates/_index|..]]

[[research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py|main.py]]: ...

***

Run from the repository root:

`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`

The default check is complete for the stated finite domains and takes
several minutes. It uses repository Python and a `c++` compiler supporting
C++17 and 128-bit integer extensions, such as Clang or GCC. It compiles
`util/trinomial.cpp` into ignored `output/`. All other arithmetic is Python
integer arithmetic. The prescribed paired word is reconstructed by the
retained `phase_admission/evidence/util/core.py` helper. No private path,
network service, optimization solver or external logarithmic estimate is used.
All failures exit nonzero, including under Python optimization mode.

The literal assets are binary words of counts (15601,24727), obtained by
count-preserving edits. Their role is as witnesses; the discovery searches
and their success logs are not premises. The entry point checks their domain,
primitivity from coprime counts, native reconstruction, normalized floors,
the specified edits between the last three words, and all required absence
and success assertions. It reads no cached summary.

The finite obligations are:

- Four complete pair counterexamples, using the exact binary valuation
  formulas and integer context/distance thresholds.
- Complete signed unit-trinomial absence for the unit-trinomial witness,
  and all three odd-sum coefficient classes with magnitudes one or two
  for the small-weight witness. The written finite reduction establishes
  why the candidate scans cover the whole domain.
- Three trie implementations of coefficient choices compared with brute
  force on 60 small words each; 1320 small words for 33000 balanced-unit
  identities and 21018 variable-clock transports.
- Explicit weighted and five-term strict certificates, cell intersections
  among the 64 lowest phases, 169 two-prime choices at the large minimum,
  and the residue recurrence with its retained forcing lift.
- The original period-31202 anchored exclusion by integer cross-multiplication,
  1780560 local-anchor tests on the sign/multiplier controls and 6320 on
  the native G=5 control, plus the balanced-unit and transport controls.
- The small affine seed that merges into its source and the order-six
  prime-side counterexample to an unrestricted dismissal.

The [[research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction|finite reduction]] is part of the mathematical evidence, separately from code execution.
The infinite algebraic statements are proved on their claim pages; these
finite runs do not prove source coverage, a uniform sparse supplier, or L526.
No independent verification standing is inferred from this replay.

`assets/README.md` and `util/README.md` describe the files in those
folders.
