---
name: theory/g2_divergence/L4302_neutral_tail_arithmetic_supplier/_proof
title: Proof of L4302
desc: |
  Author-recorded proof of L4302, including its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Proof of L4302

***

**Verification.** Complete author-recorded argument; no independent whole-statement review is retained.

For a word $w$, write $F_w(z)=(a_wz+e_w)/b_w$,
$a_w=3^{O_w}$, $b_w=2^{|w|}$, $g_w=\gcd(a_w-b_w,e_w)$.
At a prefix cut put $P_t=a_t/b_t$, $R_t=e_t/b_t$, $Y_t=P_t+R_t$,
and $C_t=e_t/a_t$. The depth is the number of consecutive ones starting
at a cut. A cut $k$ is pd when $3d_{k+j}-2j\le3d_k$ for all $j\ge0$.

For $t<s$, the raw pair is

\[
(A_0,B_0)=((a_w-b_w)a_t,(a_w-b_w)e_t+b_te_w).
\]

After division by its complete gcd $G$, its height is $h=|A|+|B|$.
With $\lambda=a_w/b_w$, the exact absolute-height identity used below is

\[
h=\frac{2^s}{G}\left(|\lambda-1|P_t+
 |(\lambda-1)R_t+e_w/b_w|\right).
\]

## Construction


Start with a nonempty concatenation p_0 of 110 and 1110. Suppose p=p_i
is the current entire prefix, of length t, odd count
r>=2 and data $a,b,e$. Write P=a/b and C=e/a. Set

    F=2*3^(r-1).

Then 2^F=1 modulo 3^r. This follows by induction from 2^2=1 modulo 3:
cubing a number congruent to one modulo 3^r makes it congruent to one
modulo 3^(r+1).

Choose a word v in blocks 110,1110, starting with 110, stopping on the
first block for which

    Lambda=P_v P/2^F >=16.

Initially P/2^F<1, since P<=3^r and F=2*3^(r-1), r>=2.
Both block multipliers exceed one, so this stops after finitely many
blocks. The largest last-block multiplier is 27/16, hence

    16 <= Lambda <27.                                     (12.1)

Define the return word and the new prefix by

    w=v p 0^F,       s=t+|w|,
    p_(i+1)=p v p 0^(F+3).                                (12.2)

In particular the three bits immediately after s are zero. All blocks
and copies are literal; no endpoint bank or original-prefix deposit is
discarded.

For any three-integral u, F_p(u)=P u+R_p equals R_p modulo 3^r. The
subsequent zero block is

    F_(0^F)(u)=1+(u-1)/2^F = u modulo 3^r.

Thus the normalized deposits at the two cuts obey

    R_s=R_t modulo 3^r.

The raw pulled-back constant is 2^s(R_s-R_t), so it is divisible by
3^r. Its raw first coefficient is $a_w-b_w$3^r and a_w-b_w is prime to
three. The **complete** content is therefore exactly

    gcd(A0,B0)=g_w 3^r,          c=r=O_t.                  (12.3)

No supposition about numerical g_w is used. It remains an additional
odd divisor, retained exactly as in L4000 and L4300.

Every p_i ends in a nonempty run of zeros. Its copy followed by 0^F
has a strictly longer terminal zero run. The longest common literal
suffix of the histories ending at t and s therefore contains **zero
ones**: at its first backward mismatch one history has a one and the
other still has a zero. Nevertheless (12.3) removes every original
prefix factor of three.

## Full height and first-mismatch nonvanishing

For a filler v in these two blocks,

    0 <= e_v/b_v <= 4(P_v-1),

because the two block cycle ratios e/$a-b$ are 4 and 8/11, and
composition preserves the upper bound four. The normalized return
deposit of w=v p 0^F is consequently bounded by

    e_w/b_w <= 4 Lambda + R_p/2^F +1.

Since Lambda>1 and Y_t=P+R_p>=1, the absolute-height quantity defined above
is positive and satisfies

    K=(Lambda-1)Y_t+e_w/b_w <=136 Y_t.                     (12.4)

Use (12.3) to divide the **full** pulled-back pair, not just its local
return content. Its height h then obeys

    h <=136 * 2^(s-t) * (1+C)/g_w.                        (12.5)

At t the next bit is one; at s it is zero. The two-adic return
difference is therefore odd, and the primitive evaluation has exact
valuation M=s. It is nonzero. This uses the first mismatch, not real
growth or numerical positive rate.

The next part proves C<26 uniformly. Consequently

    M-log_2 h >= t-log_2(136*27)+log_2 g_w
                 > t-12.                                 (12.6)

