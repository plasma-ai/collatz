---
name: research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance
desc: |
  Dormant. The deterministic-emptiness program: Lemma C makes
  per-(p, N0) emptiness of the shared-suffix fooling web at bounded
  scales a finite exact computation; the recorded high-threshold
  census (N0 = 2^16, p = 5: 1058 of 1086 surviving scale pairs proven
  empty, 28 never completed, instrument needed an exact-arithmetic
  repair) awaits completion; the live target is proving the
  sign/range/domain emptiness mechanism unconditionally. Carries the
  refuted anti-equidistribution reading as a warning.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:23:11Z
updated: 2026-10-07T20:49:53Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Dormant** — the enumeration discipline is settled by
Lemma C; the census completion and the emptiness proof are unpushed.

**What Lemma C buys.** Corollaries C.1/C.2 of
[L347's proof page](../../../../../theory/models_computation/L347_automatic_certificate_kills/_proof.md) turn "the shared-suffix fooling web
at split p, threshold N0, scales k, k' <= kmax is empty" into a
FINITE exact-integer computation: enumerate divisibility events
q | RHS per scale pair, prune scale pairs whose exact Y-bound (sharp
register maxima cmax(k, a) = 2^{k-a} (3^a - 2^a)) falls below N0,
and run the per-solution domain checks on the survivors. No orbit
search, no depth bound.

**Recorded census status (honest).** In the construction record of
this claim, the census at N0 = 2^16, p = 5, kmax = 24 found ZERO
domain-valid solutions on 1044 + 14 = 1058 of the 1086
prune-surviving scale pairs; 28 large scale pairs (word-pair counts
near 10^9) never completed. The original enumerator's residue arrays
wrapped 64-bit integers at q above roughly 2^31.5 — it provably could
lose real solutions — and the completed verdicts rest on a corrected
exact-residue re-run. Any reuse of the instrument must (i) carry
exact big-integer residue arithmetic end to end, (ii) re-run the 28
outstanding scale pairs, and (iii) include a large-q positive control
(a planted divisibility event that the instrument must find).

**Warning: the refuted reading.** A "measured anti-equidistribution
of the 3x+1 registers" (equidistribution-expected mass around 2255
events against 0 observed) circulated in the construction record and
is REFUTED as stated: the expectation was a model artifact —
sign-blind (M is forced negative where 3^A > 2^K), uniform-Y, and
domain-blind, with roughly 845 of the expected mass sitting on scale
pairs that are DETERMINISTICALLY empty; the honest Cramer-style
prediction is near zero, and where real expected mass exists
(N0 = 64) the registers MATCH equidistribution. What survives is the
opposite and better phenomenon: the emptiness that keeps small
certificates consistent at high thresholds is largely
sign/range/domain-DETERMINISTIC.

**The live target.** Prove the emptiness mechanism unconditionally:
show that at high thresholds the register residues
3^{a'} c_w 2^{-k} + c_{w'} systematically miss the divisibility
windows mod q for the prune-surviving (near-convergent and mediant)
scales — e.g. q = 7551629537 at (K, A) = (38, 24). The analytic
object: Fourier coefficients of the register cascade mod q factor as
products of terms of the shape (1 + e_q(3^j 2^i))/2. Success makes
the per-(p, N0) finiteness/emptiness of the fooling web
unconditional on the covered scales — a provable mechanism FAVORING
certificate existence, replacing the dead "prove the avoidance"
thread. Recorded numeric context: under a survivor-restricted
equidistribution heuristic the conditional tail is finite with last
unit-mass scale K near 485 and negligible mass past 700.
