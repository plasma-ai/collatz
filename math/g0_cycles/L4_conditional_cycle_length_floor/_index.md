---
name: g0_cycles/L4_conditional_cycle_length_floor
desc: |
  L4 (conditional cycle length floor): conditional on BOTH the
  Barina 2^71 verification floor and Hercher's Corollary-29
  computation (program-reliance leg, certifier defects recorded), every
  nontrivial positive T-cycle contains K > 1.375*10^11 odd elements;
  previous unconditional bound K > 7.20*10^10. Carries the m-vs-K
  correction: the raised floor buys the next K-threshold, not the
  next m-increment. Proved (conditional implication only); map:
  shortcut T.
tags: []
sources:
  - https://arxiv.org/abs/2201.00406
  - https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf
  - https://pcbarina.fit.vutbr.cz/
  - https://doi.org/10.1007/s11227-025-07337-0
id: L4
statement: |
  Conditional, for the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd), on BOTH named computational inputs: (i) the Barina
  verification floor (every positive integer n < 2^71 has a T-orbit
  reaching 1) and (ii) Hercher's Corollary-29 computation (a
  program-trust leg: the published certifier has recorded defects,
  observations not refutation). Conclusion: every nontrivial
  positive T-cycle contains K > 1.375*10^11 odd elements;
  equivalently, via the odd-element-preserving bijection of L1,
  every nontrivial positive charter-map cycle does. Previous
  unconditional bound: K > 7.20*10^10. The m-vs-K correction is part
  of the claim's scope: the floor reduction to 3*2^69 buys the next
  K-threshold, NOT the next m-increment; m >= 92 (no m-cycle with
  m <= 91 local minima) is unconditional at the published floor and
  version-stable; m >= 93 is not free. [map: shortcut T]
status: proved
tier: 1
depends_on:
  - L1
  - L119
  - L183
created: 2026-07-23T17:05:00Z
updated: 2026-07-29T00:34:26Z
---

# g0_cycles/L4_conditional_cycle_length_floor

[[g0_cycles/_index|..]]

[[g0_cycles/L4_conditional_cycle_length_floor/_proof|_proof]]: Proof of L4: the
floor arithmetic reducing the Barina hypothesis to Corollary 29's premise, the
exact external-input pins with the version reconciliation, and the m-vs-K
correction.

[[g0_cycles/L4_conditional_cycle_length_floor/doors/_index|doors/]]: Doors of
L4: the hardened Corollary-29 re-execution (open; the only independent
discharge of the program-reliance leg), the next-m-increment push (walled: the
per-m iteration stalls at m = 92 even at the raised floor), and the
kernel-verified floor ladder (open: replace the program-reliance floor premise
with a kernel theorem).

[[g0_cycles/L4_conditional_cycle_length_floor/evidence/_index|evidence/]]:
Machine evidence for L4: exact floor arithmetic, certified SdW ceiling
enclosure at m = 92, threshold comparisons, and the falls-below-start exclusion
shape at a toy floor. Run: python main.py [--quick].

[[g0_cycles/L4_conditional_cycle_length_floor/leads/_index|leads/]]: Leads of
L4: the kernel-census confluence (three areas — this claim's
kernel-verified-floor door, L271's certified basin bounds at exactly V = 2^32
and 2^40, L19's kernel census clause — name one missing verified-reflection
kernel-census build). Tier-0 by construction; one directory per idea.

***

**Significance.** This is the quantitative frontier of the cycle area: the
best current lower bound on how many odd elements a nontrivial positive
cycle must contain. Both the conditional bound K > 1.375·10^11 and the
unconditional K > 7.20·10^10 enter downstream gap numerics (the uniform-in-m
barrier analyses and the window-engine computations consume exactly these
constants), so the provenance discipline stated here rides every use. The
claim is deliberately a *conditional implication*: the mathematical content
proved in [_proof.md](_proof.md) is only the reduction of the hypothesis to the
premise of a published corollary — the two computational legs stay named
hypotheses, never facts.

**The two conditions, exactly.** (i) The Barina floor: the published account (J.
Supercomputing 81:810 (2025), open access) states verification of convergence
for all n below 2^71; the per-number machine certificate is falls-below-start,
which suffices for cycle exclusion directly — a nontrivial cycle with minimum x
≤ 2^71 would never fall below x. (ii) Hercher's Corollary 29 (J. Integer
Sequences 26 (2023), Article 23.3.5): "If X_0 ≥ 1536·2^60 = 3·2^69 then every
nontrivial cycle contains at least K > 1.375·10^11 odd numbers." Its proof is a
multi-week C++ computation. The published program is defective *as a certifier*
— a shared-variable race on the holdout count (a real holdout can be masked by
interleaving) and prune decisions in uncontrolled double-precision arithmetic
(no directed rounding). These are extraction observations, not a refutation; no
cheap certificate exists (the proof object is the whole pruning tree), so the
only independent discharge is a hardened re-execution — see
[[g0_cycles/L4_conditional_cycle_length_floor/doors/hardened_cor29_rerun/_index|the
hardened-rerun door]]. Every consumer of K > 1.375·10^11 carries this provenance
note until such a run exists.

