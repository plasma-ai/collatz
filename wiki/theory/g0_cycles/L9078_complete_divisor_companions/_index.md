---
name: theory/g0_cycles/L9078_complete_divisor_companions
desc: "All-cell polynomial companions transport the complete cyclic numerator divisor; the coprime Kummer presentation is an equivalent specialization."
tags: []
sources: []
id: L9078
statement: |
  Let w be a positive-exponent word of length K and total A, D=2^A-3^K,
  N(w)=sum_i 3^(K-1-i)2^S_i, S_i=sum_(j<i)e_j, G=gcd(N(w),D),
  and delta=abs(D)/G. Put B=Z[1/6][z]/(z^K-2^A). In B tensor Q set
  P_w=sum_i 2^S_i z^(K-1-i) and
  H_w=sum_i (N(rotation_i(w))/D)2^S_i z^(K-1-i).
  Then (z-3)H_w=P_w in B tensor Q, B/(z-3)=Z/abs(D),
  and H_w belongs to B iff D divides N(w). If t has the same K,A
  and P_t=U P_w in R_D[z]/(z^K-2^A), where
  R_D={a/b in Q:gcd(b,D)=1}, then, for u=U(3) modulo abs(D),
  gcd(N(t),D)=G*gcd(u,delta). In particular any unit U preserves G.
  If gcd(K,A)=1, theta^K=2 and z=theta^A identify B with
  Z[theta,1/6]; alpha_w=sum_i theta^(K*S_i-A*i) satisfies
  (theta^A-3)sum_i (N(rotation_i(w))/D)theta^(K*S_i-A*i)=alpha_w.
  Unit association of alpha_w and alpha_t preserves the entire G.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# theory/g0_cycles/L9078_complete_divisor_companions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9078_complete_divisor_companions/_proof|_proof]]: All-cell polynomial companions transport the complete cyclic numerator divisor; the coprime Kummer presentation is an equivalent specialization.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete argument and finite scope. No independent review or proof of L526 is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|The complete-source sketch]] places this result against the two ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/_index|The shared evidence account]] gives exact inputs, full command, arithmetic, coverage and limitations. Uniform conclusions require the written proofs, not extrapolation from a finite test.

## Roadmap

The stated theorem is complete at author standing. The ordinary target selector remains open.
