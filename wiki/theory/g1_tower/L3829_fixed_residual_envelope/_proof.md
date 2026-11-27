---
name: theory/g1_tower/L3829_fixed_residual_envelope/_proof
desc: "Least positive representatives of capped valuation cells prove the exact residual envelope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3829_fixed_residual_envelope/_proof

***

This is the author-recorded proof of [[theory/g1_tower/L3829_fixed_residual_envelope/_index|L3829]]. All comparisons
below are between exact rationals.

For each cell put m=2^u. Three is invertible modulo m, including the
trivial modulus m=1. The admissible t form one residue class modulo m
subject to positivity of t and 3^z t+epsilon k. Since gcd(m,k)=1,
any k consecutive members cover every residue modulo k, so at least one
is coprime to k. The specified least t exists and is found in the stated
finite interval. Set x=3^z t+epsilon k, y=3^z t. Then x,y are positive,
gcd(x,y)=gcd(y,k)=1, 2^u divides x and 3^z divides y. Their actual
capped valuation factor is at least 2^u/(kt).

Conversely, let x,y be any admissible pair and put

\[
 u=\min(v_2(x),N),\quad z=\min(v_3(y),S),\quad
 t=y/3^z,\quad\epsilon=(x-y)/k.
\]

This t belongs to the corresponding cell. Replacing it by that cell's
least admissible representative cannot decrease 2^u/(kt), which equals
the original pair's factor. Thus every pair's factor is bounded by the
largest cell value. Each cell produces an actual admissible pair with
at least its cell value, and the preceding bound applies to that pair
as well. The largest cell value is therefore attained by an actual pair
and is the asserted global maximum.

For the description of all maximizers, x-y is odd, so x and y have
opposite parity. If v2(x)>0 then y is odd, and the factor in lowest terms
has numerator 2^min(v2(x),N) and denominator
\((y/3^{\min(v_3(y),S)})k\), which is odd. If the capped binary
valuation is zero, the reduced numerator is one and the denominator
is the same displayed integer, possibly even. In both cases no factor
of k cancels because k is odd; hence k divides B, and
\(y=3^z B/k\) for z=min(v3(y),S)<=S. This proves that the finite
list contains every maximizing pair. Testing positivity, coprimality,
and equality with E_k discards any extra list members.

The argument also covers N=0 or S=0. It makes no statement about
maximizing over an unbounded set of k, a cofinal word, or both rational
center heights. [[theory/g1_tower/L3828_primitive_center_renewal/_index|The center-price inequality]] is needed
to interpret the envelope as an upper bound for a center's margin.

## Verification

The universal argument is author-recorded and unreviewed. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|portable finite checks]] use exact integer/Fraction
arithmetic and independently enumerate small domains containing a least
representative of every cell. Neither those checks nor this proof
establishes the cofinal supplier for L527.
