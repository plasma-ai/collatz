---
name: theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations/_refutation
desc: Exact original-source endpoints and rational root enclosures refute the two universal weighted inequalities.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations/_refutation

***

## Complete height-five population

For odd originals in [32,64), the sources surviving four and five actual
boundaries are exactly 41,47,55,63. Their boundaries are:

| x | First five boundaries |
| --- | --- |
| 41 | 161,155,445,319,1367 |
| 47 | 91,175,167,479,2051 |
| 55 | 71,137,395,283,911 |
| 63 | 91,175,167,479,2051 |

Exhaustive replay of the sixteen odd originals verifies completeness.
At square-root scale 2^40 the lower numerator for W_5 is
24360480642782 and an upper numerator for W_4 is 12102883804960.
Thus

\[
24360480642782\cdot3\cdot30^5
>12102883804960\cdot7\cdot29^5.
\]

This proves W_5>c_5 W_4 and refutes (a). The original x=41 also
illustrates why a second block need not increase its own start:
41<155<161. Replacing the original threshold by the previous endpoint
would discard a genuine survivor.

## A high-height cell with unexposed source bits

Put r=3558041424740990114919, h=75, and
F={r+2^73 q: q=4,5,6,7}. These are precisely the height-75 sources in
that residue class. Their first 73 shortcut parities agree, while two
source bits range over all four possibilities. Their native endpoints are:

| x | B(x) | B^2(x) |
| --- | --- | --- |
| 41336973287698151824487 | 1767397569850770402898381 | 2962330695945904811 |
| 50781706253437442251879 | 120623065995968749115647 | 63670890447801935351675 |
| 60226439219176732679271 | 572229512445356570058869 | 679615587354008881354747 |
| 69671172184916023106663 | 110327793484473023942525 | 39942750631397670307 |

All four survive once; exactly the middle two survive twice. At scale
2^48, a lower numerator for W_2(F) is 1260714072230173 and an upper
numerator for W_1(F) is 3496148587086754. The strict comparison is

\[
1260714072230173\cdot3\cdot30^{75}
>3496148587086754\cdot7\cdot29^{75}.
\]

This refutes (b) in its stated h>=71 range. Every endpoint is obtained
from its own positive integer with its own height clock and affine carry;
no stochastic continuation or replacement lift is used.

## Exact enclosure method and scope

For positive integers u,v and scale 2^p, let
r=isqrt(floor(2^(2p)u/v)). Then r/2^p<=sqrt(u/v)<(r+1)/2^p.
Sum lower and upper numerators separately and cross-multiply by the
positive denominator of c_h. The evidence checks these enclosures and
all actual words, not floating comparisons.

The complete first-block word of an original of height h has total
valuation A>h unless absorbed; it fixes the source modulo 2^(A+1),
so contains at most one such original. The second example shows that
merely retaining a few genuinely free source bits does not repair a
uniform conditional drift claim. It leaves open compensation between
different cells of the full population.
