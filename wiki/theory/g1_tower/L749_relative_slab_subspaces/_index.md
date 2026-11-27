---
name: theory/g1_tower/L749_relative_slab_subspaces
desc: |
  Every binary contact window admits a large affordable subspace
  inside the relative-error slab. Dimension and coefficient size
  alone do not supply a row outside that slab.
tags: []
sources: []
id: L749
statement: |
  Let M>=4, L<M, D,x,a be positive integers with x=2^a and
  1/8<q=x/D<1/4. Put h=ceil((2M+2)/a), V=L-h+1,
  r=M-L-1 and suppose V>0. For any c_0=1,
  c_(i+1)/c_i in {1,2}, i<M-1, put H_M=sum_(i<M)c_i z^i,
  G=(Dz-x+1)^h, B=2^(M-1)(D+x-1)^h,
  J=D^floor(M/4), and
  E=floor(r log(2VB+1)/log(J+1)).
  There is a real linear subspace of integer contact pairs
  (P,Q), by which is meant a subspace spanned by such pairs,
  of dimension at least max(0,V-r-E), spanned by pairs with
  deg P,deg Q<=L, QH_M-P=0 mod z^M, Q divisible by G,
  and coefficient height at most VJB. Every nonzero real pair
  in the entire contact space with Q divisible by G satisfies
  |Q(q)|/N(Q)<4^(-M)/4, where N(Q)=sum_j |Q_j|2^(-j).
  It therefore fails |Q(q)|>N(Q)(2q)^M/(1-2q).
  That failure persists after removing common z powers with
  their contact loss and common Dz-x factors.
  At k=2^n, d=n+6, D=3^d, a=floor(log_2 D)-2,
  M=ceil(16k/d), L=floor(5M/8), the dimension lower bound
  is 2L+2-M-O(M/d), and VJB<=D^(M/4)exp(O(M)),
  uniformly in the word, for sufficiently large n.
  At these scales, multiplying each spanning pair by c_(L+1)
  also gives Q_j=beta_j W_j with integer W_j and
  beta_j=c_(L+1)/c_(L+1-j), with the same span and the
  same asymptotic coefficient bound.
status: proved
tier: 0
lean: Collatz.L749.claim
depends_on: []
created: 2026-10-20T20:00:29Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L749_relative_slab_subspaces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L749_relative_slab_subspaces/_proof|_proof]]: A near-evaluation factor puts whole contact subspaces in the
relative slab; an integer box count prices many directions.

***

**Conventions.** The span in the statement is over the real numbers;
its spanning contact pairs have integer coefficients. The height of
a pair is the largest absolute coefficient of either polynomial.
Removing a common z^v lowers the claimed contact from M to M-v.
All logarithms in E use the same base.

**Scope.** This is a counterexample to inferring relative escape
from the dimension and height of an arbitrary supplied subspace.
It does not assert that every affordable row is bad, that the full
short kernel has small relative width, or that no cofinal supplier
exists. General common polynomial factors have a different effect
from the two cancellations in the statement.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
argument]] needs an evaluated direction, beyond almost all of the
expected number of short directions. The result holds for every
binary word and at the actual asymptotic parameter scales. It is
not an enlargement of a finite recurrence search.

For the constant word there is an even larger explicit bad
subspace of dimension L-h in the full L-dimensional contact space.
The inexpensive row (1,1-z) still succeeds. The proof includes this
boundary example to separate a bad supplied subspace from failure
of the intended supplier.

## How to verify

Read [_proof.md](_proof.md). The dimension argument is an integer
box count, and the relative bound is a weighted reverse triangle
inequality. Neither infinite conclusion relies on computation.

The finite controls and exact coprime rows are checked by:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/_index|evidence
page]] specifies the finite domain and its limits.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The proof has no imported mathematical premise. Author checks
and the retained finite witnesses confer no independent tier.
The declaration named in the `lean:` field, `Collatz.L749.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.
The uniform relative-width supplier and L527 remain open.

## Roadmap

- [x] Exhibit the large affordable bad subspaces and price the
  stated cancellations.
- [ ] Supply a selection principle that uses more than these
  subspaces' dimensions and heights.
