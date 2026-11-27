---
name: theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction/_proof
desc: "Normalization bounds the output on integers congruent to two modulo three, which contain arbitrarily long all-odd segments."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction/_proof

Let X(n)=(x(n),Z(n)) be the canonical state and H(n)=rX(n).
Stochasticity of the phase letters and nonnegative coupling imply

    x(n)>=m*1, m=min_i(a_I)_i>0,

for every n>=1. The odd dynamic row restricted to the phase is

    (rT-rC)_I=sQ-sC_II-tC_OI=sQ.

It is nonzero and has entry sum s*1>0. Thus every native odd step
greater than one decreases H by at least

    delta=m*(s*1)>0.                                 (1)

Here the bound is applied to the positive canonical prefix state in
the comparison H(2n+1)>=H(3n+2); normalization supplies any additional
nonnegative difference.

On the other hand normalization gives X(3n+2)<=C X(n). The two
zero-row hypotheses therefore imply

    H(3n+2) <= (s C_IO+t C_OO) Z(n) <= K, n>=1,        (2)

for a fixed finite K, because the remainder states are bounded above.
No boundedness of the phase states is asserted.

For any k>=1 start at N=3*2^k-1. This integer is 2 modulo 3, so
(2) bounds its output by K. It has exactly the following first k
native odd transitions:

    N_j=3^(j+1)*2^(k-j)-1, 0<=j<=k.

Every input N_j with j<k is odd and greater than one. Summing (1)
along them gives H(N)>=H(N_k)+k*delta>=k*delta, since H is
nonnegative. This contradicts (2) for arbitrarily large k.
Hence no weak certificate has the stated properties.
