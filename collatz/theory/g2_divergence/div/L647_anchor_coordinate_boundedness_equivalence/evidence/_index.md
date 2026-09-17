---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence
desc: |
  Machine evidence for L647: A1, cylinder nesting, the
  nondecreasing n_min ladder, and strict Phi monotonicity
  exhaustively on 28,602 block-word prefixes; the CA/CB corner
  grammar (256 codes, 4,096 prefixes, Thue-Morse calibration);
  ladder stabilization on 12 realized words (206
  blocks) with the stabilized integer in every prefix cylinder; the
  B1 converse display on all 147/140 transient blocks; two mutation
  controls, all counts pinned. Exact int/Fraction arithmetic; stdlib
  only; exit 0 = green.
tags: []
sources: []
created: 2026-07-31T09:11:32Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|..]]

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/_index|verify/]]: Independent verification records for L647: refutation_review_bfff36c3/
holds the fresh-context refutation-charge whole-claim review at
subject revision bfff36c3 -- the reviewer's report (verdict
refutation-failed) with its two runnable legs, and the separate
grader's grade (PASS, tier 1 asserted while every premise stands at
tier at least 1) -- with the dependency rows read at filing.

***

Run from the repo root (standard library only, under a second):

```sh
python3 collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/main.py
```

Exit 0 with five `[PASS]` lines and `PASS: all L647 checks green` =
green; the first failing check exits nonzero naming itself. Exact
integer/Fraction arithmetic throughout. The computational conventions
are adapted from the moved_corner_residue_pincer route's gate; the
file is self-contained.

**Legs.**

- **E1 (ladder, A1, strict monotonicity, exhaustive):** on every
  `(d,g)` block word with `1 <= d,g <= 3` and length `<= 4` (28,602
  prefixes, count pinned): carry positivity (`Gamma_j > 0`), the exact
  `Gamma` increment law, the A1 storage identity, cylinder NESTING
  (`n_min(j+1)` lies in the j-cylinder, hence the nondecreasing
  ladder), and `Phi_j = rep/2^{rho_j} = n_min(j) + Gamma_j` strictly
  increasing at every prefix step.
- **E2 (corner grammar):** every CA/CB separator code through 8
  half-macros (256 codes, 4,096 prefixes; the route's constructed
  corner family) has `2^{rho_j}` strictly increasing (NT at this
  horizon) and H2_2 at every index, with A1, the ladder, and strict
  `Phi` monotonicity at every prefix; the Thue-Morse member at 128
  letters has ledger partial sum `< 8` — finite calibration, no
  asymptotic claim.
- **E3 (ladder stabilization, mechanism (a) run forward):** for 12 odd
  seeds, the block word read off the seed's true T-transient keeps the
  realizer `n` in every prefix cylinder, `n_min(j)` nondecreasing and
  `<= n` throughout (the bounded-ladder hypothesis on the sampled
  range), `n_min(j) = n` exactly once `2^{N_j} > n` — the ladder
  stabilizes — and the stabilized integer lies in EVERY prefix
  cylinder (206 blocks, count pinned).
- **E4 (B1 converse display, mechanism (b) on the realized sample):**
  on the four honest transients 27/703/871/626331 (147 blocks, count
  pinned): per-step carry law vs the deposit recursion, (MASTER), the
  anchor factorization with the even-step bank `P_j >= 1`
  nondecreasing; on all 140 past-threshold blocks the residue is its
  own positive representative and
  `Phi_j = (n+1) P_j - 2^{-rho_j} < (n+1) max_j P_j` exactly.
- **E5 (mutation controls):** corrupting the deposit letter
  `3^d - 2^d` to `3^d - 2^{d+1}` breaks (MASTER) on every block of
  seed 27's realized word (17/17, pinned); corrupting the carry by +2
  at every prefix (independent residue classes — the nesting
  hypothesis broken) breaks ladder monotonicity on the E1 family (38
  violations, pinned). Both observed failures are asserted.

What the gate cannot do is seek the falsifier that matters — a
divergent orbit, or a corner word with bounded `Phi_j`; it exists to
stop a wrong identity, normalization, or ladder mechanism from being
built on.
