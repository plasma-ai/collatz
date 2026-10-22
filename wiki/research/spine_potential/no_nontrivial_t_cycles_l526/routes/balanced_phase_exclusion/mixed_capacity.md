---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/mixed_capacity
desc: |
  Explicit mixed prefix and suffix precision has a bounded unresolved
  endpoint cost on every possible nontrivial cycle cell. A short minimum
  descent table pays that cost; a signed block estimate on the actual
  folded labels would compose with repetition, but is still unproved.
tags: []
sources: []
created: 2026-10-21T02:52:31Z
updated: 2026-10-21T02:52:31Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/mixed_capacity

***

This author-recorded composition by Plasma AI serves all of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
It keeps the original crossing product and both parities of the weight.
The folded-label identities, minimum fence and explicit implication below
are proved here. The signed block estimate remains open. No source
flattening theorem supplies that estimate merely from a small spatial norm.

## A small minimum fence pays a precision deficit

A nontrivial positive cycle has an odd minimum at least three. Each odd
integer from three through 33 has a shortcut iterate below itself:

| Start | Steps | Endpoint |
| ---: | ---: | ---: |
| 3 | 4 | 2 |
| 5 | 2 | 4 |
| 7 | 7 | 5 |
| 9 | 2 | 7 |
| 11 | 5 | 10 |
| 13 | 2 | 10 |
| 15 | 7 | 10 |
| 17 | 2 | 13 |
| 19 | 4 | 11 |
| 21 | 2 | 16 |
| 23 | 5 | 20 |
| 25 | 2 | 19 |
| 27 | 59 | 23 |
| 29 | 2 | 22 |
| 31 | 56 | 23 |
| 33 | 2 | 25 |

The short rows are direct iterations of the two shortcut branches. The
59-step parity word from 27 is
`11011111010110111011110100111011011111100111100010101000100`;
after its first three steps the value is 31, giving that row too. These
literal witnesses and every branch parity are reconstructed by the
retained evidence. An even minimum would decrease in one step, and a
cycle containing one is the trivial cycle. Hence every point of any
nontrivial positive cycle is at least 35.

For a cell with such a closing word, put `d=A-K log_2(3)>0`.
Multiplying the odd-step ratios around the cycle gives

\[
 \frac{2^A}{3^K}
 \le(106/105)^K,\qquad
 \frac dA
 \le\frac KA\log_2(106/105)
 <\frac{\ln(106/105)}{\ln3}<\frac1{105}.              \tag{73}
\]

Use `K/A<ln2/ln3`, `ln(1+x)<x`, and `ln3>1` for the strict
comparisons. Thus all original strip cells outside this narrower fence
have no closing words. This is a necessary condition for a cycle, not
a claim that every word in the narrower fence closes. The table is an
auxiliary minimum bound, not a finite remainder for L526.

The same fence improves the word-count entropy. It gives
`2^A<=(106/35)^K`, and `106^5<2^8*35^5` then gives `K/A>5/8`.
Since binary entropy decreases above one half,

\[
 \binom AK\le2^{A h_2(K/A)}
 \le2^{A h_2(5/8)}<2^{24A/25}.
\]

The last strict comparison is exactly `5^125*3^75>2^408`.
This additional entropy margin is used in the completion below.

## Keep the explicit labels through their whole available range

Write `A=2m`, `J=floor(K/2)`, `h=ceil(K/2)` and `w=0u1v=P v`.
The original independent tails have lengths `m-2,m` and weights
`J-1,h`; the word `P=0u1` has length `m` and weight `J`. Use

\[
 X=3^hS(P)\bmod D,\qquad Y=-2^mS(v)\bmod D,
 \qquad D=2^A-3^K\ge2^{A-1}.                          \tag{74}
\]

Both representatives are in `[0,D)`. They are twice the two original
crossing addresses modulo `D`. Equality is unchanged, but their coarse
cells need not be; the estimates below use (74) throughout. The literal
offset remains in `S(P)=6S(u)+2^(m-1)`.

Define the integer folds

\[
 L=\left\lfloor\frac{3^hS(P)}D\right\rfloor,
 \qquad M=\left\lceil\frac{2^mS(v)}D\right\rceil.
\]

For `0<=t<=m`, `0<=s<=h`, the exact matching condition is

\[
 X=Y\pmod{2^t3^s}
 \quad\Longleftrightarrow\quad
 \begin{cases}
 -3^{-J}S(P)-L=M\pmod{2^t},\\
 -L=M-2^{-m}S(v)\pmod{3^s}.
 \end{cases}                                         \tag{75}
\]

To prove it, reduce
`X-Y=3^hS(P)+2^mS(v)-D(L+M)` modulo the two coprime powers.
The unused carry term vanishes in each stated range. The inverses are
units in their respective rings. This is a statement about the actual
representatives after the full conductor fold. Dropping either fold
changes the predicate.

The binary carry term exposes a prefix of `P`, and the ternary term
exposes the last `s` one positions of `v`. The maximal precision covered
by these formulas is

\[
 q_* =2^m3^h\ge2^{A-d/2}.                             \tag{76}
\]

