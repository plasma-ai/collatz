---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence
desc: |
  Machine evidence for L31: the exact orbit algebra, golden-mean
  ceiling, de-logarithmed floor chain, and growth envelope at every
  C-step before arrival at 1 of exhaustive and large-starter sweeps
  with the rho closed form; tightness witnesses; the convergent 1/3
  tail; the exact C/T recoding ledger with the interpolation gap;
  the 0-run/valuation identity; the cycle facts with the reversed
  3n-1 comparisons; and the integer power certificates behind every
  constant, including the rigidity room 2^60 > 6^23.
tags: []
sources: []
created: 2026-07-23T20:26:55Z
updated: 2026-10-07T22:43:31Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions/evidence

[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|..]]

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py|main.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/_index|verify/]]: Independent verification records for L31: three fresh-context
refutation-charge whole-claim reviews, each with its report (verdict
refutation-failed), runnable legs and grade (PASS, tier 1 asserted).
refutation_review_3/ covers the statement as corrected on 2026-10-07 and
is the record the card's tier 1 cites; refutation_review/ (2026-09-18) and
refutation_review_2/ (2026-10-07) cover the statement as it stood before
those corrections. Tier 2 not in question.

***

`main.py` (exact integer and Fraction arithmetic, deterministic,
exit 0 = green; `--quick` ~0.5 s, full ~3 s) checks, in order: the
integer power certificates behind every constant in the statement —
the rigidity room 2^60 > 6^23 digit-exact with 23/60 - 1/3 = 1/20,
the threshold comparisons 6 < 8, 24 > 20, 20/3 > 6, and the quoted
five-digit decimal truncations of log2/log6, log2/log3, log2/log10,
log2/log(20/3), each certified by a 10^5-denominator integer power
comparison; the cycle facts of (iii)(d)/(vi) (trivial-cycle equation
n_0 (2^e - 3^a) = rho_p = 1, the reversed 3n-1 comparisons
6^2 > 2^5 and 6^7 > 2^18 on the two known nontrivial positive 3n-1
cycles (through 5 and 17) enumerated and closed, the 5n+1 floor
8 < 10); the tightness witnesses (floor-chain equality at powers of two, envelope equality
at n_0 = 1, ceiling attained by 2^30 - 1 with itinerary (10)^30);
the convergent tail |3 a(k) - k| bounded (alpha_k -> 1/3 exactly;
quick 200 starters, full 500, plus records); the 0-run/valuation
identity of (v)(a) (quick n <= 500, full n <= 2000, plus records,
400 steps); the exact-Fraction recoding ledger of (iii)(e) —
k(m) = m + b(m), C^{k(m)} = T^m, a(k(m)) = b(m),
alpha = beta/(1 + beta), interpolation gap <= 2/k (quick 800
starters x 60 T-steps, full 3000 x 120, plus records and
2^100 + 27); and the orbit sweeps checking (i), (iii)(a), the
de-logarithmed (iii)(b) chain n_0 8^{a(k)} >= 2^k, and the
de-logarithmed envelope n_k^2 <= n_0^2 2^{k+3} at every C-step
before arrival at 1 (the arrival step itself is not checked), with
the rho closed form matched at orbit end (quick: n_0 <= 3000
full orbits + 10 deterministic 128-bit starters x 200 steps; full:
n_0 <= 20000 + the six path records + 50 x 400). The asymptotic
clauses over divergent orbits have no computational instances — no
divergent orbit is available, conjecturally none exists; the checks
pin every finite and pointwise ingredient the proofs stand on.

On 2026-10-07 this page's cycle descriptor was corrected from "the two
known positive 3n-1 cycles" to "the two known nontrivial positive 3n-1
cycles" (three positive 3n-1 cycles are known, through 1, 5 and 17;
Finding 2 of `verify/refutation_review/`), and "at every C-step" was
qualified to the steps before arrival at 1 (Finding 1 of the same
record); the docstring of `main.py` still carries the uncorrected
cycle descriptor.
