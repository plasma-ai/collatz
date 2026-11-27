---
name: theory/g1_tower/L11746_subfield_contact_transport
desc: A source-preserving subfield transform transports the entire contact kernel integrally with explicit factors in both metrics.
tags: []
sources: []
id: L11746
statement: |
  For the central one-flip source, put q=2^k, l=q-1, n=q+1,
   T=ln, beta=alpha^n and sigma_i=(-1)^Tr_(F_q/F_2)(beta^i).
   Group coordinates by their residue modulo n. There is an explicit
   block matrix N with diagonal blocks -J_l and off-diagonal cyclic
   permutations such that C_0=N D_s, where D_s is block diagonal with
   n copies of the sigma circulant C_s. The integer matrix
   F=diag((C_s^t-J_l)/2) satisfies F D_s=D_s F=pI, p=q/2,
   and C F=pN-2s_c P_c F. If I=[0,h], J=[0,h-1] and
   L={z in Z^T:(Fz)_(I^c)=0, ((pN-2s_c P_c F)z)_(J^c)=0},
   then L has rank 4k+42 and p K_(h,Q) is contained in F L, which is
   contained in K_(h,Q). Restoring each full R component,
   ||(Fz,R_(Fz))||_2<=p sqrt(1+(h+1)^2)||z||_2 and
   ||D_s x||_2<=sqrt(q)||(x,R_x)||_2. All successive minima transfer
   in both directions at logarithmic cost O(k); no recursive height
   estimate is asserted.
status: proved
tier: 0
depends_on: [L10757, L10758]
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11746_subfield_contact_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11746_subfield_contact_transport/_proof|_proof]]: A source-preserving subfield transform transports the entire contact kernel integrally with explicit factors in both metrics.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L10757_walsh_cofactor_content/_index|L10757 supplies the clean inverse identity, rederived here]]; [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 gives the complete rank]].

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

Integral transport is proved. A recurrence giving o(kT) complete lift height is open; exact block inversion returns the original problem.
