---
name: theory/g1_tower/L10451_cofinal_integral_ternary_head
title: Cofinal exact integral ternary heads with a fixed degree defect
desc: Nonrational primitive reduction gives exact integral kernel vectors excluding every ordinary integer root, without a height bound.
id: L10451
statement: |
  Let F=sum c_k z^k be a formal series with integer coefficients,
  let sigma>=0 be an integer such that
  every c_k is divisible by 3^sigma, and suppose (F/3^sigma) mod 3 is
  nonrational over F_3. Fix 0<rho<1, put h=sigma+1 and m=floor(rho n),
  and fix any sequence of positive integers w_j coprime to 3. At
  infinitely many n there is Q=sum_{j=0}^{n-h} w_j r_j z^j, r_j in Z,
  such that [z^k]QF=0 for n<k<=n+m and v_3([z^n]QF)=sigma.
  For P=[QF]_{<=n}, A=3^n P(2/3) and B=3^n Q(2/3) are integers
  with v_3(A)=sigma and 3^(sigma+1) dividing B. Thus A+CB is nonzero
  for every ordinary integer C. No coefficient-height bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:07:10Z
---

# Cofinal exact integral ternary heads with a fixed degree defect

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10451_cofinal_integral_ternary_head/_proof|_proof]]: A formal continued-fraction argument supplies normal orders; an adjugate lift retains all integral divisors.

***

The [_proof.md](_proof.md) proves cofinal nonsingular Hankel orders over
a field and then lifts through an integer minor whose determinant is a
ternary unit. A modular kernel vector by itself would not suffice.
The weights include $w_j=2^{\lfloor\beta j\rfloor}$ for every
$\beta\geq0$.

**Standing.** Author-recorded, tier 0; no independent review or Lean
construction. The conclusion is algebraic existence, not affordable escape.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|literal-source application]]
states the missing height bound and the conditional integer contradiction.
Every tending-depth unit word meets the reduction hypothesis, but
[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|a nonunit formal H1 word]]
shows that this premise does not follow from positional H1 alone.

**How to verify.** Read the proof for the infinite conclusion. From the
repository root, run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/main.py`
for the finite normal-order and exact integral-lift tests; their
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|coverage and limitations]]
are explicit. Finite prices do not establish a cofinal bound.

## Roadmap

The existence statement is proved at author standing. Its use toward L527
still requires the price of this exact integral head coset at the same orders.
