---
name: theory/g0_cycles/L2282_guarded_rational_return_controls/_proof
desc: "Compact 105-return recipes and exact checks for the two guarded rational controls."
tags: []
sources: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# theory/g0_cycles/L2282_guarded_rational_return_controls/_proof

***

This is an author-recorded finite construction. For a positive rational
with odd denominator, interpret v_2 and congruences in the usual way by
inverting the denominator. A rational hole at scale H is such a number h
with

\[
 2^H\le h<2^{H+1},\qquad h\equiv3\pmod4,\qquad 3h+1\ge2^{H+2}.
\]

A prescribed exponent word is literal when each e is exactly v_2(3x+1)
before replacing x by (3x+1)/2^e. A rational first return starts and ends
at holes, has no intermediate hole, and stays below 2^{H+2} throughout.
These are the rational analogues of the guards; ordinary integrality is
deliberately absent.

For an exponent word e_0,...,e_{K-1}, compose its row as
2^E y=3^K x+rho. Starting with (E,rho)=(0,0), append exponent e by
replacing rho with 3rho+2^E, then E with E+e. If
D=2^E-3^K>0, its unique positive fixed point is rho/D.
The evidence starts there and checks every prescribed valuation and
intermediate state, rather than inferring valuations from the formal row.

Use n=105, c=43 and the binary word

\[
 B_i=\left\lfloor\frac{43(i+1)}{105}\right\rfloor
     -\left\lfloor\frac{43i}{105}\right\rfloor,
 \quad 0\le i<105.
\]

At a zero use P=(1,2). At a one use R=(1,3,1), except at the
listed zero-based positions, where use Q=(1,1,3). Take H=14.
There are 62 P and 43 Q/R labels, so K=253, E=401 and
D=2^401-3^253 for either recipe.

| Q positions | gcd(D,rho) | Minimum hole | Maximum hole | Least sorted gap | 4 min(h)-3 max(h) |
| --- | --- | --- | --- | --- | --- |
| {63} | 53 | (22736,22737) | (30231,30232) | >62 | >250 |
| {4,21,26,43,48,65,87,104} | 1 | (21894,21895) | (29112,29113) | >60 | >240 |

The evidence reconstructs the 105 distinct holes in each row, all
intermediate paths, exact valuations, absence of earlier holes and top
exits, and rank(successor)=rank(source)+43 modulo 105. The displayed
open bounds use rational comparisons, not floating-point estimates.
All holes in the first recipe have denominator D/53; all in the second
have denominator D. In particular neither construction is integral.

## Why binary commutator primes do not suffice

In the first recipe, cut at positions 82 and 104. The lumped P/C words,
where C forgets Q versus R, begin PC and CP and have the same remaining
binary suffix. But the Q positions in the two full cyclic readings are
86 and 64. Let C_i,C_j denote their full carries, and B_i,B_j the
carries after replacing that Q by R. Direct composition gives

\[
 B_j-B_i\equiv48\pmod{53},\qquad
 (C_j-B_j)-(C_i-B_i)\equiv5\pmod{53}.
\]

Thus C_j-C_i vanishes modulo 53 although the binary commutator does
not. A common binary suffix is not a common decorated suffix. This
defeats a proposed fixed-prime comparison using only the P/Q/R
pairwise differences and the guarded real ordering. It does not
defeat a comparison that additionally uses ordinary integer closure.

All cyclic carry tests are in fact one divisibility condition. If a
return row has parameters (k,e,r), then

\[
 2^e C_{i+1}=3^k C_i+rD.
\]

Since gcd(D,6)=1, gcd(D,C_{i+1})=gcd(D,C_i). Requiring D to divide
every cyclic carry supplies no additional independent congruences.
For a fixed P/C skeleton, replacing R by Q at a position changes the
full carry by -12 times 2^{E_before}3^{K_after}; the same choices
must be retained in every cyclic reading.

## Why geometric sparsity does not suffice

For the second recipe, epsilon=8/43 and gamma=43/105. The entropy
coefficient used by the explicit-measure consumer is

\[
 A_\mu(\gamma,\epsilon)
 =\frac{\mu\gamma h_2(\epsilon)}{(2+\gamma)\log_2 3}.
\]

At mu=143/10, A_mu>1 is exactly the checked integer comparison

\[
 (43^{43})^{143}>3^{2530}(8^8 35^{35})^{143}.
\]

Hence guarded rational geometry and large real gaps do not force the
sufficient density threshold A_mu<1. This concerns an upper bound on
entropy derived from density; it is not a lower bound on the actual
context entropy of the displayed word.

## Controls and scope

The same affine composition preserves the positive 3x-1 cycles
(5,7) and (17,25,37,55,41,61,91), and the 5x+1 cycles
(13,33,83) and (17,43,27); the evidence checks their exact rows.
No exclusion is inferred from affine composition alone. The missing
ordinary integer divisibility is exactly what distinguishes these
rational controls from a counterexample to L526.
