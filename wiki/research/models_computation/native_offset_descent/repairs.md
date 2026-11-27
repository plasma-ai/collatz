---
name: research/models_computation/native_offset_descent/repairs
title: "Native offset repairs and their limits"
desc: "Two additional descent dictionaries, exact normalization barriers, height counterexamples and the failed repeated-shift decoder."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Native offset repairs and their limits

***

The arguments on this page are author-recorded, without independent review.
The construction and its open universal consumer are in the
[[research/models_computation/native_offset_descent/_index|cycle-cover sketch]].
All words below list exact odd-step valuations. A full charge means the
maximum of every unhalved production, which also bounds all halvings.

## Two additional conditional dictionaries

Use the general block identity proved in
[[theory/models_computation/L9684_integer_offset_block_descent/_proof|L9684]].
For the minus-one normalization $u=(x-1)/2^w$, a source edge of exponent
one has $x=2u+1$ and $x_{\rm end}-1=3u+1$. It maps $u$ to the next
minus-one cut in one native step of exponent $z=v_2(x_{\rm end}-1)$.
Its source and target charges are $6u+4$ and $3u+1$.

The block $(2,8,1,1)$ fixes $w=4$. Its source inputs, in order, are

$$
16u+1,\quad12u+1,\quad(9u+1)/64,\quad(27u+67)/128,
$$

and its endpoint is $(81u+329)/256$. Its normalized target word is
$(1,1,2,4+z)$, where $z=v_2(x_{\rm end}-1)$, with numerator $73$.
The target inputs are

$$
u,\quad(3u+1)/2,\quad(9u+5)/4,\quad(27u+19)/16.
$$

The source cylinder is $u\equiv391\pmod{512}$. The complete charges
are $48u+4$ and $(27u+19)/4$, with difference $(165u-3)/4>0$
for $u\geq1$. Thus a cyclic cover by single ones and $(2,8,1,1)$
gives a smaller ordinary nonterminal cycle, under the same $E<2n$
hypothesis and telescoping argument as L9684. It does not force such a cover.
The integer branches beginning at $6257$ and $14449$ have target inputs
$391$ and $903$, respectively; their charges are $18772\to2644$ and
$43348\to6100$.

One descendant has a further repair with offset $d=-9$. Let

$$
W=(1,1,4,1,1,2,5,1,1,1,1,1).
$$

This cylinder fixes $w=v_2(x-9)=1$. The numerator is $1884553$, and
the target word is $(1,1,2,1,1,2,3,1,3,2,1,1+z)$, where
$z=v_2(x_{\rm end}-9)$. Source and target charges are
$(27u+131)/2$ and $(729u+817)/64$, with difference
$(135u+3375)/64>0$ for $u\geq1$. Endpoint positivity requires
$x_{\rm end}>9$. A hypothetical nonterminal integer cycle has all labels
above nine: $1$ is terminal, $3,9$ are multiples of three, $5$ enters $1$,
and $7\to11\to17\to13\to5\to1$. Thus cyclic covers by $W$ also
give a conditional nonterminal descent. The first cylinder branch is
$1380823\to699839$ with normalized endpoints $690407\to349915$;
the whole charges are $9320560\to7864180$.

The rational word $(1^{10},2,8)$ has minimum $529393/517135$ and
whole maximum $180009964/517135$. The minus-one dictionary gives a cycle
with minimum $660209/517135$ and maximum $59313808/517135$.
Its word is a rotation of $W$, whose minus-nine repair gives maximum
$28067788/517135$. This is an exact two-stage calibration, not a proof
of indefinite renewal. The first descent increases the minimum, so least
whole maximum is the relevant order for this construction.

## Height and range failures

At offset three, the source word $(1,3,1,2)$ is tiled by $B=(1,3,1)$
and $(2)$. It assembles to $(1,2,3,1)$. Both rational cycles have every
label above one, but their complete maxima are $680/47$ and $716/47$.
The source and target minima are $85/47$ and $73/47$. At the first cut
$x=125/47$ and $u=133/47<11$, outside the integer lower bound for $B$.
Thus positivity, odd 2-adic valuations and matched totals do not replace
ordinary integrality in L9684.

The first eight rows of L9684 each have exponent sum divided by length at
least $5/3$. This sublanguage alone is already excluded by an elementary
bound: a nonterminal integer cycle has every label at least seven, so

$$
2^E=\prod_i(3+1/x_i)\leq(22/7)^n<2^{5n/3}.
$$

The last inequality follows from $(22/7)^3<32$. The $G$ and $H$ rows
have ratio $11/7<\log_2(3)$, and L9685 proves why adjoining $G$ reaches
the previously missing critical range. A table of only contracting rows
would not achieve this.

The earlier native-seam calibrations also remain relevant:

