---
name: theory/g0_cycles/literal_compensation/L10631_powered_boundary_classification/_proof
desc: "Author proof of L10631, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10631_powered_boundary_classification/_proof

***

## Fixed-point reduction without a period cutoff

The fixed points of B,C are $70025/6487$ and $83/781$, respectively.
A nonzero affine identity $TB^r=L_VT$ forces the target multiplier to be
$(3^{10}/2^{16})^r$, so its literal counts are $(10r,16r)$. Its fixed
point $T(70025/6487)$ is positive. Because T is 2,3-smooth and a literal
periodic determinant is coprime to six, this point has denominator
dividing6487. Scaling gives an odd positive integer native 6487 cycle
of mean exponent $8/5$. Likewise a C-powered loop gives a native 781
cycle of mean2. These statements allow noncoprime native phases too.

For mean $a/k>\log_2 3$, the minimum $z$ of any native $3x+b$ cycle
of that mean satisfies $2^az^k\le(3z+b)^k$, by the product of all its
edge ratios and cancellation of the common factor in its counts.
The largest possible integer minima are206374 for $(b,k,a)=(6487,5,8)$
and 781 for $(781,1,2)$. Follow every odd candidate minimum until a drop
below it or a repeated phase. The exact computation resolves every
candidate, with no unresolved guard. A cycle with the requested mean
cannot be missed even if its period is very large.

| Forcing | Odd starts | Longest tested trajectory | Total steps | Unresolved |
| --- | --- | --- | --- | --- |
| 6487 | 103187 | 364 | 418093 | 0 |
| 781 | 391 | 89 | 3546 | 0 |

The requested-mean primitive-period multiplicities are
$5:7,10:497,15:1,20:65,30:13,40:5,50:2,60:1$ for6487, and
$1:1,5:25,10:4,15:2,20:2$ for781. There are7070 and 236 possible
phase numerators. The evidence recomputes both complete censuses;
the observed trajectory lengths are outcomes, not period assumptions.

## Exactly twenty charts

If the two native phase numerators are $\beta,\gamma$, the two values
uniquely determine

$$
u=\frac{781\beta-6487\gamma}{54151104},\qquad
t=\frac{70025\gamma-83\beta}{54151104}.
$$

The 2,3-free part of the common denominator is282037. Filtering every
pair by this necessary congruence and then checking $u>0$ and both
smooth denominators leaves exactly the twenty charts in the table.
The evidence also constructs their literal loops and verifies both full
affine identities. For a native primitive period $h$, the least B power
is $h/\gcd(h,10)$ and the least C power is $h/\gcd(h,5)$. Thus every
candidate image is tested without a power cutoff.

| $T(Y)$ | Least B,C powers | A fixed-point outcome |
| --- | --- | --- |
| $(445Y+205)/48$ | $3,3$ | Enters nonnegative half-line |
| $Y$ | $2,2$ | Physical phase |
| $(3Y+1)/2$ | $2,2$ | Physical phase |
| $(9Y+5)/4$ | $2,2$ | Physical phase |
| $(27Y+19)/8$ | $2,2$ | Physical phase |
| $(81Y+65)/16$ | $2,2$ | Physical phase |
| $8Y+1$ | $2,2$ | Physical phase |
| $6Y+1$ | $2,2$ | Physical phase |
| $9Y+2$ | $2,2$ | Physical phase |
| $(27Y+7)/4$ | $2,2$ | Physical phase |
| $(81Y+25)/8$ | $2,2$ | Physical phase |
| $(445Y+61)/96$ | $2,3$ | Not odd in $\mathbb Z_2$ |
| $(337Y+97)/48$ | $1,1$ | Enters nonnegative half-line |
| $(29Y+93)/32$ | $1,4$ | Already positive |
| $(95Y+47)/48$ | $1,2$ | Enters nonnegative half-line |
| $(7Y+3)/4$ | $1,1$ | Enters nonnegative half-line |
| $(21Y+13)/8$ | $1,1$ | Enters nonnegative half-line |
| $(63Y+47)/16$ | $1,1$ | Enters nonnegative half-line |
| $(37Y+21)/16$ | $1,3$ | Enters nonnegative half-line |
| $(49Y+33)/16$ | $1,1$ | Enters nonnegative half-line |

All exact words and escape prefixes are retained in `powered.json` and
recomputed by the evidence from these phase pairs.

## A-prefix obstruction and the ten survivors

The expanding A map has fixed point $z_A=-607537/400369$. If
$S=L_PT$ and $SA^q=L_HS$, then $S(z_A)$ is a literal fixed point with
counts $(12q,17q)$. Since $3^{12q}>2^{17q}$, this fixed point is
negative and odd in $\mathbb Z_2$. A positive-letter path ending at an
odd periodic rational must follow the exact odd branch throughout:
a wrong exponent produces an even or negative-valuation phase; an even
phase gives negative valuation on the next step, and negative valuation
strictly decreases under every subsequent positive-letter map. It cannot
recover an odd endpoint. Thus T's image of $z_A$ must enter a negative
odd periodic orbit under its actual odd dynamics.

For nine of the twenty charts that orbit reaches the nonnegative
half-line, which all positive-forcing maps preserve. One image is not
odd in $\mathbb Z_2$. These ten cannot have the stated prefix/interior.
The remaining ten are exactly the first five actual light phases and
first five actual heavy phases of all three physical returns. Their A
orbits have primitive counts $(24,34)$ with no preperiod; their B and C
orbits have counts $(20,32)$ and $(10,20)$. Hence the least powers are
$q=r=s=2$. The word identities for these loops establish sufficiency.

## Original-rank consequence and scope

On an actual paired source, a physical chart evaluates to one of the
source's own phases. If the source is primitive of period $2v$ and its
half traversal exchanges the strands, that phase cannot return after
$v$ odd steps. The deterministic odd map has period $2v$ there. Thus
these ten survivors do not close a half-target of smaller original
period. If the number of exchanges is even, the physical strands already
close separately; declaring their doubled concatenation to be the source
would use a repetition and would not improve original primitive rank.

This is an obstruction to the specified common positive-slope smooth
chart with separate powered B,C loops and an A interior. It excludes
neither multiple chart states, source-conditioned charts, changed target
counts, other return alphabets nor A-containing superblocks. Indeed
$(445Y+205)/48$ has ABC and other complete superblock returns in L10626,
although its separate A interior is impossible. Negative rational
fixed-point controls are used here only because the proposed functional
identities force their periodic images; no negative source is substituted
for an ordinary positive cycle.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
