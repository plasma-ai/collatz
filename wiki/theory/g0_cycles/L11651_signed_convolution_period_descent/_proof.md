---
name: theory/g0_cycles/L11651_signed_convolution_period_descent/_proof
desc: "Exact argument and scope of L11651."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11651_signed_convolution_period_descent/_proof

***

The modular proof uses no coefficient-sign inequality. Set
R_j=3^(K-1-j)2^S_j. Since 2^A=3^K modulo D, R_j is K-periodic
modulo D, for every integer j. Shifting the finite weighted sum gives

\[
 \sum_{j=0}^{K-1}3^{K-1-j}2^{S_{j-t}}
 \equiv3^{-t}C(w)\pmod D.
\]

Insert the exact rows and reindex the permuting labels sigma(j):

\[
 \sum_j3^{K-1-j}\sum_t\beta_t2^{S_{j-t}}
 =\sum_j3^{K-1-\sigma(j)}2^{H_{\sigma(j)}}
 \equiv C(f)\pmod D.
\]

Both reindexings are in the localization with denominators coprime to D.
They retain every prime power, even for signed beta. If g=gcd(D,C(w)),
this identity implies g divides C(f); hence
D/gcd(D,C(f)) divides D/g. For integer forcing d with D|d C(w), it
also implies D|d C(f).

For a positive word v the fixed point at forcing d is d C(v)/D and
the composition is (3^K x+d C(v))/2^A. Its rotated numerators are odd.
Once the initial target is integral, forward formulas place all phases in
Z[1/2], while rotated fixed-point formulas place them in (1/D)Z. Their
intersection is Z because D is odd. Every phase is therefore an odd
integer. Positivity follows from d>0,D>0 and positive C(v), and the
positive exponents are exact valuations of the literal target edges.

The primitive exponent period equals the actual odd-orbit period: repeated
values repeat all subsequent exponents under the deterministic map, and a
repeated exponent block has its unique affine fixed point. If this period
is K'<K, the first coordinate of the original rank decreases. No maximum
bound or coefficient positivity is needed for that implication. At ordinary
forcing, a target containing 1 would be the fixed odd orbit 1 and have
every exponent equal to 2; its sum would be 2K. Thus A<2K excludes it.
This nontriviality argument is specific to the ordinary unit forcing.

For the decorated inverse keep d_(j,t)=S_(j-t)-S_j and
r_j=H_(sigma(j))-S_j, as well as the anchors and carries. Dividing the
forward row by 2^S_j gives

\[
 \sum_t\beta_t2^{d_{j,t}}=3^{c_j}2^{r_j},\qquad
 S_j=H_{\sigma(j)}-r_j.
\]

This recovers the original prefixes, exponents and unique fixed point.
As with the positive construction, it is an inverse on the decorated
image, not an arbitrary target-to-source admission theorem. The finite
crossing identity is linear and survives with signed weights. Convex
spacing inequalities do not.

The missing same-period implication has an exact control. For multiplier
five, w=(1,3,3) has source (17,43,27); f=(1,1,5) has target (13,33,83).
Zero carries and beta=(1,2,-16) satisfy every prefix row and preserve
the conductor D=3. Both actual periods are three, while the maximum rises
from 43 to 83. The analogous multiplier algebra therefore cannot supply
a same-period rank guard from signs alone.

The retained 3x-1 cycles and their negative-unit counterparts have counts
(2,3) and (7,11). Coprime counts preclude a proper repeated target with
the same totals; fixed points have K=1. The proper-period consumer does
not exclude these controls unchanged. Its ordinary coverage remains open.
