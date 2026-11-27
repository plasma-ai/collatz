---
name: theory/models_computation/tao_power_rate/L1172_permutation_tree_coherence
title: 'L1172: permutation coherence and the positive tree partition'
desc: Every value-independent permutation average retains coherent early heads; binary swap averages have an exact positive partition with dependent charges.
tags: []
sources: []
id: L1172
statement: Let sigma=log_2 3, fix 0<alpha<sigma/2 and 2alpha<s<sigma, and put k=floor(alpha n), xi=2^floor(sn). For every probability law nu on permutations of k coordinates independent of the geometric letters a_i, the ambient-modulus average Z(a)=E_(pi~nu)e(-xi Y_k(pi a)/3^n) satisfies E|Z-1|<=C exp(-cn) and E|Z|^2>=1-C exp(-cn), with C,c independent of nu. For a binary tree of coordinate blocks, average the two child orders at each node. If A_v,B_v are its actual child products at their inherited frequencies, put kappa_v=|A_v+B_v|^2/(2(|A_v|^2+|B_v|^2)), or one when both vanish. Then |Z|^2=E_fair product_v kappa_v. In particular an early coherent head has P(sum_v -log kappa_v>=delta)<=C exp(-cn)/(1-exp(-delta)) for every fixed delta>0. At full matching length and conductor, an exponential lower tail for the sum of charges implies (H).
status: proved
tier: 0
depends_on: [L1169]
created: '2026-10-24T21:00:00Z'
updated: 2026-10-24T21:09:00Z
---

# L1172: permutation coherence and the positive tree partition

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1172_permutation_tree_coherence/_proof|_proof]]: Affine concatenation gives the tree partition, and a fractional moment plus exchangeability preserves coherence under every value-independent permutation average.

***

## Statement

For sigma=log_2 3, fix 0<alpha<sigma/2 and 2alpha<s<sigma.
At ambient conductor n let k=floor(alpha n), xi=2^floor(sn).
Every probability distribution on permutations of these k coordinates
that is independent of their letter values satisfies

    E|Z-1|<=C exp(-cn),    E|Z|^2>=1-C exp(-cn),

where Z is the permutation average of e(-xi Y_k/3^n). The constants
are uniform in the choice of permutation distribution.

For binary child-swap averaging, the exact recursion uses both
inherited frequency arguments. If A_v and B_v are the two child
products and

    kappa_v=|A_v+B_v|^2/[2(|A_v|^2+|B_v|^2)],

with value one at zero denominator, then

    |Z|^2=E_fair product_v kappa_v.

The fair order choices are independent; the charges -log kappa_v
are not. On the early coherent family their total charge exceeds
any fixed delta>0 with probability at most
C exp(-cn)/(1-exp(-delta)). The full-length lower-tail statement
needed for joint mixing remains open.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|L1169 supplies the finite half moment and exact ordinary phase lift for the coherent family]].
The [proof](_proof.md) re-derives the pre-averaging bound and gives the
tree recursion, partition identity, and full-length sufficient criterion.

## Standing and verification

**Proved, author-recorded (tier 0).** The proof is algebra, exchangeability,
and a geometric Chernoff bound. No finite sample is a premise, and no
independent review or Lean proof is retained. Sign reversal preserves all
moduli. The early-head half moment uses base three and fails at base five.
No individual positive-integer orbit is constrained.

## Roadmap

There is no gap in the stated identities or early-head obstruction.
The full-length dependent charge lower tail is open. The
[[research/models_computation/tao_power_rate/tree_and_pinning|research comparison separates tree orbits from full composition fibers and specifies the missing global estimate]].
Early coherence does not refute full-length mixing or the power-density target.
