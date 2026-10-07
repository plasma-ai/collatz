---
name: theory/g2_divergence/zeta
desc: |
  The realization-zeta lane: chi-completeness and the rotation
  identity, realized-zeta atomicity and the determinant identity,
  and the truncated explicit formula -- the cycle question restated
  as exact 2-adic bookkeeping.
tags: []
sources: []
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T19:42:34Z
---

# theory/g2_divergence/zeta

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268_chi_completeness_rotation/]]: L268 (chi-completeness with rotation identity): a word W is
realized by a positive cycle of the Syracuse-form map T_c iff
sign(2^E - 3^r) = sign(c) and |d| divides |c| R(W); the rotation
identity 2^{a_1} R(sigma W) = 3 R(W) + d makes the divisibility
rotation-stable with exact valuations. Plus truncation exactness
of the atom census: structural exactness unconditionally, and a
no-near-cycle margin 2^r - 1 conditional on the quoted external
P1 input. Proved; map: Syracuse-form T_c.

[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269_realized_zeta_atomicity/]]: L269 (realized-zeta atomicity with determinant packaging): the
realization zeta of T_c is a well-defined product over primitive
realized necklaces; the census and the zeta determine each other
(Mobius inversion along rays, corrected display); depth-certified
twin products (r <= 26) and the +5 control; the cycle half of
Collatz is exactly the identity zeta_{+1}^real = (1-uz^2)^{-1};
and det(I - B_c) of the census automaton equals the truncated
zeta^{-1} exactly. Proved; map: Syracuse-form T_c.

[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/_index|L270_ef_reduction_window_landing/]]: L270 (EF reduction and truncation error): for j >= A the survivor
count S_d(j; A, L) is exactly the total window-landing count of
the 2^A branch fixed points x_d(V) mod 2^j, as a partition -- the
truncated explicit formula's realization content is pure landing
data. For j > L the landings split atoms + near + far: proved
near cutoff 2^j <= 3|Delta(V)|2^L, far support only on the
near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1}; F == 0 verified
A <= 12, L = 16. Proved; map: shortcut T_d on Z_2.

[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438_blind_main_term/]]: L438 (blind main term): over the 2^A branch words V of the
shortcut map T_d, the count of depth-A cycle-equation
discrepancies v2(Delta(V) y - d C(V)) >= j equals 2^{A-j} for
0 <= j <= A -- independent of y AND of the sign d. The bulk of
the truncated realization object is provably sign-dead; all twin
separation must live in the finite defect. Engine: the itinerary
isometry and the halo law, re-derived. Proved; map: shortcut T_d
on Z_2.

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_index|L439_stratum_anticollision_conductor/]]: L439 (within-stratum anti-collision): for distinct branch words V,
W of equal length A and equal weight k, v2(C(V) - C(W)) equals the
first index where V and W differ, and is <= A - 2 -- attained in
every stratum. So C is injective mod 2^{A-1} per stratum: the
within-stratum conductor is t*(A) = A - 1, linear -- proved, not
fitted. Cross-stratum the valuation-agreement equality fails
(witness at A = 2). Proved; map: shortcut T_d on Z_2.

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440_truncated_explicit_formula/]]: L440 (truncated explicit formula): per y, the depth-A word side
is a blind geometric main term plus ONE defect monomial; window
counts are 2^{A+L-j} in the blind range; under A <= L, deep range
j >= j*(A, L) survivors are exactly the realized cycle elements of
period dividing A (counts = census values when also 2^L >= 136). The
only sign-consuming term is the atom positivity bit; the +1 deep
reading is equivalent to the cycle half of Collatz. Middle range:
measured only. Proved; map: shortcut T_d on Z_2.

***

The zeta family restates realization and cycle questions as exact
divisibility and determinant identities: which positive-sector words
are realized (chi-completeness via the rotation identity), how the
realization zeta function encodes the census, and the truncated
explicit formula whose only sign-consuming term is the atom side's
positivity bit.