This is a full original-seed surplus. The enormous zero block is paid
for by an earlier expansive filler, rather than by dropping its cost
from the formula. Its final multiplier stays bounded in (12.1).

## Coherence, divergence, floor, and shallow pd endpoints

Every prefix multiplier of p_0 is at least one. If this holds for p_i,
it holds throughout the next filler and copy; the final zeros decrease
the multiplier only to

    P_(i+1)=P_i Lambda_i/8 >=2 P_i.                        (12.7)

Within the entire added stage the multiplier is at least P_i. Thus the
infinite tape has P_j tending to infinity, and its real affine orbit
from z=1, namely Y_j, also tends to infinity.

For the normalized deposit at the next stage, exact composition gives

\[
C_{i+1}=C_i+\frac{e_v/a_v}{P_i}
 +\frac{C_i}{P_iP_v}
 +\frac{2^{F_i+3}-1}{P_i^2P_v}.
\]

Using (12.1), the filler estimate and (12.7),

    C_(i+1) <= C_i(1+1/(16*2^F_i)) +(9/2)/P_i.            (12.8)

Here C_0<=4, P_0>=1, P_i>=2^i, and r_i>=i+2. In particular
F_i>=2i+4, the sum of the multiplicative errors in (12.8) is at most
1/192, and their product is less than two. The additive errors sum to
at most nine. It follows that C_i<2(4+9)=26, proving the bound used
in (12.6).

The formal floor holds too; no invocation of the integer FLOOR theorem
is needed to assert it for this constructed tape. During a filler, the
sum of reciprocal multipliers is at most 36/P_i. During the copied
prefix it is at most t_i/$P_i P_v$<=t_i/$16*2^F_i$, because every prefix
multiplier of p_i is at least one. During the terminal zeros it is at
most 1/$2P_i$. Moreover P_i>=1 implies t_i<=r_i log_2(3)<2r_i<=F_i.
These estimates sum to a finite number. Hence sum_j 1/Y_j is finite.

All one-runs have length two or three. At t_i the next word begins 110:
depths at offsets 0,1,2 are 2,1,0, and at later offsets depth at most
three satisfies the pd cone. At s_i the next bits are 000110: depths at
offsets 0,1,2,3,4 are 0,0,0,2,1, and at offsets at least five every
depth at most three lies in the cone. Thus **both endpoints are pd**,
of depths two and zero respectively. H2 holds with a global depth
ceiling of three, and these endpoints are cofinal.

Equations (12.2) define nested prefixes and therefore one unique
two-adic seed nu for the full tape. All forms in (12.6) are evaluated
at this same nu, are nonzero, and have exact precision s_i. Since
t_i tends to infinity, the integer consumer excludes a positive
integer nu. In fact nu is irrational: if nu=a/q were any rational
two-adic integer, multiplying a nonzero evaluation by its odd
denominator would give

    2^M <= max(|a|,|q|) h,

contradicting (12.6). This rationality conclusion comes from the
certificates and their explicit nonvanishing.

## High complexity is allowed, not forced into low complexity

The filler symbols may be taken from any chosen infinite sequence
starting with zero, encoded by 0->110, 1->1110. For a concrete choice,
concatenate binary de Bruijn cycles of orders 1,2,..., with sufficient
following symbols to read every cyclic factor. At each stage restart at the beginning of this sequence. Since
F_i-r_i log_2(3) tends to infinity and each filler block has multiplier
at most 27/16, the stopping lengths of the fillers tend to infinity, so the full constructed tape contains
every encoded k-symbol word. Prefix-free decoding yields

    p(4k)>=2^k.

Its factor complexity lies outside the bounded-depth low-complexity criterion. This does **not** claim that every other
literal repetition certificate fails on this tape. At the selected
certificates, however, forward contact is exactly zero and backward
matched odd count is zero; their surplus is supplied by the arithmetic
contact (12.3).


## Scope and controls

The proof constructs a two-adic seed; it does not first assume it is an
ordinary positive integer. Its irrationality follows from nonzero integral
forms and their precision, not from a real growth rate. No application of
the integer FLOOR theorem is used in constructing the formal reciprocal sum.

For $3x-1$, the zero branch is $(z-1)/2$ with $z=x-1$. Its period
$110$ gives the form $z-4$, which vanishes on the positive shifted cycle
$4,6,9,4$; it cannot be fed to the nonzero consumer. For $5x+1$, use
$z=3x+1\equiv1\pmod3$, multiplier five and neutral exponent
$4\cdot5^{r-1}$. Growth estimates change. The evidence checks both maps
on positive finite lifts and retains their vanishing cycle forms. No
universal exclusion for either control map is inferred from content algebra.
