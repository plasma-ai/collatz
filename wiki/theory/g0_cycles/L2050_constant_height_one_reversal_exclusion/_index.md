---
name: theory/g0_cycles/L2050_constant_height_one_reversal_exclusion
desc: "One reversal per half period cannot occur in a positive integral constant-height source; the infinite tail uses L328."
tags: []
sources: []
id: L2050
statement: |
  Let w=(e_0,...,e_(2t-1)) have positive integer letters and total 2a,
  with D=2^a-3^t>0. Define rho(w)=sum_(j<2t)3^(2t-1-j)2^(sum_(l<j)e_l)
  and h_i=sum_(j<t)e_(i+j)-a cyclically. If |h_i|=H>=1 for every i
  and exactly one i in any half period satisfies h_(i+1)=-h_i,
  then 2^(2a)-3^(2t) does not divide rho(w). The infinite tail consumes
  L328 with its stated published-source qualification.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2050_constant_height_one_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/_proof|_proof]]: Proof of L2050: One reversal per half period cannot occur in a positive integral constant-height source; the infinite tail uses L328.

[[theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/evidence/_index|evidence/]]: Executable exact author evidence for L2050.

***

The [proof](_proof.md) uses both half-period conductor conditions and the
ordinary positive-integer size bound. It excludes every height for the
one-reversal class. [[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_index|Three and five reversals]] require a different return estimate.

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
