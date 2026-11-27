---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/arithmetic_repairs
desc: "Finite improvements from extra fixed primes and the exact balanced-clock scope of a two-term cycle comparison."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/arithmetic_repairs

***

These are scoped repairs of the supplier in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|the complete-word sketch]]. They use the published fixed
dimension result, not a constant asserted uniform in support or places.
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's Theorem 2]] is
the external published premise; its local application is the one proved
in L11803. The additional finite searches use the complete cover in
L11804, with its height and content proof reinterpreted at a larger fixed
set of places.

## A larger fixed set of places

Adjoin the specified primes {7,11,107} to {2,3}. These are present in the
finite 27-word controls: 7 is a local toll and 11*107=1177 is a composed
link toll. They are not an exhaustive list of the path's local toll
primes (the retained normalized edge tolls are 1,7,1,1,5). Define out_S and h_S
using this larger *fixed* set, retaining the same formula for W_star and
the same center heights. The full-content and height proofs survive:
h_S still divides every shifted numerator, is coprime to the common
denominator, and out_S(Q_b)/h_S is an integer. Thus the same complete
finite cover applies. The consumer's constant now also depends on this S.

`extra_places.py` exhausts the price ranges below the old minima plus one.
It gives exact global nondegenerate minima on the same 27 word:

| cuts | old S={2,3} minimum | larger-S minimum | centers | residuals |
|---|---|---|---|---|
| (0,1,2) | 16 | 8 | (0,0,0) | (1,7) |
| (0,1,3) | 128 | 32 | (0,0,-1/4) | (4,-132) |
| (0,2,3) | 144 | 8 | (0,0,0) | (1177,1) |

Here 1177=11*107 and -132=-2^2*3*11. Every displayed full outside gcd
is one. The searches cover all rational centers below their threshold,
using the proved height bounds rather than an arbitrary denominator cap.

**Quantitative gap:** extra fixed primes do produce actual finite price
improvements. They do not evade the consumer: Evertse applies with the
enlarged fixed set as well. Letting the set grow to make every residual
smooth leaves an unbounded-S constant, which is not controlled here.
Neither a uniform fixed set for all needed cofinal residuals nor a priced
growing-S theorem is supplied. This is a failed quantitative repair, not
a prohibition on using other arithmetic of the tolls.

## The two-term closed-path reduction

For a closed generalized positive path (initial bank = terminal bank),
write r_i=C_i/(2^K_i m_(i+1)). Then

    3^S/2^N=prod(1-r_i),
    0<r_i<=2^(-rho K_i),
    0<1-3^S/2^N<=sum 2^(-rho K_i).                 (Cyc)

This eliminates every intermediate bank and uses only two smooth numbers.
The fixed-dimensional comparison uses Evertse Theorem 2 applied
to (2^N,-3^S), T={infinity}, gives, for each fixed epsilon>0,

    1-3^S/2^N >= c(epsilon) 2^(-epsilon N).

There is no zero subsum because positivity of the cycle tolls forces
2^N>3^S. Combining with (Cyc) excludes large cycles whose every K_i is
at least theta*N for a fixed theta>0, by choosing epsilon<rho*theta.
That is only a bounded, balanced-clock regime. For growing excursion
length, min K_i/N may tend to zero. No single epsilon then makes the
inequalities incompatible, and changing epsilon with the length requires
control of c(epsilon) not provided by the source.

The same issue remains if one substitutes a polynomial two-logarithm
lower bound: it would compare the least clock to log N, leaving arbitrarily
long excursions with small clocks relative to their total. No such external
bound is consumed here. The attempted two-term reduction therefore
does not prove arbitrary-length PC_h(b). The original one-source path and
all joining-bank prices must stay in any subsequent repair.
