---
name: theory/g2_divergence/L11541_stripped_source_carry_floor
title: Positive carry floor for a stripped original
desc: A fixed stripped source has a positive relative-carry floor on its I/J continuation;
  bounded positive residual remains possible.
tags: []
sources: []
id: L11541
statement: 'Let a positive shortcut input n have head I^k J^h I, where

  I=110, J=101 and k,h>=1. Put Z=n+1 and take the fixed paid stripped

  source M=m+1=(Z+4)/2^(k+1). At the cut after I^k J^h let X0 be

  the shifted input and use source prefix 1^(2k)0 1^(3h-1). On every

  subsequent guarded I/J run continuation put e0=h-1, p0=-4,

  R0=3^e0, P_i=(9/8)^t_i, Qbar_i=3^e_i P_i, and

  Y_i=R_i+(3^e_i/2)(X_i-p_i) as in L4937. Then

  R_i/Qbar_i=1+S_i+W_i>=1/9, where S_i is the alternating

  switch sum in [-8/9,0] and W_i is the nondecreasing normalized

  source-deposit sum. The lower bound also holds inside runs.

  At every paired cut, with actual slope a and offset b,

  b>0 and |b|/(aX)>=2/[9(X0+6)]. Consequently no whole positive

  I/J input has cofinal clearings with |b|/(aX) tending to zero

  for this stripped source. At run starts R_i<Y_i<=(9/2)(X0+6)R_i.

  For an ordinary whole positive realization, source divergence is

  equivalent to R_i tending to infinity and to R_i being unbounded;

  finite original source completion is equivalent to boundedness

  above of R_i/Qbar_i. None of these statements supplies that bound

  or source H2.'
status: proved
tier: 0
depends_on:
- L4936
- L4937
created: '2026-10-29T00:00:00Z'
updated: 2026-12-09T08:08:24Z
---

# Positive carry floor for a stripped original

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11541_stripped_source_carry_floor/_proof|_proof]]: Alternating switch credits leave a positive gap in the original normalized completions.

***

The [proof](_proof.md) is author-recorded, tier 0. The statement applies
at every guarded finite cut; it does not assert an infinite positive I/J
realizer. A whole positive I/J input and the cofinal vanishing-carry guards
of L4937 are incompatible. No minimum-conditioned supplier is refuted by a
positive infinite counterexample, and L528 remains open.

**Dependency roles.** [[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936]]
pays the stripped original and supplies its first literal word.
[[theory/g2_divergence/L4937_state_dependent_original_run_clearing/_index|L4937]]
supplies the guarded recurrence and unchanged original clocks.

**Scope.** Finite completion needs a bounded positive residual, not equality
of input and source completions. The carry floor does not exclude that repair.
The [[research/g2_original_source_carry/run_clearing/original_bank_balance|bank analysis]]
retains this distinction, its countertests and the independent full-depth gap.

**Verification.** Run the
[[research/g2_original_source_carry/run_clearing/evidence/_index|exact evidence]]
with `uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py`.
No independent review or formal verification is claimed.

## Roadmap

The stated relative-carry floor on guarded finite cuts is closed at author standing (tier 0; no independent review or Lean formalization). Resolving bounded positive residual completion and the full-depth gap in [[research/g2_original_source_carry/run_clearing/original_bank_balance|the original-bank balance analysis]] remains open.
