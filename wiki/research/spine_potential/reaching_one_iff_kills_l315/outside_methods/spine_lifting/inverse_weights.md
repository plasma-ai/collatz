---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/inverse_weights
desc: |
  A positive inverse-tree superharmonic weight cannot be uniformly
  comparable to any fixed power of ordinary height for the proposed
  transfer operator. A singular or source-conditioned replacement
  still needs a smaller-predecessor implication.
tags: []
sources: []
created: 2026-10-21T17:38:00Z
updated: 2026-10-21T17:38:00Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/inverse_weights

## Proposed operation and consumer

A possible replacement for
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/_index|bounded inverse-word lifting]]
is a positive arithmetic potential on the entire guarded inverse tree.
For `s>0`, consider the proposed operator on positive integers

```text
(L_s phi)(z)=2^(-s) phi(2z)
           + 1_(z=2 mod3) (3/2)^s phi((2z-1)/3).
```

The two arguments are precisely the positive inverse branches of the
shortcut map. A candidate construction would first prove
`L_s phi<=phi`, and then prove that this potential forces a smaller
predecessor on a least natural H1 source. The latter implication is
unbuilt. A random-walk or averaged path statement is not substituted
for deterministic forward convergence.

The following elementary test rejects every uniformly controlled
power-height weight for this specific operator. It is not an assertion
about all arithmetic potentials or all inverse-tree methods.

## All fixed power-height comparisons fail

[[theory/g1_tower/L833_inverse_weight_height_obstruction/_index|L833 states this obstruction precisely]];
its
[[theory/g1_tower/L833_inverse_weight_height_obstruction/_proof|proof keeps both inverse branches]].

There do not exist real `t`, positive constants `c,C`, and a finite
positive function `phi` on the positive integers such that

```text
c(z+1)^t <= phi(z) <= C(z+1)^t,
L_s phi(z) <= phi(z)                                  (1)
```

for every positive integer `z`, with fixed `s>0`.

The proof first iterates the even inverse branch, forcing `t<=s`.
It then uses the actual odd inverse chain
`z_j=2^j 3^(k-j)u-1`, with positive even `u`, to force `t>=s`.
At the only possible value `t=s`, normalization by `(z+1)^s`
makes the odd-branch coefficient exactly one. Every even contribution
still costs at least `c(5/6)^s` along that arbitrarily long chain.
The bounded normalized weight cannot pay the total cost.

## Disposition

The simple power-height potential cannot carry this inverse-tree
construction. A replacement must abandon the uniform two-sided
comparison with every fixed power, change the operator, or restrict its
domain using an actually proved source property. Any such change still
owes a finite original-height estimate and the missing implication to an
actual smaller predecessor on the same H1 future.

This proof consumes only positive guarded integer paths and elementary
inequalities. No external probabilistic or spectral theorem is imported,
and no computation is needed for its exposed finite-chain argument.
The result is author-recorded by Plasma AI at tier 0. It neither proves
E nor excludes a singular or source-conditioned weight.
