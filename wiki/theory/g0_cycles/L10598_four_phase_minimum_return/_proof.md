---
name: theory/g0_cycles/L10598_four_phase_minimum_return/_proof
desc: "A source-selected minimum of six rotations gives a four-original-phase root, cancels 186793, and closes a lower five-cycle with conductor13."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10598_four_phase_minimum_return/_proof

***

Compute the balanced profiles H^j from the original source word,
then take their pointwise minimum over J. This source-only operation
gives exactly the displayed height and hence

    v=e+Delta h=(2,1,2,2,1) repeated three times.

Its minimum differs from every selected profile. The rational return
and strict maximum bound therefore follow from
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]].
The carry sum is C_h=90594605=485*186793 and the original determinant
is2428309=13*186793. Thus the root is485/13. Numerator iteration gives

    3*485+13=4*367,
    3*367+13=2*557,
    3*557+13=4*421,
    3*421+13=4*319,
    3*319+13=2*485.

All numerators are odd and distinct, proving exact valuations, full
closure and primitive period five. None is divisible by13, so the
remaining conductor is precisely13. It is not removed by the
cancellation of186793.

Here is a source-equation derivation of the root coefficients, rather
than a fit to that root. For shifted profiles p^j choose j_i attaining
their minimum h_i; write w_i=m^(K-1-i)2^S(i) and
R^j_i=2^(p^j_i)x_(i+j). Define z_i=R^(j_(i-1))_i with cyclic strand
indices. The actual source row at i gives

    (Lz)_i=b 2^h_i+m(R^(j_i)_i-R^(j_(i-1))_i).

Since sum_i w_i (Lz)_i=D z_0, rearranging yields

    R^h_0=R^(j_(K-1))_0
      +(m/D)sum_i w_i(R^(j_(i-1))_i-R^(j_i)_i).

Dividing by 2^h_0 and collecting actual original phase coefficients
for this J gives exactly the four-phase identity in the statement.
The evidence reconstructs the minimizing strands and coefficients
from the source profiles, then separately checks the identity and all
five target rows. The source's fifteen phases are distinct; its
maximum is the displayed value, so the rank comparison refers to the
original primitive source, never a repetition of it.
