---
name: research/models_computation/finite_binary_carry_surgery/source_gap_transport
title: "Corrected integer source gaps"
desc: "Matched-block equations retain source arithmetic; exact scalar corrections expose unit branch freedom without forcing bounded closed output."
tags: []
sources: []
created: "2026-10-27T18:07:22Z"
updated: 2026-10-27T18:11:46Z
---

# Corrected integer source gaps

***

Let $T_s(n)=n/2$ on even integers and $(3n+s)/2$ on odd integers,
where $s$ is positive and odd. A complete source has labels $n_i$,
parities $q_i$, minimum $m$ and maximum $M$. The desired output is a
positive nonterminal integer cycle at unchanged $s=1$, with every label
below $M$. This page records conditional constructions and exact
failures at author standing. The universal source-dependent selection
remains open.

## Matched blocks do not remove source arithmetic

For a source factor of length $L$ and $k$ odd rows, start at
$y_0=n_i+\delta$. As long as the actual parities agree,

$$y_t-n_{i+t}=\frac{3^{k_t}\delta}{2^t}.$$

All $L$ parities agree if and only if $2^L\mid\delta$. Necessity follows
from the even difference before each step and coprimality of $3$ with
$2$; sufficiency follows inductively. A new reference starting at $n_h$
then has deviation

$$\delta'=3^k\delta/2^L+n_{i+L}-n_h.$$

For cyclic blocks indexed by $\ell$, let $g_\ell$ be the previous
reference endpoint minus the next reference start. Composing these
equations gives

$$D_{\rm out}\delta_1
 =\sum_\ell 3^{K_{>\ell}}2^{L_{\le\ell}}g_\ell.$$

Each block still needs its dyadic divisibility and every phase cap.
Empty blocks are harmless, but the output must have positive length.
An all-empty schedule has $D_{\rm out}=0$ and is not an output cycle.

Cancellation of the symbol $s$ in these differences is not an
offset-independence theorem. Every odd source row recovers
$s=2n_{i+1}-3n_i$. A rule reading the labels can use this information,
and size constraints can correlate the allowed endpoint differences
with the full numerator congruence. No independence assertion follows
from eliminating the deviation variables.

Indeed the scaled terminal references $r_1=s,r_0=2s$ alone encode
every already supplied integer output: reference a row of actual parity
$e$ to $r_e$. The four successor gaps for $11,10,01,00$ are
$s,0,0,-s$. This is a representation theorem with no existence content.
Native controls refute a supplier only when all its joint hypotheses
hold on those controls.

The [[research/models_computation/finite_binary_carry_surgery/source_row_reassembly|homogeneous source-mean identity]]
also requires that the integer mean have the reference parity. Without
that hypothesis, at $s=5$ the same-cycle references $19,49$ have mean
$34$, and

$$T_5(34)=17\ne(T_5(19)+T_5(49))/2=107/2.$$

The unit path $3,5$ similarly gives $T_1(4)=2\ne13/2$. The retained
source-mean constructor already imposes this actual-parity guard.

## Exact corrected gap transport

Consider an integer representation

$$y=x-3^a z+c s,\qquad a\ge0,\quad c\in\mathbb Z,$$

using source labels $x,z$. Let $e,r,q$ be the actual parities of
$y,x,z$ and put $a'=a+e-q$. If $a'\ge0$, direct expansion gives

$$T_s(y)=T_s(x)-3^{a'}T_s(z)+c's,$$

$$c'=\frac{(1+2e)c+3^{a'}q+e-r}{2}+\frac{(e-r)x}{s}.$$

Since $c\equiv e-r+q\pmod2$, the first term in the formula for $c'$
is integral. Thus $c'$ is integral exactly when $e=r$ or $s\mid x$.
At $s=1$ every allowed branch switch is integral. This is an explicit
unit arithmetic freedom, but its scalar size is uncontrolled.

