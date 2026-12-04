---
name: theory/g0_cycles/L2713_zero_block_carry_transfer/_proof
desc: "A complete zero-height block transports an exact dyadic entrance lattice to a ternary exit lattice, with a terminal valuation exclusion."
tags: []
sources: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T02:53:09Z
---

# theory/g0_cycles/L2713_zero_block_carry_transfer/_proof

***

At each zero-height input the source forcing of both P and Q is
one, so U evolves homogeneously and S has forcing two. Unrolling
proves the two displayed block equations. The initial U is even
and the terminal U is odd; hence c=v2(U_i) and r<=c.

A target has q=0 inside the block. Its difference k=R-P therefore
satisfies 2^c k_e=3^r k_i. Since three is odd, integer k_e is
equivalent to 2^c dividing k_i. Write k_i=2^c z. After a proper
prefix of total d<c, k is divisible by 2^(c-d), so the target
remains odd because P is odd. All divisions are exact. The target
and S-R each have positive forcing one, so their initial positivity
propagates to the endpoint.

Since P_i and Q_i are positive odd integers, 0<P_i+2^c z<S_i
is precisely the interval of integers stated on the card. The only
remaining terminal condition is R_e not divisible by 2^(H_e+1),
which excludes the stated residue of z because 3^r is invertible
modulo this power of two. There are no adjustable internal heights.

The factor 3^r/2^c in homogeneous transport is positive and
U keeps its sign. Thus Euclidean division by signed U preserves
A and scales eta by that same factor. Integrality forces
eta_i=2^c j and gives eta_e=3^r j, with the stated range.

For a full half-target the separate coefficient seam remains
A_t=-A_0-1 and eta_t=eta_0, by
[[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|the full carry identity]].
Constancy on zero blocks does not replace this seam. At actual
odd forcing f the same homogeneous calculation holds for k=R-fP
when the reference fP is ordinary and the unit U is integral.
The complement then has forcing f. This extension does not turn
a changed-forcing source into an ordinary unit source.

## Sharpness and the next edge

The paired paths (15,23,35) and (3,5,1), with physical words
(1,1) and (1,4), have heights (0,0,3) and U=(12,18,27).
The legal local target (7,11,17) has k=(-8,-12,-18), A=-1
and eta=(4,6,9). Thus the odd-part parameter j need not vanish.

Starting instead at (79,67) gives 36 entrance candidates and
exactly 34 surviving the terminal height test. The forbidden z
class is 5 modulo 16. For example 99 -> 149 -> 224 is integral
but v2(224)=5 exceeds the terminal height three.

Even when the odd part is one, a zero remainder need not survive
the next nonzero-height edge. On phases 20--23 of the ordinary
paths in [[theory/g0_cycles/L2712_crossing_amplitude_descent/_index|the local amplitude counterexample]],
one has

```text
U=(-4,-6,-9,25),
R=(10729219971819,16093829957729,24140744936594,18105558702446),
q=(0,0,1,1),    k=(8,12,18,-18),    eta=(0,0,0,7).
```

Every target phase is positive, integral and in the actual strip.
This refutes vanishing-remainder propagation beyond the compressed
block, not the existence of a compatible global target.

All 107 retained targets in five occupied changed-forcing strips
are replayed; their 49 zero-block instances satisfy the complete
operation. They are tests after target supply, not a supply theorem.
