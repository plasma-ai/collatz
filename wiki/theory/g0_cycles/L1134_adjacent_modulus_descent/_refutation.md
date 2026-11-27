---
name: theory/g0_cycles/L1134_adjacent_modulus_descent/_refutation
desc: >-
  Exact six-modulus minima give a local trap and its optimal escape
  barrier. Complete weight checks retain two published logarithm premises.
tags: []
sources: []
created: 2026-10-24T18:03:07Z
updated: 2026-10-24T18:14:42Z
---

# theory/g0_cycles/L1134_adjacent_modulus_descent/_refutation

***

This is an author-recorded refutation. The finite table assertions below
are exact computations; the all-weight hypothesis additionally consumes
the two published logarithm estimates specified below. Their source
proofs are not reconstructed here.

## Why the proposed principle would suffice

Write $P$ for existence of a nonzero weighted pair of norm below one,
and $Q$ for existence of a positive four-sum of norm below one. Repeated
phases are permitted. If $1\le F(a,b)<\infty$, then

$$
2^a3^b\le 4x_{\max}.
$$

Indeed the minimizing sum is at most $4x_{\max}$. Hence only finitely
many vertices can have finite value at least one. Starting at $(0,0)$,
where $F=4x_{\min}$, strict adjacent descent would therefore reach
$F<1$. The corresponding sum is positive, congruent to zero modulo the
smooth modulus, and smaller than it, so its norm is below one. This
would prove $\neg P\Rightarrow Q$ on the stated word class, uniformly
in its number of blocks. It is a per-word termination bound, not a
bound on periods or a per-block Diophantine exclusion.

## Counterword and exact minima

Read the canonical word from
[L1057's exact input](../L1057_uniform_weighted_pair_certificate/evidence/assets/word.json)
and exchange its zero-based entries 155 and 147. No other entry is
changed. Its totals are $K=306,A=485$, and it has $m=110$ entries
greater than one. Set $D=2^{485}-3^{306}>0$. Its rotated numerators
$r_i$ satisfy

$$
2^{e_i}r_{i+1}=3r_i+D,\qquad
D<r_{\min},\quad r_{\max}<2^{20}r_{\min},\quad r_{\max}<2^{512}.
$$

They are distinct and prime to 6. The totals are coprime, which also
proves word primitivity.

For each modulus $M$, construct the complete table

$$
T_M(s)=\min\{r_i+r_j:i\le j,\ (r_i+r_j)D^{-1}\equiv s\pmod M\}.
$$

Then $F(a,b)=\min_s(T_M(s)+T_M(-s))/(MD)$ for $M=2^a3^b$.
Taking the minimum in each residue loses no eligible four-sum: pairs
are independent and repetitions are allowed. A second implementation
first minimizes the single-state height in each residue and convolves;
the two exact calculations agree at every displayed modulus.

The following are rational enclosing intervals, not floating-point
premises. Every comparison and every minimizing phase is recomputed
by the [evidence entry point](evidence/_index.md).

| $(a,b)$ | $M$ | Strict interval containing $F(a,b)$ | Minimizing phase multiset |
| --- | ---: | --- | --- |
| $(4,7)$ | 34992 | $(1.01283186,1.01283187)$ | $(167,170,170,189)$ |
| $(3,7)$ | 17496 | $(2.02566372,2.02566373)$ | $(167,170,170,189)$ |
| $(5,7)$ | 69984 | $(2.02272807,2.02272808)$ | $(150,156,166,167)$ |
| $(4,6)$ | 11664 | $(3.03849558,3.03849559)$ | $(167,170,170,189)$ |
| $(4,8)$ | 104976 | $(1.67750924,1.67750925)$ | $(169,177,192,204)$ |
| $(3,8)$ | 52488 | $(0.83950441,0.83950442)$ | $(156,156,171,191)$ |

Thus all four adjacent vertices strictly increase the central value.
Moreover the numerator of its minimizing four-sum has full
$\{2,3\}$-smooth part exactly $34992$. That tuple has norm
$F(4,7)>1$, so changing its modulus alone can never make it a
certificate; a different tuple is necessary.

Every path using the four allowed neighboring moves from $(4,7)$ to a
certificate must first visit one of those neighbors. Its maximum value is consequently
at least $F(4,8)$, the smallest neighboring value. The path

$$
(4,7)\longrightarrow(4,8)\longrightarrow(3,8)
$$

attains this lower bound and ends below one. This proves the exact
minimum possible barrier over all such paths, without restricting the
path to a searched rectangle.

The diagonal $M\mapsto3M/2$ succeeds even with the global upper height
envelope from the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|transfer construction]]:
the selected upper sum is at most $44079<52488$. Exact residues are
constructed from local word windows; no winning tuple is supplied to
the minimum search. The refined exponent/lift table remains exact.
The trap is not caused by lost residue information or inadequate
height precision.

