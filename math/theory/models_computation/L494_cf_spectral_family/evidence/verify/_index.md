---
name: theory/models_computation/L494_cf_spectral_family/evidence/verify
desc: |
  Second-route check for L494, preserved from the fresh-context
  adversarial verification round: independent CF digits, best
  approximations by exact multiplicative distance, characteristic
  polynomials by Berkowitz (a third route), own Sturm chains and
  primitivity certificates at every cell, envelope spot-verified
  beyond the grid, both shed-convention readings, next convergents
  53/84 and 28/65, and squarefreeness of every chi. Exit 0 = every
  boolean check in the preserved output true.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L494_cf_spectral_family/evidence/verify

[[theory/models_computation/L494_cf_spectral_family/evidence/_index|..]]

[[theory/models_computation/L494_cf_spectral_family/evidence/verify/l434.py|l434.py]]: ...

[[theory/models_computation/L494_cf_spectral_family/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `l434.py` was written by the fresh-context verifier
of the spectral band from the L494 statement text alone, completed
before any author surface -- _proof.md, evidence code, or outputs --
was opened, and is committed here verbatim. The verifier's freeze
record discloses one pre-exposure amendment: its dest-major norm leg
carried the reciprocal weight (p/(q-p) for (q-p)/p), diagnosed from
first principles when the leg failed at slopes other than 1/2 and
fixed without consulting any author code. The polynomial route is
genuinely third: Berkowitz, against the page evidence's
Bareiss-interpolation and Faddeev-LeVerrier routes.

**What it re-establishes.** CF digit prefixes and convergent lists for both m;
the second-kind best-approximation re-characterization by exact multiplicative
distance; per-cell characteristic polynomials identical entrywise-diffed,
Sturm-isolated dominant roots, and primitivity exponents; the strict envelope
with the norm mechanism spot-verified at heights 25 and 33 beyond the statement
grid; E-monotonicity; clause robustness under BOTH readings of the excess-0 shed
convention; the next-convergent extension (53/84, 28/65 at E = 16);
squarefreeness of chi at every cell (the datum recorded at the
[[research/models_computation/cf_spectral_family_l494/doors/factor_the_perron_polynomials/_index|factor_the_perron_polynomials]]
door); and three mutation probes.

**Preserved labels.** The preserved checker's internal `L434` labels
are the ledger id this claim carried when the checker was written (now
`L494`); the checks themselves are never edited under the verify-leg
law of `wiki/anatomy.md`, so the labels and the checker filenames are
preserved rather than rewritten.

**Running it.** `python3 run.py` (~31 s full grid; exact
integer/Fraction arithmetic in every verdict; exit 0 = green). The
preserved script prints one JSON result object and carries no exit
discipline of its own, so the wrapper parses the JSON and fails
unless every boolean-valued entry is true.
