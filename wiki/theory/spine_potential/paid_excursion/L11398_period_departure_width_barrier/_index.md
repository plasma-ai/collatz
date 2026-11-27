---
name: theory/spine_potential/paid_excursion/L11398_period_departure_width_barrier
title: "L11398: A prefix-period departure spends too much width"
desc: "A first departure supplies an integral inverse, but native repetition prevents its width from meeting the weighted price criterion."
tags: []
sources: []
id: L11398
statement: |
  Let e be a binary sequence, a_i=e_(i+1), and let r,h>=1 satisfy
   a_(s+r)=a_s for 0<=s<h-1 and
   a_(h-1+r)-a_(h-1) in {-1,1}.
  For K=r+h the Hankel bank A=(e_(i+j+1))_(i<h,j<K) has an
  integer right inverse B with C=1, G=1+sum|B_ji|<=2^(h+1)-1,
  and V=sum_j beta^(K-1-j)sum_i|B_ji|
  <=(1+beta^r)sum_(j<h)(2beta)^j for every 0<beta<1.
  If p>q>1 are coprime integers and the word comes from one positive integer orbit
  qZ'=pZ+(p-q)e, beta=q/p, then
  q^h beta^K<q(p/q)(Z_0+1)beta^h.
  Consequently at unbounded h these departure banks cannot satisfy
  h log q-K log(p/q)-log Lambda -> +infinity for any Lambda>=1.
status: proved
tier: 0
depends_on: [L11396]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# L11398: A prefix-period departure spends too much width

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11398_period_departure_width_barrier/_proof|_proof]]: A first departure supplies an integral inverse, but native repetition prevents its width from meeting the weighted price criterion.

***

The [proof](_proof.md) gives both an explicit inverse and its exact
width obstruction. The latter already defeats cost one; a sharper norm
estimate cannot repair this particular prefix-period construction.
**Dependency role.** [[theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price/_index|L11396 supplies the weighted price criterion being tested]].

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local evidence]] checks 570 fully admitted departure banks, their integer
inverses, both norm bounds and source-paid width inequalities. It also
checks the complementary-factor control on 630 finite native and control
words. These are tier 0 author arguments.

## Roadmap

The departure construction and its limitation are proved at author
standing. General relations among nonrepeating windows remain outside
this obstruction.
