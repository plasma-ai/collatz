---
name: theory/g0_cycles/L1121_base_six_two_column_law_obstruction
desc: "Every two-column law in the declared shared-carry table is a constant law plus a horizontal coboundary; unweighted local inequalities also have no strict slack."
tags: []
sources: []
id: L1121
statement: |
  Let C_0={-1,0}, C_1={-1,0,1,2}, m_p=1+2p. A labelled
  tile t=(p,q,a,b,k,l) has p,q in {0,1}, a,b in {0,...,5},
  k,l in C_p and m_p a+k=2b+6l. A compatible pair is
  t=(p,q,a,b,k,l), u=(p,q,c,d,l,n). All 432 compatible
  pairs occur at two consecutive non-units columns of finite positive
  integer shortcut 3x+1 transitions with the indicated row parities.
  Fix a real lambda>0. For arbitrary real F_p on digit pairs and
  G_pq on the labelled single tiles, require
  F_q(b,d)-F_p(a,c)=G_pq(t)-lambda G_pq(u) on every pair.
  All solutions have F_p(a,c)=A_p+h_p(a)-lambda h_p(c) and
  G_pq(t)=B_pq+h_q(b)-h_p(a), where h_p is an arbitrary
  digit function and A_q-A_p=(1-lambda)B_pq. The solution
  dimension is 15 at lambda=1 and 12 otherwise. The quotient
  by constant laws and horizontal coboundaries is zero. Their
  boundary sums on temporally cyclic digit rectangles are identities
  independent of carry values, so this class gives no cycle separator.
  At lambda=1, requiring the displayed left side minus right side
  to be nonnegative on every pair already forces equality on every pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:09:58Z
updated: 2026-10-24T22:09:58Z
---

# theory/g0_cycles/L1121_base_six_two_column_law_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_proof|_proof]]: Positive realization of the shared-carry pairs, exact rank certificates for every positive weight, boundary cancellation, and the unweighted strictness obstruction.

[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/_index|evidence/]]: Exact shared-carry realizations, all-weight rank minors, a positive inequality certificate, and the signed, multiplier, forcing and rational controls.

***

**Standing.** Author-recorded proof with exact polynomial rank certificates,
tier 0. The [proof](_proof.md) includes the positive-row realization, the
all-weight rank reduction, boundary cancellation, and a positive weighting
that rules out strict unweighted local slack. No independent review or Lean
warrant is claimed.

The density is an arbitrary function of two adjacent digits on one row. The
flux is an arbitrary function of a whole single-column tile, including its
two carries. The two tiles share their intervening carry; it is never summed
out or chosen independently. The claim does not classify densities depending
on several temporal rows, independent units-boundary functions, or globally
conditioned inequalities. The inequality clause concerns weight one only.

[[research/g0_cycles/base_six_boundary/two_column_laws|The two-column route
explains the precise supplier refuted here and the controls it must respect]].
[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_index|L1120 treats
the smaller single digit class]]; that classification is contextual and is not
a premise of this self-contained calculation. Neither result proves L526.

## Evidence

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/main.py
```

The checker reconstructs the full table and all 432 positive realizations,
verifies a symbolic minor with determinant
\(\lambda^{38}(\lambda-1)^4\) and a rank-129 minor of determinant one
at \(\lambda=1\), and checks the stated trivial generators. Thus the
all-weight conclusion is not an extrapolation from sampled ranks. It also
checks the strictly positive left annihilator at weight one and replays the
integer and rational boundary controls. The [evidence scope](evidence/_index.md)
states the inputs and limitations.

## Roadmap

The declared equality class and its unweighted nonnegative-slack extension are
decided at author standing. A cycle-exclusion bridge using additional global
structure remains open; no surviving local class supplies one here.
