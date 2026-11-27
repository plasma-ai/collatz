---
name: research/g0_cycles/nonaffine_words/evidence
desc: "Exact replay of literal word transformations, small complete cells, and scoped failure witnesses."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:49:49Z
---

# research/g0_cycles/nonaffine_words/evidence

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/evidence/main.py
```

The full deterministic run uses Python integer and rational arithmetic,
the repository's `Checker`, and the installed SymPy package only for exact
integer polynomial resultants. Inputs are compact words and integer
parameters in `main.py`; `util/words.py` and `util/suppliers.py` implement
their arithmetic and finite constructions. No external files, private
state, cached success, or network access are needed. Failures return
nonzero even with optimization. Runtime is dominated by the two complete
composition cells, rather than the short trajectory certificates.

The checks cover the following mathematical data:

- Both height-three integer witnesses and every forward, inverse and
  literal row of the seven-move rational conductor-cancellation chain.
- The forcing-4759, ell=329 transfer which the whole-modulus order
  condition misses, with full literal orbits and original-rank decrease.
- All 817190 compositions in the forcing-13 (15,24) cell and all 5311735
  compositions in the forcing-5 (17,27) cell, with canonical necklace
  counts, literal integer phases and actual primitive roots.
- R4 formulas for r=0,...,100, both R3 formulas for r=1,...,100, and
  all 132 contextual R4 pairs r=1,...,11 and s=0,...,11. The written
  proofs carry the unbounded return-family conclusions.
- Compact saturation, proportional block, mechanical projection, norm,
  formal-return, clipping, prime-11, and maximum-increase counterexamples.
- Complete rational trajectories for the contextual seeds r=3,7,9,
  including the first hit, eventual cycle and both accumulated clocks.
  L2784's backward-literalness and invariant-defect arguments extend
  these finite certificates to every padding depth.
- The six bounded translation graphs, complete source-conditioned state
  intervals on four mixed rational sources, and full positive/minimum
  offset intervals at the nine stated slopes.
- Source-only adaptive searches on minus, multiplier-five, changed-forcing,
  and the prime-186793 controls. Accepted results are independently checked
  phase by phase, with one actual primitive target lap and decorated inverse
  equations. The forcing-13 common-target failure is checked separately.
- The exact prime and multiplicative order, every smaller possible
  p-retaining target count under the stated size bound, and the elementary
  ordinary floor through 37 used by the small-error rigidity proof.

These are author checks, not independent verification. They support the
exact finite statements in the
[[research/g0_cycles/nonaffine_words/_index|descent sketch]] and its linked
L2780-L2786 proofs. They do not establish unrestricted ordinary coverage,
nor promote those claims beyond tier 0. Large exploratory census counts
are not premises of the retained arguments.
