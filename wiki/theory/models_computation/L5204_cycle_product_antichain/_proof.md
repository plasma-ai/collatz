---
name: theory/models_computation/L5204_cycle_product_antichain/_proof
desc: "A centered branch identity telescopes, and each resulting factor is strictly increasing."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# theory/models_computation/L5204_cycle_product_antichain/_proof

For [[theory/models_computation/L5204_cycle_product_antichain/_index|the stated positive map]],
put c=s/(2(m-1)). Each branch satisfies

    n_(i+1)+c = m^e_i (n_i/2+c).

All factors are positive. Multiplying and cancelling the cyclic
product of n_i+c gives

    product_i (n_i+c)/(n_i/2+c) = m^k.

Substitution of c gives the stated identity. On x>0 the factor

    f(x)=(2(m-1)x+s)/((m-1)x+s)

has derivative (m-1)s/((m-1)x+s)^2>0. If one paired label list were
coordinatewise below the other with at least one strict inequality,
its product would be strictly smaller. Both products equal m^k,
a contradiction. Permuting labels does not change either product.

At offset s=5 the words 11100 and 11010 give respectively
(19,31,49,76,38) and (23,37,58,29,46). The maximum decreases
76 to 58, but the sorted lists cross. These are genuine integer
cycles of offset 5; their unit-normalized cycles are rational.
The theorem concerns both classes and therefore cannot distinguish
unit integer closure from rational closure.