**The m-vs-K correction.** A floor reduction to 3·2^69 is sometimes
summarized as making "the next m-increment" free. The primary source says
otherwise: the K-thresholds are set by the continued-fraction structure of
log_2 3, and 3·2^69 is the computed premise for the next *K*-threshold
(7.2·10^10 → 1.375·10^11). The bound m ≥ 92 is unconditional at the
published floor; m ≥ 93 would require re-running the per-m iteration at the
raised floor against the Simons–de Weger ceiling K < 1.4784·m·δ^m
(δ = log_2 3; a range-limited family, stated for 91 ≤ m ≤ 515619, not one
universal inequality). That re-run was performed: the iteration *stalls* at
m = 92 even at X_0 = 2^71 − 1 — see L119, the Hercher ladder stall — so
m ≥ 93 is confirmed not free at the current floor; see
[[g0_cycles/L4_conditional_cycle_length_floor/doors/next_m_increment/_index|the
next-m-increment door]].

**How to verify.** [_proof.md](_proof.md) contains the (short) derivation and
the exact external-input pins, including the reconciliation between the two
diverging Hercher texts. `evidence/main.py` re-derives the floor arithmetic
in exact integers, certifies the Simons–de Weger ceiling at m = 92 by a
rational enclosure of δ^92, checks all threshold comparisons, and
demonstrates the falls-below-start exclusion shape exhaustively at a toy
floor. Runtime a few seconds.

**Standing.** The conditional implication is proved (the derivation is
elementary given the pins). Holding at tier 1: an independent
fresh-context refutation campaign —
exact re-derivation of the bridge arithmetic (margin exactly 4/3), a
continued-fraction mechanism probe reproducing the K-threshold 1.375e11 as
the convergent denominator 137528045312 together with the stall integers,
an exclusion-logic rebuild with 3n-1 twin control (non-fallers exactly {1,
5, 17}), and an own-enclosure inequality chain — failed to refute the
claim. The conditionality is dual and must be stated wherever the
conclusion is used; the unconditional fallback K > 7.20·10^10 (the
version-stable all-m row of Hercher's Corollary 24) needs only the
published floor, not the 2^71 hypothesis, but shares the program-reliance
character of the underlying case analyses. The m ≥ 92 clause carries its
own provenance: Theorem 23's iteration consumes Corollary-19-grade C++
case analyses (the same program-reliance character) and the printed-false
Theorem 21, repaired as Theorem 21′ — the machine-checked consumer map
of [[g0_cycles/L183_hercher_thm21_repair/_index|L183]] covers Theorem
23, so the clause stands on the repaired statement; and the "m ≥ 93 is
not free" clause is the performed stall of
[[g0_cycles/L119_hercher_ladder_stall/_index|L119]], consumed, not
merely cited. The charter-map form of the floor is not a second
computation but a transfer:
[[g0_cycles/L1_cycle_bijection/_index|L1's odd-element-preserving
bijection]] carries the odd-element bound between the shortcut and
charter conventions verbatim.

**Literature.** [[library/collatz/cycles/_index|The cycles shelf's
Hercher 2023 card grounds both named Hercher inputs -- Corollary 29,
the program-reliance leg, and the version-stable Corollary-24 fallback
row -- consumed at their printed statements]];
[[library/collatz/cycles/_index|the same shelf's Barina card grounds
the verification-floor hypothesis's provenance]] -- the held paper
documents the verification method, while the 2^71 record consumed as
hypothesis (i) is the project's later published figure, pinned in
this claim's sources.

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames this claim as
the area's quantitative frontier: the length floor every window and
barrier computation downstream consumes]].

## Roadmap

The proved implication, its tier warrant, and the m-vs-K correction are
recorded in the prose above. The open work is the two reliance legs plus
one walled push:

- [x] The next-m-increment push is walled by the performed
  [[g0_cycles/L119_hercher_ladder_stall/_index|L119 stall]] — reopening costs
  floor growth of verification-record scale (X_0 on the order of 2^75):
  [[g0_cycles/L4_conditional_cycle_length_floor/doors/next_m_increment/_index|next_m_increment]].
- [ ] Discharge the program-reliance leg by a hardened re-execution of
  Corollary 29 (race-free, exact or outward-rounded arithmetic):
  [[g0_cycles/L4_conditional_cycle_length_floor/doors/hardened_cor29_rerun/_index|hardened_cor29_rerun]].
- [ ] Replace the program-reliance convergence floor with a kernel-verified
  one via the chunked kernel-decide ladder:
  [[g0_cycles/L4_conditional_cycle_length_floor/doors/kernel_verified_floor/_index|kernel_verified_floor]].

**Next:**

1. The hardened Corollary-29 re-execution — the only independent
   discharge of the program-reliance leg; embarrassingly parallel,
   bounded above by the published five-week single-machine scale,
   with the two-tier partial-certificate design available.
2. Fund the kernel floor ladder: H(2^32) at roughly two core-days,
   then H(2^40)/H(2^48) — below the 2^71 premise but of strictly
   higher warrant grade than any floor this claim can cite.
