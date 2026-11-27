---
name: research/g0_cycles/nonaffine_words/residue_lag_transport/resonance
desc: "Adjacent residue resonance, its nonadjacent repair, and the exact three-tap limitation."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/residue_lag_transport/resonance

***

The [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|two-clock lag theorem]]
has a simple adjacent specialization. For a primitive word over
{1,1+2h}, put O=1+2^h and tcoef=2^(1+h). Then

\[
 f_j=(e_{j-1}+e_j)/2,\qquad
 Y_j=\frac{2^{e_{j-1}}X_j+tcoef\,X_{j-1}}
           {2^{e_{j-1}}+tcoef}.
\]

These are strict convex values with literal edges. If gcd(O,D)=1,
the normalized two-tap coefficients (1/O,tcoef/O) have D-unit
denominators. Full conductor transport gives q(f)|q(w). Since
2^(1+2h)=2 modulo O,

\[
 \gcd(O,D)=\gcd(O,2^K-3^K).
\]

This is a count-derived admission proof, not a presumed target cycle.
For h=1 or h=3 the odd denominator is 3 or 9 and the guard is automatic.
For h=2 it is 5 and the guard is automatic at odd K. These consequences
exclude a least ordinary countercycle in their stated domain. They do
not assert that no other forcing has such cycles.

## The five-resonance and a source-selected lag

For an integer multiplier-three cycle with letters 1 and 5,
2^e=2 modulo 5, so X_(j+1)+d=-(X_j+d) modulo 5. A nonzero alternating
defect at even K makes adjacent midpoint admission fail. In ordinary
notation the extra adjacent condition is 5D|C(w)+D, beyond D|C(w).
On the other hand X_j=X_(j-2) modulo 5. If no two 5s are adjacent,
two-step clocks take values 2 and 6. Lag t=2, r=2, g=4 has admission
modulus N=5 and gives a literal integer descent. The phase residues
therefore select a useful separation which an adjacent rule misses.

For w of length twenty with 5s at positions 0,6,13, the native forcing
is d=161636579, with minimum 1829198749>3d and maximum 25780395583.
The exact targets are:

| Lag, with r=2 | Window clocks | Actual target period | Target maximum |
| --- | --- | --- | --- |
| 1 | 1,5 | 20 | 94312601699/5, nonintegral |
| 2 | 2,6 | 20 | 14250603511 |
| 10 | 14,18 | 10 | 10402025239 |

The last two rows preserve the same integer forcing d. The period-ten
word is (3,1,1,3,1,1,3,1,1,1), presented twice only to keep the original
counts. Its actual period is independently checked. There is no
equal-count half in this source: every ten-letter clock is 2 modulo 4,
whereas A/2=16 is 0 modulo 4.

## The remaining lag failure

The clustered word (5,5,5,1^17) has the same native forcing, minimum
726245149>3d and maximum 874633827583. Its only eligible two-level
lags are 1 and 19; all six proper interpolations have denominator 5.
All intermediate lags have at least three window-clock levels. Thus
universal native lag admission is false, while ordinary coverage is open.

Three consecutive positive taps with zero carries cannot repair all four
adjacent patterns occurring in this word. After removing their common
prefix factor the rows would be

\[
 U=4a+2b+c,\ V=64a+2b+c,\ W=64a+32b+c,\ Z=1024a+32b+c.
\]

For a,b,c>0 these satisfy U<V<W<Z and Z+16U=16V+W. If all four
are a common positive factor times powers of two, normalize U=1,
V=2^r,W=2^s,Z=2^u, with 0<r<s<u. Then
2^s(2^(u-s)-1)=16(2^r-1). Comparing exact valuations gives s=4,
then u=r+4. Solving V-U and W-V gives
a=(2^r-1)/60 and b=(16-2^r)/30, and U then gives c=0, a
contradiction. Boundary solutions have fewer taps. The obstruction
concerns only three consecutive positive zero-carry taps, not arbitrary
support or carry permutations.

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/image_lifting|modular carry construction]]
repairs this clustered source. Its actual successful rows lie outside
the obstructed tap class, so this failure does not end the route.
