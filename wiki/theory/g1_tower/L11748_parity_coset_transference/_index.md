---
name: theory/g1_tower/L11748_parity_coset_transference
desc: Parity-coset transference gives a complete-metric sufficient condition for prescribed-clock separation.
tags: []
sources: []
id: L11748
statement: |
  Let K be a Euclidean lattice of rank n>=1 and phi in K^* with
   phi not in 2K^*. Let e_phi=min{||v||:v in K, <phi,v> odd} and
   d_phi=min{||u||:u in phi+2K^*}. Then 1<=e_phi d_phi<=2n.
   For the complete one-flip contact lattice, put Y=GQ mod (X^T-1)
   and psi(Q,R)=(Q(0),Y(0)/2). If for all three nonzero binary
   functionals phi=q_0, Y(0)/2, q_0+Y(0)/2 the full-pair dual cosets
   satisfy d_phi>=2^(-o(kT)), then there are two full integer contact
   pairs of log norm o(kT) whose evaluated determinant is nonzero
   at w=2^(2k+25)/a^(2k+18), a=3 or5. This is a sufficient condition;
   no converse from arbitrary clock-separated pairs is asserted.
status: proved
tier: 0
depends_on: [L10758]
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11748_parity_coset_transference

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11748_parity_coset_transference/_proof|_proof]]: Parity-coset transference gives a complete-metric sufficient condition for prescribed-clock separation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 provides the binary boundary surjectivity and residual parity]]. The transference inequality is proved directly.

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

A source-specific lower bound for these three dual cosets would suffice for [[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|L11749]]. A denominator bound for the Gram inverse gives only the currently inadequate 2^(-O(kT)) scale.
