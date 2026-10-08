---
name: theory/g0_cycles/L4_conditional_cycle_length_floor/_proof
desc: |
  Proof of L4: the floor arithmetic reducing the Barina hypothesis
  to Corollary 29's premise, the exact external-input pins with the
  version reconciliation, and the m-vs-K correction.
tags: []
sources: []
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T20:20:51Z
---

# theory/g0_cycles/L4_conditional_cycle_length_floor/_proof

[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|..]]

***

Conventions: shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd).
Hercher's "Collatz operator C" is this shortcut map (Hercher's Definition 1:
(3n+1)/2 on odds); Hercher's K counts the odd members of a cycle, which by
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] is the same count in the
charter-map convention. Hercher's X_0 denotes the largest number for which
it is known that every positive integer n ≤ X_0 has an orbit reaching
the trivial cycle (Hercher's Definition 4).

## External inputs (exact, from the primary sources)

**Version pin.** Hercher's paper exists in two diverging texts: **[H]**
= arXiv:2201.00406v3 and **[HJ]** = the published version of record,
J. Integer Sequences 26 (2023), Article 23.3.5. They diverge on
load-bearing constants; [HJ] is taken as the version of record and
[H] deltas are noted per statement. Both texts were read and the
constants below cross-checked against each; two independent
extractions of the published PDF agree on all loci quoted here
(Definition 4, Corollary 19, Corollary 24 Table 1, Theorem 23
preamble, Corollary 29).

- **Definition 4** (X_0 as above): [HJ] gives X_0 = 695·2^60; [H] v3
  gives X_0 = 704·2^60. Both cite Barina's project page.
- **Theorem 23** (main): "There is no m-cycle with m ≤ 91." The proof
  preamble runs at the Definition-4 floor ([HJ]: 695·2^60; [H]:
  704·2^60) with identical printed iteration rounds in both texts, so
  the theorem is version-stable. The iteration uses Hercher's Theorem 21
  and Lemma 22 plus the Simons–de Weger ceiling K < 1.4784·m·δ^m
  (δ = log_2 3) — Simons–de Weger's Main Theorem 3, part (d), stated
  for 91 ≤ m ≤ 515619 with different constants outside that range: a
  family of range-limited ceilings, not one universal-in-m
  inequality.
- **Corollary 19** (version-divergent): [HJ] uses threshold
  X_0 ≥ 695·2^60 with constant (7/5)·m/(695·2^60) and a C++ case
  analysis over up to 36 consecutive summands; [H] v3 uses 704·2^60,
  constant m/(704·2^60) (no 7/5), 60 summands — v3's constant is
  ≈ 1.42× stronger. Not consumed by this claim: the K-threshold legs
  do not use it, and in v3 Theorem 23's printed iteration cites
  Theorem 21, whose proof names Corollary 19 only for the case
  m2 = 0, which no round reaches (every round has m2 ≥ 47); the
  rounds ran in a Sagemath worksheet (v3, pages 3-4).
- **Corollary 24, Table 1** (K lower bounds per m-range at the
  Definition-4 floor): the last row — for all m, K > 7.20·10^10 — is
  identical in both versions. The intermediate m-thresholds differ
  (e.g. K > 1.37·10^11 holds for m ≤ 9.46·10^9 in [HJ] vs
  m ≤ 1.34·10^10 in v3); any citation of an intermediate row must
  name the version. This claim consumes only the version-stable
  all-m row.
- **Corollary 29** (identical in both versions, verbatim): *"If
  X_0 ≥ 1536·2^60 = 3·2^69 then every nontrivial cycle contains at
  least K > 1.375·10^11 odd numbers."* Its proof is a C++ computation
  (stated in the proof as five weeks on one machine) refining Hercher's
  Lemma-26 case analysis; the code is public on the journal's article
  page. As a certifier the published program is defective — a
  shared-variable race on the holdout count (one-sided-unsound: a
  real holdout can be masked by interleaving) and prune decisions in
  uncontrolled double-precision arithmetic (no directed rounding).
  These are extraction observations, not a refutation; no cheap
  certificate exists, and a hardened re-execution is the only
  independent path (see the doors).
- **Remark 31**: all results in the paper except Corollaries 19, 24,
  29 need only X_0 > 765 (identical in both versions).

**The Barina floor [B25].** Barina, "Improved verification limit for
the convergence of the Collatz conjecture", J. Supercomputing 81:810
(2025), open access, states the 2^71 limit in print (Section 6); the
project page carries the run record, and the code is released with a
pinned commit. Semantics: the published claims are phrased as
*convergence to 1*, but the per-number machine certificate is
*falls-below-start* (the verification loop stops when the orbit drops
below its start, sweeping ascending). Falls-below-start for all
n ≤ X_0 implies converges-to-1 for all n ≤ X_0 by strong induction —
and for this claim the weaker form already suffices directly: a
nontrivial cycle with minimum element x ≤ X_0 has an orbit that never
falls below x, contradicting the falls-below-start certificate at x
(no induction needed).

## Claim and derivation

**Hypothesis H:** every positive integer n < 2^71 has a T-orbit
reaching 1 (the Barina floor).

**Claim:** under H and Corollary 29's computation, every nontrivial
positive T-cycle contains K > 1.375·10^11 odd elements; equivalently
(by [[theory/g0_cycles/L1_cycle_bijection/_index|L1]], which preserves odd
elements) every nontrivial positive charter-map cycle does.

*Derivation.* H gives X_0 ≥ 2^71 − 1 in the sense of Definition 4.
Since 1536·2^60 = 3·2^69 and 2^71 − 1 − 3·2^69 = 512·2^60 − 1 > 0,
the hypothesis of Corollary 29 holds, and its conclusion is the
claim. ∎

A consistency observation that de-risks the hypothesis side: the
verification project's *previous* published milestone — all n below
1.5·2^70 — is exactly 3·2^69, Corollary 29's threshold on the nose
(3·2^69 itself is even and halves into the covered range, so that
milestone gives X_0 ≥ 3·2^69 in the sense of Definition 4). So
the conclusion was already supported at the floor preceding H; the 2^71
record supplies a factor-4/3 margin over the threshold rather than
first reaching it, and a retreat from the newest record to the prior
milestone would not surrender the claim.

This improves the previous unconditional bound K > 7.20·10^10
(Corollary 24's all-m row, identical in both versions, evaluated at
the Definition-4 floor) by a factor ≈ 1.9. The claim itself rests
only on version-stable statements.

## The m-vs-K correction

A common misreading summarizes the 3·2^69 premise as making "the next
m-increment" free. The primary source says otherwise:

1. **What 3·2^69 buys is the next K-threshold** (odd-members lower
   bound 7.2·10^10 → 1.375·10^11, Corollary 29), *not* m ≥ 93. The
   K-thresholds are determined by the continued-fraction structure of
   log_2 3 (the Lemma-22 interval arguments); 1.375·10^11 is the next
   threshold reachable — Theorem 27 cut the X_0 needed for it from
   3781·2^60 to 2836·2^60, and Corollary 29's computation cut it to
   1536·2^60 (Hercher's Remark 28).
2. **m ≥ 92 (Theorem 23) is unconditional on its stated input and
   version-stable**: both preamble floors (695·2^60 and 704·2^60) are
   below 2^71, so the theorem stands a fortiori under H.
3. **m ≥ 93 is not free.** It would require re-running Theorem 23's
   iteration (Theorem 21 + Lemma-22 continued-fraction steps) at
   X_0 = 2^71 and beating the Simons–de Weger ceiling at m = 92
   (inside Theorem 3(d)'s stated range), i.e.
   K < 1.4784·92·δ^92 ≈ 3.4·10^20. Hercher's final
   iterate at m ≤ 91 reached K > 7.94·10^21 — an order of magnitude
   above the m = 92 target — so the push looked plausible; the re-run
   was in fact performed and the iteration *stalls* at m = 92 even at
   X_0 = 2^71 − 1 (fixpoint K ≈ 2.056·10^20, a factor ≈ 1.7 below the
   ceiling) — see L119, the Hercher ladder stall. The correction and
   the stall together pin the published frontier m ≤ 91 as the
   mechanism's exact boundary at floors through 2^73 − 1 (L119), not
   a scope choice.

## Dependency notes

- Two-source chain: Corollary 29 (its own multi-week computation
  independently reproduced by nobody; certifier defects as recorded
  above) + the Barina floor (published open access; machine
  certificate semantics as pinned above). The registry statement
  covers the conditional implication only, with exactly this risk
  named; any consumer of K > 1.375·10^11 carries the provenance note
  until a hardened run exists.
- A printed middle inequality in Hercher's Theorem 21 is false for
  l ≥ 2 and was repaired as Theorem 21' — L183, the Hercher Thm 21'
  repair. The machine-checked consumer map there shows Corollary 29
  does NOT consume Theorem 21, so the K-threshold leg is unaffected
  by that repair. The m ≥ 92 clause is different: Theorem 23's
  iteration does consume Theorem 21, and L183's consumer map covers
  Theorem 23 — the clause stands on the repaired Theorem 21', so
  L183 is a genuine dependency of this claim.
- The "m ≥ 93 is not free" clause is proved by the performed re-run
  that stalls at m = 92 (L119, the Hercher ladder stall) — the
  continued-fraction argument alone would give only "not automatic";
  the stall is consumed, so L119 is a genuine dependency of this
  claim.
- The audit discipline "finite verification cited as no more than
  base-case coverage" is respected: H is used only as the exact
  hypothesis X_0 ≥ 3·2^69 of a published reduction, never as evidence
  about all integers.