For instance, if $m$ is a hypothetical unit cycle minimum, $2m$ is its
predecessor. The gap $y=2m-m$, with $a=c=0$, has raw next correction
$c'=2m+1$. Replacing this large scalar by additional source references
leads to the [[research/models_computation/finite_binary_carry_surgery/source_coefficient_dynamics|multirow construction]].

The native counterexample to integer branch-switch transport is

    s=5, x=31, z=38, a=0, c=3, y=8,
    a'=0, c'=-26/5, T_5(y)=4.

Both references lie on the source through $19$. Rounding $c'$ would
change the literal map. Omitting the correction altogether already
fails on unit rows: the first gap $5-2=3$ evolves to $5$, while the next
uncorrected signed step gives $6$ instead of $8$.

## Exact optimal correction is not monotone

Let $\rho(y)$ be the minimum $|c|$ over these sparse representations,
either with or without the extra guard $y\equiv x\pmod2$. To exhaust
the class with $|c|\le C$, positivity gives the finite bound
$3^a z<x+Cs$. Enumerating every source pair and power satisfying this
bound gives exact minima whenever the resulting cost is at most $C$.
No truncation of the exponent loses an admissible representation.

With $C=64$, the largest phase cost on the following complete actual
output cycles is:

| Offset, source minimum, output minimum | Unrestricted | Matching upper parity |
| --- | ---: | ---: |
| 5, 19, 23 | 7 | 13 |
| 13, 131, 227 | 1 | 3 |
| 119, 125, 161 | 7 | 8 |
| 283, 821, 53 | 9 | 13 |

At offset $5$ the output $(23,37,58,29,46)$ has unrestricted costs
$(1,2,4,2,7)$, so optimal re-pairing does not make the cost
nonincreasing. There are explicit unit-row counterexamples as well.
Use the $71$ distinct labels of the actual path from $27$ to its first
terminal repetition, of maximum $4616$. Then $489=650-161$ has cost
zero, but $T_1(489)=734=890-155-1$ has minimum cost one. With matching
upper parity, $200=206-3\cdot2$ has cost zero and
$T_1(200)=100=122-23+1$ has minimum cost one. These are local unit-path
tests, not counterexamples to an assertion using a complete nonterminal
unit source.

The finite set $V_C$ of represented labels can be given its induced
literal graph. Tests at $C=0,1,2,4,8,16,32$ construct smaller native
cycles in several fixtures but none at the complete least-heavy
controls $71,2617$. At $s=1$, choosing $x=z,a=0$ gives $y=c$; thus
for $C\ge M-1$ this set is the entire bounded integer domain. Merely
raising $C$ cannot force a nonterminal cycle that the original graph
does not already contain.

## Negative-template replacement and its closing defect

The negative unit templates $1$, $110$ and $11110111000$ have fixed
points $-1,-5,-17$ and denominators $D=-1,-1,-139$ respectively.
If such a word occurs as a source factor from $x$ to $x'$, then

$$2^L(x'-x)=sN-Dx.$$

Since $D\mid N$ and $D$ is odd, $D\mid x'-x$ at every integer offset,
not only at one. Closing the intact factor gives the negative fixed
point and fails positivity.

A positive mean can still give valid local unit replacements. Match
the positive prefix starting at $4079$ to the negative template through
$-17$. The integer mean, with matching actual parity, gives

    2031,3047,4571,6857,10286,5143,7715,11573,17360,8680,4340,

followed by $2170$. Every row is positive and smaller than its source
row, and every transition is literal $+1$. The negative template closes,
but the positive source goes from $4079$ to $4357$ and the mean's
closing defect is $2170-2031=139$. One fixed negative template cannot
match an entire closed positive word, by affine fixed-point uniqueness.
Changing the negative phase or template could change the closing defect;
no cyclic cancellation rule is supplied here.

The [common evidence](evidence/main.py) reconstructs the prefix cases,
all declared correction classes and local failures. It checks $43038$
general corrected transitions, including $21919$ branch switches.
It also verifies the negative endpoint divisibility at offsets
$1,5,7,71,2617$. The missing implication is a closed unit-source
selection theorem, not any of these literal local identities.