## The all-weight hypothesis

For $u,v\in\mathbb Z$, $\varepsilon\in\{-1,1\}$, let

$$
N=2^{\max(-u,0)}3^{\max(-v,0)}r_i
  -\varepsilon2^{\max(u,0)}3^{\max(v,0)}r_j.
$$

If $p_6(N)$ removes all factors of 2 and 3 from $|N|$, the weighted
pair norm is $p_6(N)/D$. The nonzero same-index cases have norm at
least $x_i>1$. Exchanging indices and reversing the weights reduces
the other cases to the finite ordinary, same-sign, pure-axis and
opposite-sign regimes in
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|L1057's normalization and logarithm specialization]].
That argument applies to any distinct local-unit numerators satisfying
the displayed size hypotheses; it does not require the original word.

The consumed external fragments are Bugeaud–Laurent Theorem 3 with
the two degree-one $p$-adic specializations $(q,p)=(2,3),(3,2)$ and
logarithmic heights $(2,512)$, and Matveev Corollary 2.3, display (2.6),
on $(2,3,r_i/r_j)$ with heights $(1,2,512)$ and coefficients
$(u,-t,-1)$. Their exact source interfaces and elementary numerical
specialization are retained in the linked argument. They imply that a
remaining pure-axis exponent is below $10^{12}$ and a remaining
opposite-sign exponent $t$ is below $10^{20}$. These are published
premises, not new independently checked source theorems.

The exact reduction on this counterword gives:

| Quantity | Exact value or strict lower bound |
| --- | --- |
| Least positive 2-axis residue modulo $2\cdot3^{79}$ | $974497783414242475912093608693354$ |
| Least positive 3-axis residue modulo $2^{94}$ | $205350934411296893049625$ |
| Simultaneous inhomogeneous margin $\eta$ | $\eta>34575911/10^{12}$ |

The axis residues exclude $129\le u<10^{12}$ and
$65\le v<10^{12}$, respectively, for both signs and every ordered
pair. Both periods exceed $10^{12}$, so another representative cannot
enter either interval. Direct integer comparisons check the smaller
axis exponents and all same-sign weights permitted by the size bounds.

For the opposite-sign reduction use

$$
p=3864812267597295609689840565,\qquad
q=2438425051595107335801557824,
$$

$$
\eta\le\|q\log_2(r_i/r_j)\|-10^{20}|q\log_2 3-p|
\quad(i\ne j),\qquad 3^{68}\eta>3q.
$$

Rational logarithm intervals certify these inequalities simultaneously.
A certificate with $68\le t<10^{20}$ would contradict them, since it
requires $|u-t\log_2 3-\log_2(r_i/r_j)|<3\cdot3^{-t}$.
The complete finite check covers $1\le t<68$ and $1\le u\le2t+21$.
Positive sums in this mixed regime cannot certify because their cleared
numerators are prime to 6 and exceed $D$. Thus all integer exponents
and both signs are covered, with the stated external premises.

## Scope, controls and repair

On an actual integer cycle every nonzero $\mathbb Z[1/6]$ expression
has norm at least one. Each finite $F(a,b)$ is itself a positive
integer. The counterword does not satisfy this stronger constraint.
The rational-word refutation therefore does not refute an integer-only
minimum principle. The eight controls are the trivial positive
$3x+1$ cycle, the negative cycles through $-1,-5,-17$, the positive
$3x-1$ cycles through $5,17$, and the positive $5x+1$ cycles through
$13,17$. Their minimum four-sum norms are respectively
$1,1,1,1,1,1,3,3$, using primes 2 and 5 in the last two cases.

The pair-or-four-sum union survives this counterexample because the
diagonal endpoint certifies it. A bounded simultaneous exchange or a
rank allowing the exact barrier remains a possible repair. Restricting
the no-trap assertion to all hypothetical nontrivial positive integer
cycles would instead give a target-equivalent problem: every finite
orbit has an attained global minimum over its four-sums and their
smooth divisors. The proposed tool there is an integral residue-height
minimum principle using the literal unit forcing. No such principle,
uniform exchange bound, or new small-block proof is supplied.
