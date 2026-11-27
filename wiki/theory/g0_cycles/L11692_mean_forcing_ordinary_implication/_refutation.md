---
name: theory/g0_cycles/L11692_mean_forcing_ordinary_implication/_refutation
desc: "Bounded odd forcing with mean one does not restore pointwise forcing one."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11692_mean_forcing_ordinary_implication/_refutation

***

Use the literal word in
`phase_certificates/evidence/assets/binary_small_weight_obstruction.json`.
It has (K,A)=(15601,24727), D>0 and rational phases r_i=C_i/D.
Set u_i=2 floor(r_i/2)+1, so u_i is odd and |u_i-r_i|<1: the odd
numerator and denominator exclude an even integer r_i. Define
s_i=2^a_i u_(i+1)-3u_i. Its odd next phase gives the exact clock a_i;
the phases remain positive. Put t_j=2^a_(j-1)-3 in {-1,1}. Then

    delta=sum s_i-K=sum_j t_j(u_j-r_j)

is an even integer of magnitude below K. Adjust |delta|/2 distinct
phases by u_j -> u_j-2 sign(delta)t_j. This makes the mean forcing
exactly one and keeps |u_j-r_j|<3. On the specified input seven
adjustments at j=0,...,6 suffice. The exact checker verifies distinctness,
minimum 346801 and maximum 2958088502827127187081. The forcing histogram is

    -11:2, -5:377, -3:1672, -1:3569, 1:4395,
      3:3491, 5:1722, 7:372, 11:1.

These multiplicities sum to K and the weighted sum is K. Nevertheless
11206 forcing values differ from one. The bound
|s_i-1|<3(2^a_i+3) follows from the phase errors and is checked exactly.
This refutes the statement at its stated high, distinct integral domain.

The countermodel has variable forcing, including negative values. It
does not satisfy full ordinary admission. Requiring positive odd s_i
and mean one would already force all s_i=1. No claim is made against
that stronger, pointwise equivalent requirement.

The [[research/g0_cycles/nonaffine_words/source_selection/forcing|same-itinerary forcing correction]] has unique rational correction (r_i-u_i)/2. Integral correction is
equivalent to the original full admission, not a new literal descent.
The missing ordinary-source theorem must retain the pointwise equation.
