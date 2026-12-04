---
name: theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_proof
desc: |
  Complete author argument for L8855.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_proof

***

## Binary identity

Each integer Q_v=out(sigma_left)out(sigma_right)/out(g_v)^2 is at
least one. Every leaf core and every proper internal core occurs
exactly once among all children, since the root is not a leaf.
Writing G=sum log out(g_v) gives

```text
I=L+S-2G,
R_delta=(1+delta)S-(2+delta)G
       =(delta/2)S-(1+delta/2)L+(1+delta/2)I.
```

At a prime p other than two and three, I_p is the sum over vertices
of |v_p(sigma_left)-v_p(sigma_right)|. Hence it is nonnegative.
If p is absent from every leaf, L_p=0, and its coefficient in
R_delta is (delta/2)S_p+(1+delta/2)I_p, also nonnegative.

## Arbitrary arity

At every node, its outside gcd divides every child core. Therefore

```text
(r_v+delta)log out(g_v)
 <=(1+delta/r_v)sum_children log out(sigma_u)
 <=(1+delta/2)sum_children log out(sigma_u).
```

The second inequality uses r_v>=2 and delta>=0. Summing and using
sum_all_children log out(sigma_u)=L+S proves the stated lower bound.
The same argument on individual prime valuations proves its
primewise version. All internal banks and full gcds have been kept.

## Scope and test of selective use

In the source-one internal-113 control, the valuations at 113 are
L_113=0, S_113=3, G_113=1, giving a positive complete-price
contribution 1.02 log2(113) at delta=.01. Yet keeping nonpositive
local estimates exact allows a useful selective record join with
primitive equation 2187+1=2188. Thus the lemma cannot be applied
to a selectively truncated sum. The exact control and its separate
role are in the [[research/spine_potential/pointwise_slack/trees|tree
analysis]]. This example is context, not a premise of the proof.
