---
name: theory/models_computation/pair_trace/L6061_constrained_carry_image
desc: "Exact cancellation changes carry images; fixed width eventually has full projective image."
tags: []
sources: []
id: L6061
statement: |
  For one positive Collatz source n, set c_j=2^(a_j-j),
  F(X)=sum c_j X^j and z=2/3. Conditional on F_R(z)<infinity,
  for every fixed m>=1 and all sufficiently large d, the rational
  kernel of C_(ell,i)=c_(d+ell-i), 1<=ell<=m,0<=i<=d,
  maps onto Q^2 under Q -> (3^d[QF]_(<=d)(z),3^d Q(z)).
  Thus every primitive integer evaluation pair is realized after
  clearing coefficient denominators and removing full numerical content.
  Among positive primitive pairs the supremum of
  2^v2(U+3nV)/max(U,V) is 3n+1. No coefficient-cost bound follows.
  The unrestricted unit-image assertion for 3^r Q(z) need not survive
  the exact coefficient cancellations, already at n=27,d=r=m=1.
status: proved
tier: 0
depends_on: [L6058]
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6061_constrained_carry_image

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6061_constrained_carry_image/_proof|_proof]]: Proof and exact scope of L6061.

[[theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence/_index|evidence/]]: Exact replay of the finite certificates for L6061.

***

The [proof](_proof.md) states the hypotheses and qualifications. This is
an author-recorded result at tier 0, without independent or Lean verification.

**Dependency roles.** [[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_index|L6058 supplies the actual lowbit carry series and evaluated error identity]].
The constrained quotient preserves the coefficient equations used by that
construction; its projective conclusion supplies no growing-width price.

[Executable evidence](evidence/main.py) replays the constrained quotient images, actual narrow-support family, fixed-width projective pairs and signed controls.
From the repository root, run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence/main.py`.
The finite evidence does not establish a universal source-selection estimate.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|arithmetic-selection sketch]] retains the missing
fixed-source growing-width payment, signed release and positive-cycle links.
No all-start JOIN or signed annular estimate follows from this claim alone.
