---
name: theory/g0_cycles/L2174_averaging_integrality_obstruction/_proof
desc: >-
  Complete author-recorded argument with its hypotheses and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2174_averaging_integrality_obstruction/_proof

For the length-K positive integer word e of total E, define the cyclic
weighted shift F u_i=2^(e_i)u_(i+1); then F^K=2^E I. Let each w_t have
coordinate sum one and obey w_(t+1)=2^(-f_t)F w_t, where f is a positive
integer word repeated with period l and total H. The transport gives

    w_(t+Kl)=2^(lE-KH) w_t.

Taking coordinate sums, which are one at both times, proves lE=KH.
This does not require periodic weights, positivity, or integrality of
the weights. Reducing the rational number E/K gives the divisibility
K/gcd(K,E) | l. It restricts the stated transport, not every conceivable
averaging or replacement construction.

For the actual offset-59 integer source in the statement, take

    w_0=(3/20,0,17/20,0,0,0),
    w_1=(0,3/20,0,17/20,0,0),
    w_2=(16/45,7/15,0,0,0,8/45).

These are nonnegative and have coordinate sum one. Their multiplier
moments sum_i 2^(e_i)w_(t,i) are respectively 2,4,4. With f=(1,2,2),
define balanced corrections by

    c_0=0,
    180 c_1=(64,84,-27,0,-153,32),
    180 c_2=(-37,-32,69,0,0,0).

Direct substitution gives sum c_t=0, c_t.P=0, and

    w_(t+1)=2^(-f_t)F w_t+c_t,

cyclically modulo three. Consequently z_t=w_t.P has values
(1357,2183,1711)/5 and satisfies 3z_t+59=2^(f_t)z_(t+1).
This is a positive shorter rational cycle. The affine return multiplier
is 3^3/2^5=27/32, so its fixed point is unique. No change of weights
can make that same short word integral at offset 59.

When the weights are also required to have period three, the bare
transport equations for each of the six length-three positive exponent
words with total five have unique rational weights. Each has a negative
entry. The corrected periodic weights above therefore repair a real
convex feasibility failure. They do not repair the integer denominator.

For a general actual offset-c source and mass-one weights, dotting the
original rows gives 3z_t+c=2^(f_t)z_(t+1) whenever the stated transport
plus zero correction holds. This algebra does not assert that z_t is
an odd ordinary integer. The literal offset-59 example demonstrates
that this additional assertion needs its own argument.
