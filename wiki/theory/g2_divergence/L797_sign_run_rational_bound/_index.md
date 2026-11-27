---
name: theory/g2_divergence/L797_sign_run_rational_bound
desc: |
  L797 (relation-run bound at 128/243): if a +-1 series has a rational
  2-adic value u/v at alpha = 128/243, every right-maximal relation
  run of 2-adic leading valuation at most 6 obeys
  115*2^(7R+v_2(c_R))*128^(i_T) < W*243^(i_T)*(115|u|+243|v|). For
  sign runs: 7R - (i_0+k)log_2(243/128) < log_2(|u|+243|v|/115), so
  unbounded run scores of either sign force an irrational value.
  Proved, tier 1.
tags: []
sources: []
id: L797
statement: |
  Let a_j in {-1, 1} for j >= 0, alpha = 128/243, and let
  F_2 = sum_{j>=0} a_j alpha^j in Z_2 (convergent since |alpha|_2 = 2^-7).
  A relation run is given by integers 0 <= i_1 < ... < i_T, nonzero
  integers eps_1, ..., eps_T of weight W = sum_t |eps_t|, and an integer
  R >= 0 such that sum_t eps_t a_{i_t+m} = 0 for 0 <= m < R, while
  c_R := sum_t eps_t a_{i_t+R} is nonzero with v_2(c_R) <= 6 (automatic
  when W <= 127).
  (a) If F_2 = u/v with integers u, v and v != 0, then every relation
  run satisfies
  115 * 2^(7R + v_2(c_R)) * 128^(i_T) < W * 243^(i_T) * (115|u| + 243|v|).
  (b) A right-maximal sign run is given by sigma in {1, -1}, a shift
  k >= 1, a start i_0 >= 0 and a length R >= 0 with
  a_{i+k} = sigma a_i for i_0 <= i < i_0 + R and
  a_{i_0+R+k} != sigma a_{i_0+R}. If F_2 = u/v as in (a), every
  right-maximal sign run satisfies
  7R - (i_0 + k) log_2(243/128) < log_2(|u| + (243/115)|v|).
  (c) Consequently, if the scores 7R - (i_0 + k) log_2(243/128) of the
  right-maximal sign runs of a (both signs together) are unbounded above,
  then F_2 is irrational.
status: proved
tier: 1
lean: Collatz.L797.claim
depends_on: []
created: 2026-10-20T03:30:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L797_sign_run_rational_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L797_sign_run_rational_bound/_proof|_proof]]: Proof of L797: the peel w_j = v T_{sigma^j}(alpha) is an integer
sequence growing at most like (243/128)^j, a relation run makes a
weight-W combination of it have valuation v_2(v)+7R+v_2(c_R), and
the two facts give the displayed bound; sign runs are the case
T = 2, W = 2, v_2(c_R) = 1.

[[theory/g2_divergence/L797_sign_run_rational_bound/evidence/_index|evidence/]]: Evidence for L797 on rational instances: eventually periodic +-1
sequences with exact values u/v, exact peel integrality, the
valuation identity and bound on maximal positive two-term intervals
and seeded multi-term runs, a finite bit-length slack proxy, and
a corrupted value breaking integrality. Exit 0 = green.

***

**Significance.** The claim is a 2-adic irrationality criterion for the
`+-1` series `T_xi(z)` of the pair-balanced class at the point
`alpha = 128/243`, the series whose value
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|THEOREM U]]
ties to the seed of the depth germ `2 + mu(xi)`. A rational value pins the
peel integers `w_j = v T_{sigma^j xi}(alpha)` to an integer sequence that
grows at most like `(243/128)^j`; a run of length `R` makes a fixed small
combination of them divisible by `2^(7R)`, and the two facts clash once the
run is long relative to its position. With `sigma = 1` the runs are source
agreements; on the aperiodic pair-balanced stratum their scores are unbounded exactly
on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|the collision face]]
`{E = infinity}` (through its Propositions PB1 and PB3, as the lead below
shows), so clause (c) upgrades that face's non-realizability to
irrationality of the value. With `sigma = -1` the runs
are anti-agreements `xi_{i+k} = 1 - xi_i`, which are not equal factors of the
depth germ; the exclusion they give, and its placement off the collision
face, are developed on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/_index|the sign-run exclusion lead]].
Clause (a) is the same mechanism for any bounded-weight linear relation; it
is the peel form of the section 7b criterion (PH) of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|the steady-drift lead]],
without the logarithmic loss from the numerator norm.

**How to verify.** [_proof.md](_proof.md) proves (a) in four short steps
(integrality of the peel, its growth bound, the 2-adic valuation of the
relation combination, and the size comparison) and derives (b) and (c).
`evidence/main.py` tests the implication on eventually periodic sequences,
whose values are rational and computed exactly: it checks the 2-adic value,
the exact integrality of the peel, the valuation identity and the bound on
the enumerated maximal positive two-term intervals and seeded multi-term
runs, the sample's bit-length slack proxy, and that a corrupted value breaks
integrality. Run `uv run --no-sync python
wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/main.py`
from the repository root (a few seconds). Proper right-maximal suffixes
and zero-length runs are not enumerated; the slack diagnostic is a
difference of bit lengths, not an exact logarithm.

**Current standing.** Proved at tier 1, recording the independent
**refutation-failed** review of all clauses (a)--(c) and its separate
**PASS** grade on 2026-10-20. The independent reviewer and contract grader
used gpt-6-astra in distinct fresh contexts. The
[complete verification package](evidence/verify/_index.md) retains the
exact frozen subject, full reports, independent evidence and record-based
independence qualifications. The declaration named in the `lean:` field,
`Collatz.L797.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded: it rests on
the review and grade above. No project claim is consumed. The mathematical
result is credited to Plasma AI.

The frozen finite scanner-exhaustiveness and copied-flip coverage
assertions remain **refuted-as-stated**; these findings do not refute
clauses (a)--(c). The sample's exact minimum logarithmic slack is between
10 and 11 bits, while its bit-length proxy is 11. Later author coverage
wording and AP interval-storage corrections were disclosed but not
examined by the grader. They receive no independent verdict here.

This acceptance precedes the use of unchanged clause (c) in the separately
graded AC irrationality implication retained with
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|L798]].

**What this claim does not assert.** It says nothing about a sequence whose
run scores stay bounded, which includes almost every sequence for the
uniform measure; it is not an irrationality theorem for general `+-1`
series. It does not by itself exclude any integer realizer: that step needs
THEOREM U and the confinement lemma I.5/(0.1), both author-recorded
candidates on their research pages. No novelty is claimed: the mechanism is
the elementary one behind repetition bounds for expansions in a rational
base, and no literature search was made.

## Roadmap

- [x] Proof of (a)--(c), tier 1.
- [x] Whole-statement independent review and separate PASS grade, with
  the finite-evidence qualifications retained in the verification package.
- [ ] A general rational base `p^e/m` with `p` prime and `p` not dividing
  `m`: the same proof applies with `log_2(243/128)` replaced by the
  logarithm of the base's Archimedean size; not needed here.
