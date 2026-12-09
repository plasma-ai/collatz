---
name: theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion
desc: "Constant-height positive integer sources with three or five reversals per half period are excluded using exact finite envelopes and L328."
tags: []
sources: []
id: L2052
statement: |
  Let w be a positive integer exponent word of length 2t and total
  2a with 2^a>3^t and |sum_(j<t)e_(i+j)-a|=H>=1 at every phase.
  If the number k of sign reversals per half period is 3 or 5, then
  2^(2a)-3^(2t) does not divide rho(w), where
  rho(w)=sum_(j<2t)3^(2t-1-j)2^(sum_(l<j)e_l). For H>=21 the proof uses
  the positive integer difference recurrence of L2051, an analytic
  three-reversal envelope and 3125 exact rational dual certificates
  for five reversals, with L328-qualified tails. H<=20 uses L1082.
status: proved
tier: 0
depends_on: [L2051, L1082, L328]
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_proof|_proof]]: Proof of L2052: Constant-height positive integer sources with three or five reversals per half period are excluded using exact finite envelopes and L328.

[[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/evidence/_index|evidence/]]: Executable exact author evidence for L2052.

***

The [proof](_proof.md) gives an analytic margin $7/135$ for three
reversals and a finite exact margin $6/125$ for five. The latter is
replayed from rational certificates without calling a floating optimizer.

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|L2051 supplies positive integral differences]];
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082 supplies heights one through twenty]].

**External premise.** The tail consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
$|\log_2 3-p/q|>1/(360q^{143/10})$. L328's normalization is independently
reviewed; Rhin's published source proof is consumed as published and is not
verified in the corpus. This argument inherits that qualification.


**Standing.** Author-recorded, tier 0. The proof and executable evidence
have not received independent adversarial verification. No whole-pillar
conclusion or independently confirmed keystone strength is claimed.

## Roadmap

The scoped statement has no open proof obligation beyond its stated premises.
The remaining constant-height source exclusion is open in
[[research/g0_cycles/global_large_reversal_returns/_index|the ordinary-return arithmetic sketch]].
