---
name: theory/g0_cycles/L2436_top_clock_forcing_tail/_proof
desc: "Positive Green weights bound the omitted forcing and select at most one ordinary integer; deep words distinguish tail and residue tests."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2436_top_clock_forcing_tail/_proof

Compose all K normalized rows
2^(s_i)c_(i+1)=3c_i+2^(L_i), beginning at a maximum clock j.
Closure and division by 2^R give exactly

\[
 x_j=\frac1\Delta\sum_{t=0}^{K-1}
       3^{K-1-t}2^{S_t}2^{L_{j+t}-R}.
\]

Mechanical prefix sums satisfy |S_t-tA/K|<1. With
Lambda=log(2^A/3^K)>0,

\[
 W_t<\frac{2}{3d}\exp(-(1-t/K)\Lambda)<\frac2{3d}.
\]

An omitted level has L_(j+t)-R<=-r-1. Its positive contribution is
less than 1/(3d2^r). Summing at most K terms proves the tail bound.
Positivity proves the assertion about a nonempty tail. An interval
(H_r,H_r+tau), tau<1, has at most one integer, which must be
floor(H_r)+1. This integer must also be odd, lie strictly below the
upper endpoint, and satisfy every exact past/future congruence.
If no term is omitted use x_j=H_r, not the strict-tail candidate rule.

The original physical prefix exponent is
S_t+L_(j+t)-R=A_(j+t)-A_j>=0. Thus the retained numerator is a
literal subset of the positive carry numerator. This provides a
transparent check on both the identity and the choice of retained
terms. The theorem neither replaces the source by this subset nor
asserts that the subset numerator is below Delta.

## Deep exact witnesses

For w=(180,1^305), K=306,A=485, the canonical range is 179.
At a maximum-clock phase that is also the minimum physical state,
r=19 keeps 34 terms and omits 272. The bound is below 1/4;
the only candidate is 978 and it lies outside the strict tail interval.
The actual rational state is between 977 and 978.

For w=(9127,1^15600), K=15601,A=24727, the range is 9126.
The choice r=31 keeps 54 terms and omits 15547, again with bound
below 1/4. This interval admits candidate 54961. However the last
nine physical exponents at that phase require x=22193 modulo 39366,
whereas 54961 is 15595 modulo 39366. The exact residue rejects
what the tail estimate alone leaves possible. These are fixed rational
words, not ordinary counterexamples or a uniform exclusion theorem.

## Sign and multiplier controls

For an odd multiplier b>2 and forcing epsilon in {1,-1}, a positive
source has Delta=2^A-b^K with the sign of epsilon. The signed weights
epsilon*b^(K-1-t)2^S_t/Delta are positive. Put
delta_*=1-exp(-abs(A log2-K log b)). The same proof, factoring
the denominator by the larger of 2^A and b^K, bounds each weight
by 2/(b delta_*), and the tail by K/(b delta_*2^r).

The positive 3x-1 cycles through 5 and 17 and the positive 5x+1
cycles through 13 and 17 satisfy these identities and their exact
residue constraints. Therefore the normal form, tail estimate and
residue necessity alone are not a sign-specific exclusion. A uniform
contradiction for 3x+1 is a separate, presently open step.
