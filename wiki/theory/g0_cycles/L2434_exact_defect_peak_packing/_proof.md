---
name: theory/g0_cycles/L2434_exact_defect_peak_packing/_proof
desc: "An exact-defect product inequality and packing of distinct odd multiples prove the peak-height estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:41:50Z
---

# theory/g0_cycles/L2434_exact_defect_peak_packing/_proof

Use the complete descent coordinates of
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|L2917]]:

\[
 v_i-1=2^{q_i}\ell_i,\qquad
 \ell_i+1=2^{s_i}t_i,\qquad v_{i+1}=3^{s_i}t_i,
\]

where q_i,s_i>=1 and both ell_i,t_i are positive odd integers.
The physical block is (q_i+1,1^(s_i-1)), so
sum s_i=K and sum(q_i+s_i)=A. In particular

\[
 \prod_i\frac{v_i+2^{q_i}-1}{v_i}=\frac{2^A}{3^K}>1.
\]

Put beta=1-1/p, and

\[
 u_i=\frac{2^{q_i}-1}{v_i+2^{q_i}-1}
     =\frac{1-2^{-q_i}}{2^{s_i}t_i}.
\]

Then d=1-product(1-u_i), and the elementary product inequality gives

\[
 d\le\sum_i u_i
  <\sum_i\frac{(3/2)^{s_i}}{v_{i+1}}
  \le\frac R V\sum_i(3/2)^{s_i}.                 \tag{1}
\]

Sort s_i in decreasing order. For the first j indices the endpoints
are distinct positive odd multiples of 3^(s_(j)), all at most V.
Consequently (2j-1)3^(s_(j))<=V, and

\[
 \sum_i(3/2)^{s_i}
 \le V^\beta\sum_{j=1}^n(2j-1)^{-\beta}
 \le V^\beta\frac{(2n)^{1-\beta}}{2(1-\beta)}.   \tag{2}
\]

The last inequality integrates the convex function x^(-beta) over
the unit cells centered at j-1/2; its singularity at zero is integrable.
Combining (1) and (2) and raising to p proves

\[
 V<2(p/2)^p R^p n d^{-p}.
\]

This is the exact use of ordinary integrality and primitivity.
Positive rational quotients t_i do not supply the odd-integer lattice.
The maximum physical odd state is a descent state, so
V=3(X+1)/2; replacing this equality by a strict inequality is invalid.

For the constant, 3^200<2^317 gives p<317/200, and
2(p/2)^p is increasing for p>=1. The exact comparison

\[
 2^{200}317^{317}125^{200}<400^{317}173^{200}
\]

therefore proves 2(p/2)^p<173/125. Likewise

\[
 2^{200}317^{317}3^{117}1000^{200}<400^{317}2631^{200}
\]

proves 2(p/2)^p 3^(p-1)<2631/1000. For a common-height W return
from hole h, its descent state is (3h+1)/2, so its peak coordinate
is 9(h+1)/4. The
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|literal
guards of L2915]] put these peaks in [3b,9b/2], and each return
has at least two odd steps. Thus the peak ratio is at most 3/2
and n<=K/2, and
one obtains X<(877/1000)K d^(-p), hence X^5 d^8<K^5.
This consequence uses the common-height hypotheses, whereas the
principal inequality does not. The exact defect d must not be
replaced globally by A log2-K log3.

Positive unit forcing supplies d>0 and the positive reset increments.
The analogous sign is reversed for 3x-1; multiplier five changes both
the endpoint lattice and p. The shared evidence retains their ordinary
comparison cycles. No exclusion of those cycles is a consequence here.
