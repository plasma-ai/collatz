---
name: research/g2_divergence/bx/wsat_engine_witness_l156/doors/exponent_mode_witness
desc: |
  Open door: the breakage-zone exponent-mode witness -- surger sizes
  at the fast per-odd-step rate 2^(-31/32) (ledger gain 63/32 in
  (31/16, 2), breaking the 1/16 retardation floor). Lemma-S
  compatible (2^63 > 3^32) but properness-obstructed in amortized
  form: unbounded fast steps drive size/label -> 0. Sharp statement
  = properness forces an amortized alpha-window in-class while the
  per-step window stays non-entailed; certificate is successor work.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/bx/wsat_engine_witness_l156/doors/exponent_mode_witness

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/_index|..]]

***

**Status: open.**

**The idea.** The parent page's violation is CONSTANT-grade: the
ratio s(O)/s(parent) = (2/3)(1 + C1/s) tends to 2/3, so
exponent-grade bookings survive W-SAT. The natural next witness
attacks the EXPONENT: surger sizes at a fast per-odd-step rate,
s(O) = 2^{-31/32} s, whose C-equivalent ledger gain 63/32 sits in
the breakage zone (31/16, 2) and breaks the 1/16 retardation floor
(2 - 63/32 = 1/32 < 1/16). The rate is Lemma-S-compatible since
2^63 > 3^32 gives 2^{-31/32} < 2/3 (placement integers checked in
the parent's evidence).

**The obstruction found.** Unbounded use violates properness: each
fast O-step drifts the size/label ratio down by the fixed factor
(3/2) 2^{-31/32} < 1, so chains with unboundedly many fast steps
drive s/label -> 0 and sublevel sets go infinite. Chain-bounded
(windowed) use preserves properness -- label injectivity under the
parent's fence makes any fixed label-window finite, bounding
per-chain fast-step counts -- but then a transported engine loses
only a bounded constant, not its exponent.

**The sharp successor statement (unproved).** Properness alone
forces an AMORTIZED alpha-window in-class -- per-chain fast-step
budgets -- while the PER-STEP window stays non-entailed. Proving
that statement with a certificate (and deciding what an amortized
window is worth to the transported engines) is the successor work;
nothing of it is claimed on the parent page beyond the placement
integers and the obstruction analysis recorded there.
