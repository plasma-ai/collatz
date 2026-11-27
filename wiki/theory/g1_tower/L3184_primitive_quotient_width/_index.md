---
name: theory/g1_tower/L3184_primitive_quotient_width
desc: The supremum of complete-content weighted binary gain at one integer equals the real evaluation width of a rational rank-two image.
tags: []
sources: []
id: L3184
statement: |
  Let K_Q be a finite-dimensional rational vector space, put
  K=K_Q tensor_Q R, and let K_Z be a full lattice of rational points with
  K_Z tensor_Z Q=K_Q. Let pi:K -> R^2 be a rational surjection integral
  on K_Z, and let D be a
  norm with rational polyhedral unit ball. Fix Y in Z, put ell(a,b)=Ya+b,
  and b_Y=max_{D(p)<=1}|ell(pi(p))|. For P in K_Z with ell(pi(P))!=0,
  let g(P)>0 be the gcd of the two integer coordinates of pi(P). Then
  sup_P 2^{v_2(ell(pi(P)))} odd(g(P))/D(P)=b_Y. For the quotient norm
  h(z)=min_{pi(p)=z}D(p), every rational target z has an optimizing
  rational lift. Clearing it gives P in K_Z, pi(P)=kz, D(P)/k=h(z).
  With eta=1/b_Y and h_0=h(1,-Y), there are primitive nonzero-evaluation
  directions whose gain is at least 1/(eta+2^{-j-1}h_0) for each j>=0.
status: proved
tier: 0
lean: Collatz.L3184.claim
depends_on: []
created: 2026-10-26T15:02:16Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3184_primitive_quotient_width

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3184_primitive_quotient_width/_proof|_proof]]: Rational quotient minimization and dyadic evaluation slices prove the exact primitive-gain supremum.

***

**Standing.** Author-recorded proof, tier 0. This is an exact optimization
identity, not an H1 height theorem. The [proof](_proof.md) includes the
rational-lift lemma and the quantitative dyadic approximation. The
declaration named in the `lean:` field, `Collatz.L3184.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its statement renders the rational
space by coordinates. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

The [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|focused reading]]
examined a frozen subject whose lattice wording was broader than this
statement. It supports the carry application but gives a counterexample
to optimal clearing for arbitrary real lattices. The present statement
explicitly requires compatibility with the rational structure; the frozen
subject and the report are preserved. This qualification carries no tier
promotion.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/_index|application and exact certificates]]
explain the remaining L527 gap. Rank two is essential: a rank-one image
can have only one primitive direction, whose binary gain can be strictly
smaller than the real evaluation width.

## How to verify

Read the proof. Rational polyhedral optimization is reduced to a rational
linear program; no external theorem beyond finite-dimensional linear
algebra and linear programming is a premise. The linked evidence checks
fourteen quotient minima and two full evaluation widths by rational dual
certificates against the complete coefficient constraints.

## Roadmap

There is no open obligation for the stated identity. A cofinal H1-specific
lower bound on the resulting width remains open.
