---
name: theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/_proof
desc: "Full-conductor expanding heads obstruct fixed or sub-height arithmetic cells."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/_proof

***

Choose O,M with M>=O>=1 and 1<A=3^O/2^M<b. Such choices, with A
tending to one from above, follow from irrationality of log_2(3).
Choose a word with these counts and carry C, so its inverse into z
is m=(2^M z-C)/3^O. For a ternary modulus Q the congruence

```text
(2^M-3^O)z=C mod 3^O Q
```

has a solution because 2^M-3^O is a ternary unit. It implies both
the full source guard and m=z mod Q. In a size bin [R,bR), the
interval A R+C/2^M<=z<bR has length asymptotic to (b-A)R. Along
a subsequence where Q_j/b^j tends to zero, it contains a member of
the progression modulo 3^O Q_j, tending to infinity. Both m and z
are positive in the same bin and residue cell. Full integrality
forces all intermediate parities and positive states of the head.

Iterating g>=h+K_s g along it gives g(z)>A^s g(m). The common H
value is positive since g>=h>0. But the ansatz gives g(m)/g(z)=(m/z)^a,
and A^s(m/z)^a tends to A^(s-a)>1. This is a contradiction. No bound
on H across bins is used. A globally valid ansatz of this form must
therefore have Q_j/b^j bounded below away from zero eventually.

## Additional finite valuation coordinates

Take the words 1^O0^(M-O) with A tending to one from above. Their
negative rational fixed points

```text
r=-(3^O-2^O)/(3^O-2^M)
```

tend to negative infinity. Choose one distinct from the finitely many
zeros of u_i x+v_i. The nonzero rational values u_i r+v_i then have
finite ternary valuations; r has ternary-unit denominator. Refine the
congruence by a fixed extra ternary power so that both endpoints
approximate r beyond all these valuations. Their valuation coordinates
are equal. The fixed refinement leaves Q_j/b^j tending to zero along
the chosen subsequence, so the preceding contradiction persists.
An identically zero form is excluded; an isolated positive zero is
avoided by the sufficiently large witnessing endpoints.

## Exact finite certificates

At s=2,a=3/10, b=2 and Q=3^k for k=1,...,6, the actual one-odd
heads m->z have endpoint pairs

```text
(17,26), (17,26), (161,242), (161,242),
(2429,3644), (4373,6560).
```

Each pair has the same residue and bin. For k=6 both residues are
728 modulo 729 and both lie in [4096,8192). The guard is
2*6560-1=3*4373, and the proposed inequality requires
1>(9/4)(4373/6560)^(3/10), which is false. Raising to the tenth
power is an exact integer comparison.

Quarter-octave bins and v_3(x+1) also fail: the actual word 110 is
5827->8741->13112->6556, with guard 8*6556-5=9*5827.
The endpoints have residue 724 modulo 729, bin floor(4log_2 x)=50,
and valuation zero. The composed coefficient
(9/8)^2(5827/6556)^(3/10)>1, again checked by its tenth power.
Every state of these finite certificates is below 2^24.

Uniform refinement to 3^8 separates the coarse pair; 3^7 separates
the quarter-bin pair. Distinguishing the actual integers repairs this
particular identification, with no uniform growth bound yet obtained.

## Controls and scope

The actual 3x-1 cycle 5,7,10 has clock 9/8 and independently forbids
a strict positive supersolution. For 5x+1 the actual head 17 --1100-->
27 has clock 25/16 and gives a finite folded-state obstruction. This
does not prove a divergent five-map orbit. Exact-integer finite
resolvents remain feasible for both positive maps, as
[[theory/models_computation/pair_trace/L6066_green_source_flux/_index|L6066 proves by positive-cycle contraction]]. This contextual comparison is not a premise of the obstruction.
