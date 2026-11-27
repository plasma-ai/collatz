---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence
title: "Evidence for full source payment"
desc: "Exact guarded-return, fixed-family rank, normalization and polynomial-cancellation checks."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# Evidence for full source payment

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/main.py
```

This entry point runs the full declared checks for L11928–L11933. It uses
the existing source-switching evidence helpers by repository paths resolved
from `__file__`; it has no dependency on a working directory, private files,
or discovery output. Expected runtime is under a few minutes. All required
arithmetic is integer, `Fraction`, or exact SymPy polynomial arithmetic.
The shared `Checker` failure guards remain active under Python optimization.
No quick mode or cached success certificate substitutes for the checks.

The helpers live in the parent source-switching argument's `evidence/util/`:

- `full_return_payment.py` reconstructs the retained 7603-bit physical source,
  every original valuation and five filter, all A landings at both K and C,
  the exact transported debt a^2*K/[b*(3a-2b)], and the nonintegral result
  of erasing it.
- `paid_return_lattice.py` checks the actual-C four-return omitted-lattice
  counterpath, the closed 25-return changed-offset denominator-101 control,
  the exact digit-run formula on the physical fixture, all 24 transient
  rays and four periodic controls, the whole-lap pure-multiplication error,
  and all 456 declared positive balanced adjacent-run schedules.
- `word_content.py` checks the structural/numerical factorization and word
  period for all 1022 nonempty words of lengths one through nine at exponent
  pairs (3,5),(8,13),(266,422). It checks the primitive 30-letter Phi_6
  cancellation and the compressed actual-slope numerical-cancellation
  witness by exact formulas without expanding the astronomical word.
- `periodic_coincidence.py` checks 1269 positive-word/radius pairs, for
  lengths at most eight and radii m-1,2m,3m, plus four changed-offset
  periodic violations of the proposed bound at larger radii.
- `paid_source_rank.py` checks 1755 full two-run gcds; 351 fully reduced
  adjacent-reference prices at ordinary changed offsets and odd scales;
  456 mixed periodic controls; 220 finite-context lattice conditions on
  the physical source; both actual-source rank counterexamples; all
  24 retained transient rays with 38 eligible local rank checks; and all
  68 retained native persistence checks. The sharp general affine control
  4 -> 5 -> 4 at normalized range 7=3+4 is retained.

The source-switching asset `evidence/assets/induced_return_source.json`
contains the original physical finite source used by L11927. The additional
`evidence/assets/paid_finite_source.json` contains the exact reduced source,
complete window, source position, primitive offset and sole scale for the
5489-bit witness. The program reconstructs that source from the complete
CRT conditions, checks its positive physical u, original valuations and
full endpoint bounds, and compares the integer with the asset. It does not
write or modify the accepted witness while checking it. The reported rank
bit lengths are descriptive; strict comparisons use the full integers.

**Scope.** These checks validate formulas and the stated finite witnesses.
The unbounded proofs are in the claim proof pages. No finite pass proves
ordinary exclusion for all words, a universal source lifetime, or a paid
rank on every actual fixed-radius zero-source path. The finite physical
fixtures are complete asymmetric contexts, not cycles or fixed-radius
counterexamples. All results remain author-recorded tier 0.
