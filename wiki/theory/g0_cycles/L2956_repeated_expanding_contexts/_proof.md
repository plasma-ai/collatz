---
name: theory/g0_cycles/L2956_repeated_expanding_contexts/_proof
desc: "Repeated expanding blocks give charged ordinary-height lower bounds and a conditional two-block cycle exclusion."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2956_repeated_expanding_contexts/_proof

***

## Repetition with exact forcing and degree

For a nonempty block \(e_0,\ldots,e_{t-1}\), \(e_i\ge1\), let
\(E=\sum e_i\) and let \(C\) be its unit-offset translation. Thus
\(F(X)=(aX+cC)/d\), \(a=\mu^t\), \(d=2^E\), and \(B=a-d\).
Both \(B,C\) are odd, because \(\mu\) is odd and the translation
starts with an odd summand. Direct algebra gives

\[
 BF(X)+cC=(a/d)(BX+cC).
\]

If \(r\) copies occur consecutively along one ordinary odd path, write
\(x_j\) for the label after \(j\) full copies. Iteration gives

\[
 d^r(Bx_r+cC)=a^r(Bx_0+cC).
\]

Since \(a\) is odd and \(Bx_r+cC\) is even,
\(2^{rE+1}\mid Bx_0+cC\). When \(x_0,B,c>0\), the numerator is
positive and cannot be zero, so

\[
 x_0\ge(2^{rE+1}-cC)/B.
\]

The full \(B,C\) costs matter. Using the first actual row to eliminate
\(c\) gives the homogeneous linear expression
\((B-\mu C)x_0+2^{e_0}C x_1\); its degree is one. Literal offset
clearing by \(q\) scales it by \(q\), including the forcing. At the
native positive \(3x-1\) cycle through 5, block \((1,2)\) has
\(B=1,C=5\) and numerator zero. Thus positivity of the forcing cannot
be removed from the nonzero lower bound. Multiplier five retains its own
\(a,B,C\), and negative sources retain their sign.

## A family with two distinct contexts

Take
\(W=(1,2)^r(1,1,2)^s(b)\), \(r,s,b\ge1\), and
\(K=2r+3s+1\). Positive unit closure requires
\(D=2^A-3^K>0\). Every proper prefix has \(3^j>2^{E_j}\): this follows
inside \((1,2)\) from factors 3/2 and 9/8, inside \((1,1,2)\) from
3/2, 9/4 and 27/16, and then by multiplication across blocks.
Its positive translation implies that the first label \(m\) is the
strict minimum of the rational closed source.

Let \(y,z\) be the labels after the two groups of repeated blocks. Their
maps and the preceding conjugacy give

\[
 y+5=(9/8)^r(m+5),\qquad
 11z+19=(27/16)^s(11y+19).
\]

If that source were ordinary, the exact divisors and positivity would yield

\[
 m+5\ge2\,8^r,\qquad 11y+19\ge2\,16^s,
 \qquad m+5\ge\frac{2\,16^s+36}{11}(8/9)^r.
\]

Multiplying the two bounds on \(m+5\), then using \(8/9>1/2\), gives

\[
 (m+5)^2>\frac4{11}2^{2r+4s}>2^{K-3}.
\]

The second strict inequality uses \(K=2r+3s+1\) and \(s\ge1\).
This is a lower height from repeated contexts, rather than a divisor
criterion with an unspecified source size.

## Exact finite range

For fixed \(r,s\), increasing the final \(b\) leaves the translation
\(S\) unchanged and increases \(D\), so it decreases \(m=S/D\).
Take the least \(b\) giving \(D>0\), namely
\(A=\operatorname{bitlength}(3^K)\). Every proper prefix obeys
\(2^{E_i}\le3^i\), including equality at \(i=0\), hence

\[
 S=\sum_{i=0}^{K-1}3^{K-1-i}2^{E_i}\le K3^{K-1}.
\]

For every integer \(6\le K<65536\), the evidence computes
\(D=2^{\operatorname{bitlength}(3^K)}-3^K\) and the exact integer
\(U=\lceil K3^{K-1}/D+5\rceil\). If \(U^2<2^{K-3}\), the
ordinary lower bound contradicts \(m+5\le U\). This single comparison
per period fails only at \(K=6,7,8,9,10,17\). There is no pair \(r,s\)
for \(K=7\). The remaining six pairs have the following exact values;
the stronger ordinary lower bound comes from the maximum of the two
bounds on \(m\) above.

| K | r | s | least b | rational m | ordinary lower bound |
| --- | --- | --- | --- | --- | --- |
| 6 | 1 | 1 | 3 | 989/295 | 11 |
| 8 | 2 | 1 | 3 | 1651/233 | 123 |
| 9 | 1 | 2 | 4 | 32591/13085 | 3889/99 |
| 10 | 3 | 1 | 3 | 125261/6487 | 1019 |
| 17 | 2 | 4 | 5 | 294222799/5077565 | 8386457/891 |
| 17 | 5 | 2 | 4 | 376085711/5077565 | 65531 |

In every row the lower bound exceeds the rational minimum. The finite
calculation enumerates all 65530 periods and every exceptional parameter
pair with exact integers and fractions. It proves the finite clause
without any logarithmic premise.

## Infinite tail, with the full premise

Assume exactly the minimum bound
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]:
every nontrivial positive ordinary unit cycle with \(K\) odd steps has
\(m<(2^{18433}/3)K^{17/3}\). No bound on the period or on a maximum
label is substituted for it. The word here cannot be the trivial fixed
cycle because its first exponent is 1, whereas the exponent at 1 is 2.

For \(K\ge65536\), one has \(K^{48}<2^K\). At the base this is the
integer comparison \(2^{768}<2^{65536}\). It propagates by
\((1+1/K)^{48}\le(65537/65536)^{48}<2\). Thus

\[
 m<\frac{2^{18433}}3 K^{17/3}
   <\frac{2^{18433+K/8}}3.
\]

Since \(m\ge1\) implies \(m+5\le6m\), the repeated-context bound gives
\(m>2^{K/2-5}\). But \(3K/8>18438\) throughout this tail, so the
last lower bound exceeds the asserted upper bound. This is the entire
infinite deduction. It is conditional on L2921 at its author-recorded
standing, not an independent certification of its logarithm estimate.

## A false extension and the remaining link

The ordinary open start 27 follows

\[
 (1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1)
\]

to 377, with every prefix multiplier greater than one and every later
label greater than 27. For this single block of length 20,
\(E=28\), \(B=3218348945\), \(C=7056988085\). The charged lower bound
is \(-6520117173/3218348945\), while \((27+5)^2<2^{17}\).
Thus expansion and length alone do not justify the special family's
exponential lower bound. This is an open-path counterexample, not a
closed countercycle.

A block beginning at \(x_j=a_jm+b_j\) would give the exact threshold
\((2^{rE+1}-Bb_j-C)/(Ba_j)\) for the same minimum, when \(B>0\).
A uniform closed-source repetition or context cover making such a
threshold exceed a valid upper height is not proved. Arbitrary words
need not have the two-block form.

**Verification record.** Author proof of the conjugacy, divisibility and
conditional infinite implication; exact finite certificates for the entire
small-period range. The checker also tests 256 parameter pairs, ordinary
prefix lifts, 1062 native block identities and the 27-path charge. No
independent review, whole-target conclusion or claim of priority over the
cycle literature is asserted.