| Source word and anchor | Target word and anchor | Whole maxima |
|---|---|---|
| $(1,2,1,4)$, $17/35$ | $(1,1,1,5)$, $13/35$ | $272/35\to416/35$ |
| $(1,2,1,2,3,2)$, $1469/1319$ | $(1,1,1,1,2,5)$, $697/1319$ | $14444/1319\to27980/1319$ |
| $(1,2,1,1,1,5,2)$, $4823/6005$ | $(1,1,2,1,1,2,5)$, $2707/6005$ | $141728/6005\to107492/6005$ |

The last two meet the matched-width condition; their height directions
differ. The chosen $6005$-denominator source anchor is not its minimum,
which is $4429/6005$.

## Independent ascent-block normalization fails

Cut just after each source exponent at least two. An ascent block consists
of $v-1$ exponents one and a last exponent $a\geq2$; set $t=a-1$.
With $x=2^v u-1$ and next-cut valuation $v'$, direct iteration gives

$$
u'=\frac{3^v u+2^t-1}{2^{t+v'}}.
$$

A coefficient-matched native $v$-step word has numerator at least
$3^v-2^v$ (all prefix exponents one). Thus $t\geq v$, strictly for
$v\geq2$. Summing over a cyclic cover gives $E-n=\sum t\geq\sum v=n$,
contradicting $E<2n$. Coupling multiple blocks before decoding falls
outside this obstruction.

Removing factors of three does not repair this *independent-block* scheme.
Write $x+1=2^v3^h u$, with next-cut valuations $v',h'$. The map is

$$
u'=\frac{3^{v+h-h'}u+(2^t-1)/3^{h'}}{2^{t+v'}}.
$$

Coefficient matching forces target length $m=v+h-h'\geq1$.
Its positive numerator is at least $3^m-2^m\geq2^{m-1}$, so
$t\geq m$. Summation gives $\sum m=n$ and the same contradiction.
If all source exponents are odd, $h'\geq1$ strengthens the bound to
$t\geq m+1$. A nonpositive $m$ supplies no forward positive word;
a zero-step identity is also impossible because its additive term and
halving exponent here are positive. An equality at one specific source
value, without coefficient matching, would need a different argument.

## Both unit offsets fail on all-odd source words

An incoming odd exponent forces its source label to be $2\pmod3$.
If all exponents are odd, every plus-one normalized neighbor is a multiple
of three and hence cannot be a cycle label. Minus-one neighbors follow the
one-edge identity across source exponents one. At the next source exponent
$a\geq3$, the current label is $x=4u+1$, with

$$
3u+1=2^{a-2}x_{\rm next}.
$$

Thus the next native target step merges into the original cycle. There is
such an exponent because a positive cycle cannot consist only of ones.
Any periodic minus-one neighbor therefore belongs to the old cycle and
has the old whole maximum. At the source minimum it is strictly smaller
and so is not periodic. Rephasing or increasing the allowed target period
does not repair these two offsets on this class. This is conditional on a
hypothetical source, not an exclusion of all-odd integer cycles.

The rational word $(1,1,3)$ has labels $(19,31,49)/5$; the minus-one
neighbor at its minimum follows $7/5\to13/5\to11/5\to19/5$ and
then the old cycle. Offset three escapes this particular obstruction on
the covered all-odd blocks $B$ and $(1,1,3,3,1)$.

## Fixed-offset renewal and other limits

At fixed cut valuation one, repeating offset three changes a full-word
numerator by $N\mapsto(N+3D)/2$. For $B$, the sequence is
$31,23,19,17$; the numerator $17$ fails the positive three-step peel.
For $G$ the first target numerator is $3443$ and the next is $1513$,
which reaches remainder $49$ while leading term $3^5=243$ is still
required. The $H$ row similarly fails at $1675$. These are failures of
the stated decoder rule, not counterexamples to the cycle conjecture.
At the original cut, joining the $G$ target to up to five further targets,
each a $B$ or $G$ target, still gives no positive prefix with nonnegative
last-exponent shift. This finite test does not exclude other phases or
unbounded coupling. L9686's carry states are a tested alternative to a
fixed bounded-offset list.

The divisor tests in L9683 do not produce an admissible target numerator.
For an ordinary source, $D'x_*$ is integral, but positive-word peeling and
complete height control remain additional inputs. The composite source map
being the identity modulo $D$ does not prove that its full word and integer
quotient contain no useful extra information. Similarly
$\gcd(D,D')\mid2^r-1$ bounds a common divisor, not the information in
the entire source. No general independence theorem is claimed.

Removing the canonical-lift restriction can solve the backward congruences
for any already certified finite chain of native branches. It supplies
neither the target cycles needed to certify that chain nor a single positive
integer realizing an infinite chain. An auxiliary terminal endpoint also
requires a faithful recovery argument before it can replace nonterminal
descent. These are exact scope limits, not universal impossibility claims.
