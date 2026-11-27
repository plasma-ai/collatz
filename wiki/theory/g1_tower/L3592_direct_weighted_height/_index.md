---
name: theory/g1_tower/L3592_direct_weighted_height
desc: Direct evaluation of normalized weighted pairs removes a linear height loss while retaining the complete original-bank cost.
tags: []
sources: []
id: L3592
statement: |
  Let beta be positive and odd, x=2/beta, and P_i=2^w_i u_i,
  Q_i=2^w_i v_i for nonnegative integers w_i, with normalized coefficient
  sup norm at most H and degrees at most D. Put
  S_D=sum_(i=0..D)2^(i+w_i) beta^(D-i). For a family of evaluation rank
  two with common error valuation e against Phi_2(x)=p/q, q nonzero,
  2^(e+v2(q))<=(|p|+|q|)H S_D. For the positive original reset bank M,
  beta=3 and C_s=1+3^d_s(3^S_s+E_s)/2^T_s give M>=2^e/(C_s H S_D).
  For fixed rational sigma>=0 and w_i=floor(sigma i),
  log2 S_D=max(log2 beta,1+sigma)D+O(log(D+2)). At beta=3,
  sigma=1/4 and 1/2 give S_D/3^D<=195/49 and <=15, respectively.
  The integer sublattice of L3447 has e>=L+floor(sigma L), so its sufficient
  rate before normalized size and prefix cost is
  (1+sigma)t-max(log2 3,1+sigma), when L/D tends to t.
  No cofinal short-family or H1 window-selection estimate is asserted.
status: proved
tier: 0
depends_on: [L3447]
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# theory/g1_tower/L3592_direct_weighted_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3592_direct_weighted_height/_proof|_proof]]: Keeping the degree weights inside evaluation gives the exact original-prefix inequality and its geometric-series rate.

***

**Standing.** Author-recorded proof, tier 0. The stated finite-dimensional or explicitly constructed conclusion is proved here; no independent review or solution of L527 is claimed.

**Dependency role.** [[theory/g1_tower/L3447_weighted_parameter_norm/_index|L3447 supplies the normalized integral kernel, its common precision and the reset-prefix identity]]. The direct weighted triangle inequality and exact geometric sum are proved in [_proof.md](_proof.md).

[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/_index|The weighted-height argument records four fully paid finite windows and the remaining size/alignment gap]]. [[theory/g1_tower/L3593_sparse_weighted_root_control/_index|L3593 supplies a sparse rational-value control against replacing that gap by small entries and long zero strings]].

**How to verify.** Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence/main.py`. The default replay checks all retained normalized families and complete original-source forms without running LLL. It checks actual evaluation at 2/3 and does not infer an infinite integer from finite compatible residues.

## Roadmap

The conditional consumer is complete. The missing arithmetic input is a sufficiently short second evaluated direction at the same original-prefix-paid indices; a complete all-H1 supplier would imply L527.
