---
name: theory/g1_tower/L11052_native_contact_head_identity
desc: "Every native paired contact order is normal, but its original affine polynomial is exactly the complete rank-one head determinant."
tags: []
sources: []
id: L11052
statement: |
  For the complete paired Thue source of L11045, let b=q^4, w=b^a,
  F_a(z)=sum_(j>=0)b^binom(j,2)g_(a+j)z^j and
  U_a(X)=b^(-binom(a,2))H_a(X)/c. For every a>=0 and n>=1,
  all shifted Hankel matrices of the coefficients of F_a are nonsingular.
  The normalized Pade pair Q_n(0)=1, deg Q_n=n, deg R_n<n,
  Q_n F_a-R_n=O(z^(2n)) exists, and adjacent crosses are nonzero
  scalar multiples of z^(2n). Put t_j=w^j[z^j]F_a and
  S_i=U_a(X)+sum_(j<i)t_j. Then
  det(S_(i+j))_(0<=i,j<=n)=(-1)^n det(t_(i+j))_(0<=i,j<n)
  times (Q_n(w)U_a(X)+R_n(w)). Consequently its primitive original
  affine polynomial, up to sign, equals primitive det(H_(a+i+j)(X)).
  This identity does not supply any new original coefficient-height bound.
status: proved
tier: 0
depends_on: ["L11045"]
created: 2026-10-29T02:20:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11052_native_contact_head_identity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11052_native_contact_head_identity/_proof|_proof]]: Complete author proof and its exact scope.

***

**Standing.** Author-recorded, tier 0. No independent whole-statement review
or formal verification is claimed.

**Proof and scope.** [[theory/g1_tower/L11052_native_contact_head_identity/_proof|The proof record]] identifies the complete
argument and its exact limitations. The complete proof normalizes the forcing between 1/3 and 2, applies strict diagonal dominance at every shift, and uses reversed Pade coefficients followed by row differences to prove the determinant identity. Adjacent contact crosses exclude a simultaneous original root. All denominator clearing and primitive division are performed on the original polynomial. The finite nonlinear repairs have only their separately stated finite scopes.

**Integrality and controls.** An eventual integer contradiction requires one
fixed positive ordinary source, a nonzero value, every coefficient and content
factor, and the same cofinal orders. A formal word or changing finite
realizers do not supply it. [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source|The controls]] retain the
bounded nonliteral source, signed and quinary cycles, and the seed-seven root.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/_index|portable evidence scope]]. From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/main.py
```

Finite evidence checks the stated constructions; it supplies no cofinal
selected-height bound and no proof of L527.

## Roadmap

The stated normality and rank-one head determinant identity are closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a cofinal selected-height bound for one fixed positive ordinary source toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