This can be smaller than the coarse width used next. Merely reaching all
these prefix and suffix labels does not necessarily reach an atom.

## A constant initial bound and the exact endpoint charge

Partition `[0,2^A)` into the 16 intervals of width `W=2^(A-4)`.
For any `q=2^t3^s` in the allowed range, let `B(q)` be the probability,
in the original uniform crossing product, that `X,Y` lie in the same
interval and are congruent modulo `q`. Define

\[
 Q(q)=\frac{Dq}{W}B(q),\qquad
 Q_a=D\Pr(X=Y).
\]

Then

\[
 Q(1)\le D/W<16,\qquad
 Q_a\le\frac W{q_*}Q(q_*),\qquad
 \frac W{q_*}\le2^{d/2-4}.                            \tag{77}
\]

The second inequality uses only inclusion of the true closing event.
It is valid on either side of `q_*=W`; when `q_*>=W`, the endpoint
matching event is exactly equality. The width also obeys `5(W-1)<D`,
so actual common-cell unit observations would give the usual no-winding
divisibility credits. Such observations are stronger than the congruence
majorant `B(q)` and are not assumed independent here.

For a refinement `q -> Bq`, with integer `B=2^e3^f`, take a common
interval and a common residue class at precision `q`. Let `a_i,b_i`
be the two separately conditioned child probabilities and let `omega`
be the class's contribution to `Q(q)`. Its exact signed increment is

\[
 \omega\left(B\sum_i a_i b_i-1\right)
 =\omega B\sum_i(a_i-1/B)(b_i-1/B).                   \tag{78}
\]

Sum with the original masses over every interval and class. Empty factors
contribute zero; no selected fraction is silently renormalized. A putative
block supplier could prove

\[
 Q(q_{i+1})\le B_i^{1/40}Q(q_i)+e_i,
 \quad q_0=1,\quad q_n=q_*,\quad B_i=q_{i+1}/q_i,
\]

\[
 E=\sum_{i<n}e_i\prod_{j>i}B_j^{1/40},\qquad
 Q(q_*)\le Q(1)q_*^{1/40}+E.                          \tag{79}
\]

The inequalities in (79), rather than the identity (78), are the missing
arithmetic input. The general label identity supplies no favorable sign:
in the actual
`(24,14)` product at width 4096 the counts at precisions `2,4,6`
are `29,19,11`. Both single-digit normalized increments are positive,
since `2*19>29` and `3*11>29`. This control is outside the minimum
fence and uses its stated width. It refutes a generic sign rule, but
does not decide a one-digit or block estimate on the narrower domain
at width `W`.

## An explicit conditional completion of the whole count

Suppose the complete block supplier proves (79) on all sufficiently large
even deep cells in (73), with specified starting length, and bounds its
whole propagated error by

\[
 \frac W{q_*}E\le C_1(A+K)^r2^{3A/100},
 \qquad C_1\ge0,\quad r\text{ a nonnegative integer}.  \tag{80}
\]

Use the ratio inequality `2^A<=(106/35)^K` in (73) as the supplier's
domain; both its logarithmic and entropy consequences then hold.

Equations (73), (76)-(79) give the main-term bound

\[
 \frac W{q_*}Q(1)q_*^{1/40}
 \le D q_*^{-39/40}
 <2^{A/40+(39/40)d/2}
 <2^{83A/2800}<2^{3A/100}.
\]

Consequently `Q_a<=(1+C_1)(A+K)^r 2^(3A/100)`. Apply the
crossing cover once to obtain
`Q_all<=(1+C_1)(A+K)^(r+1)2^(3A/100)`. Outside (73) the
closing count is already zero. For cells in that fence, the sharper
entropy bound gives, with `C=1+C_1` and `p=r+1`,

\[
 H=\frac{\binom AK Q_{\rm all}}D
 <2C(A+K)^p2^{-A/100}.                               \tag{81}
\]

Choose an integer `b>=0` with `2^(p+1)C<=2^b`, and set

\[
 A_* =\max\{A_{\rm start},20,(200p)^2,400b\}.
\]

Here `A_start` is the supplier's specified starting length. For `A>=A_*`,
use `K<A` and `log_2 A<=sqrt(A)` to bound the right side of (81)
by `2^(-A/400)<1`. The explicit even repetition multiplier in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]], equation (11), using this `A_*`, moves any hypothetical
original cycle to such an even deep cell. The same positive integer
persists, contradicting (81). There is no additional finite remainder
and no omission of repeated words. This variant uses the sharper entropy
above; it does not insert exponent `3/100` into that page's older
`99/100`-entropy estimate.

This composition pays the unresolved precision after (75) using a proved
minimum fence. It also supplies a constant initial coarse bound, without
asking a spatial norm estimate for one. The conditional gain remains
unproved at the signed block inequalities (79) and the error budget (80).
A source cover that stops at its norm-flat root supplies neither. The next
construction must bound the actual joint folded labels on intermediate
blocks, with all original masses, or replace that supplier and state its
full endpoint charge. The elementary completion is not a phase theorem.
