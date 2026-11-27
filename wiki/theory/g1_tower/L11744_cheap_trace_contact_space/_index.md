---
name: theory/g1_tower/L11744_cheap_trace_contact_space
desc: A complete contact space of logarithmic height O(T) has polynomial rank two and a common residual degree at most k+19.
tags: []
sources: []
id: L11744
statement: |
  For the source and full pair lattice K_h of L11745, choose an integer
   0<=C<=k+19 and j=R_k-C, where R_k=4k+42. There are j Z-linearly
   independent pairs, each with complete Euclidean norm of logarithm at most
   H(k,C)=[1+rho log2(2^(k-1)+1)+(R_k/2)log2(1+(h+1)^2)
   +(R_k/2)log2 R_k]/(C+1). Their polynomial span has rank two.
   If the gcd of all pairwise determinants is X^T F up to a nonzero
   rational unit, then deg F<=C. In particular C=k+19 gives j=3k+23
   and H(k,k+19)=(T/2)(1+o(1))=o(kT). No assertion that F is nonzero
   at the prescribed rational clock is made.
status: proved
tier: 0
depends_on: [L11743, L11745, L10759]
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11744_cheap_trace_contact_space

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11744_cheap_trace_contact_space/_proof|_proof]]: A complete contact space of logarithmic height O(T) has polynomial rank two and a common residual degree at most k+19.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11743_two_window_contact_grade/_index|L11743 supplies the stronger minimum grade]]; [[theory/g1_tower/L11745_one_flip_partner_defect/_index|L11745 pays the full pair covolume]]; [[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 supplies the polynomial module degree argument, repeated in the proof]].

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

The complete coefficient-size link is closed for this large polynomial rank-two space. [[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|Cofinal evaluated rank two]] is open: the common residual may contain the fixed-clock factor.
