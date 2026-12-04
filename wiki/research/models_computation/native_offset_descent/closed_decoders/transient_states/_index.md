---
name: research/models_computation/native_offset_descent/closed_decoders/transient_states
title: "Transient cut states and the remaining ordinary-source selector"
desc: "Compatible unbounded decoder families and exact recurring-state limits, with full A/B coverage supplied by a separate constructor."
tags: []
sources: []
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T22:29:40Z
---

# Transient cut states and the remaining ordinary-source selector

[[research/models_computation/native_offset_descent/closed_decoders/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/_index|evidence/]]: Rerunnable affine identities, half-line production certificates, complete bounded-minimum paths and retained cyclic parse witnesses.

***

The target is exclusion of every positive ordinary nonterminal $3x+1$
cycle. The conditional method chooses a hypothetical source of least
complete maximum $M=\max_i(3x_i+1)$ and constructs an ordinary
nonterminal cycle below M. The target remains open: neither the literal
native-neighbor branch nor the complementary source-dependent decoders
have universal ordinary-source coverage.

Here $A=(1,2)$, $B=(1,2,4)$, words are read in application order,
and an ordinary A/B cut is $x=48w-5$ with positive integer w.
The macro maps are $w\mapsto9w/8$ and $w\mapsto(27w+11)/128$.
Both have complete production maximum $216w-20$ for $w\geq1$.
All results below are author-recorded; no independent review is claimed.

## What the compatible constructions supply

[[theory/models_computation/L9700_transient_state_descent/_index|L9700 supplies integral states H=68w-7 and K=34w-3]]
and four infinite families:

$$
B^{2k+2}A,\quad B^{2k+1}ABBA,\quad
B^{2k+1}A^2BBA,\quad B^{2k+1}A^3BB,\qquad k\geq0.
$$

Each H-to-H excursion has full target maximum $204w-20$, below
the initial source B production by $12w$. The A row is $A\mapsto21$.
These rows cover every cyclic source with all maximal B-runs even.
The K state has fixed-point value $K(-5)=-3$ and is transient along
A paths; it is not ruled out by the recurring-state classification.

The even-cluster family also has the one-excursion identity

$$
P=512121,\quad R_0=712121,\quad T=41,\qquad
I=F_PH=\frac{12393w+1337}{1024},
$$

with $F_{R_0}I=IF_{BB}$ and $F_TI=HF_{BBA}$. The fixed point
of $R_0$ is $265/101$. Thus $B^{2k}A$ has target $PR_0^{k-1}T$
for $k\geq1$, agreeing with the two-state construction.

[[theory/models_computation/L9702_coupled_chain_extension/_index|L9702 extends the compatible H46 dictionary]]
by $(BA)^kBABBAB$ for every k, with full target maximum $138w-14$
at an ordinary B input. The separate finite H46 row
$BBBABB\mapsto32112113114112275$ also passes its exact full
production envelope, but no infinite extension of that row is asserted.
These states cannot be spliced with H68: the scale ratio $68/46=34/23$
is not supported on two and three, whereas every state-edge slope ratio is.

[[theory/models_computation/L9701_uniform_run_classification/_index|L9701 completely classifies states recurring on both A and B runs]]
when their coefficient denominators are supported on six. Its seven maps
give no strict complete descent. Allowing denominator eleven only in the
scale gives 54 maps; the additional maps require $11\mid w$ for an
ordinary target. Arbitrary other odd denominators are outside the theorem.
The two useful delayed maps evade its B recurrence hypothesis.

An integer fixed point of the source run is not necessary for a uniform
decoder: $H_{70}=70w-5$ conjugates BB to 712121, sending fixed point
$23/101$ to $265/101$. The correct requirement is that the two fixed
points correspond under the cut map. An affine identity alone supplies
neither ordinary-source coverage nor a smaller complete maximum.

## Scope of the restricted A/B dictionaries

[[theory/models_computation/L9703_complete_ab_descent/_index|A separate two-state construction supplies every ordinary A/B source]],
including resonance, with exact maximum $(71M-200)/81<M$. The
restrictions below describe the older dictionaries themselves, not an
uncovered domain of the combined construction.

The [[research/models_computation/native_offset_descent/closed_decoders/delayed_limits|prime-eleven repair]]
$H_{11}=(534/11)w-5$ gives a complete ordinary descent whenever
$11\mid w$. Closure forces this condition if $11\nmid D$.
For u copies of A and v copies of B,
$11\mid D$ exactly when $u-v\equiv0\pmod{10}$.
A source outside this prime-eleven map and the restricted compatible
parses would require that resonance and w an eleven-adic unit at every
cut. L9703 does not require either residue restriction.
In fact ordinary A/B closure forces $u>10v$
by the multiplier estimate on the linked page, not merely $u>v$.

The word AABABAB is a rotation of $(BA)^2BA^2$, already covered by
[[theory/models_computation/L9698_integral_delayed_block_descent/_index|L9698's all-k rows]].
The short words AAAABBAAB and AAAABBB are nonresonant and already
covered if ordinary by $H_{11}$. Omissions from a smaller finite row
list do not make these hard instances of the combined construction.

The finite graph tests below missed $BBA^2BA^{11}$ and
$B^3A^{13},B^3A^{23},B^3A^{33}$. They are resonant word-language
diagnostics, not alleged ordinary cycles. The multiplier bound also
excludes ordinary realization when $u\leq10v$, as for the first three;
they therefore test only the parser. The last word passes that coarse
count condition, which still does not establish ordinary realization.

## Completed bounded first tests and their limits

For a fixed core P of type $(m,E)$ define
$K_P=(N_P+5(2^E-3^m))/48$. For $H_{a,b}=aw+b$ with
$b=-5$ or $-7$, the native signed path starting at

$$
z_0=-b+\frac{aK_P}{3^m}
$$

decides a trailing-A decoder exactly when it reaches $-b$ with counts
$(m+2j,E+3j)$. This is
[[theory/models_computation/L9699_signed_preimage_decoder/_index|L9699's slope-and-one-value criterion]],
with the other signed A-cycle phase admitted. Reaching the right cycle
with the wrong counts is insufficient; a cutoff proves no nonreturn.

All even integer scales $2\leq a\leq72$, both b values, and cores
B, BB, BBB and BBBB have completed all-tail decisions. After identity,
time shifts and height-increasing rows are removed, the useful isolated-B
and B-pair constructions remain H46 and H68. This is a finite scale
statement, separate from L9701's all-parameter recurrence theorem.

A rational-scale test uses $a=c2^i/3^j$, $c\in\{17,23\}$,
$1\leq i\leq14$, $0\leq j\leq17$, with $5/8<a<54$ for
$b=-5$ and $7/8<a<72$ for $b=-7$. On the four cores B, BB,
BBB and BBAAB it completes 456 decisions for core 17 and 448 for
core 23. The descending rows are delayed versions of the existing
isolated-B and B-pair rows; neither BBB nor BBAAB gains a descent
in this box. Larger scales and other cores are outside the test.

The transient-state graph test admits odd offsets -31 through 31,
scales {34,68,102} or {46,92}, and every nonempty A/B source block
through length eight. Its 4420 and 1793 certified edges respectively
use the complete piecewise-affine source envelope, including the ending
cut's charge. That ending cut occurs elsewhere in a closed source, so
this is a legitimate whole-cycle charge. Each envelope is checked at
all rational breakpoints and at infinity. The parser searches for a
directed cycle in the product of source positions and states, allowing
multiple source laps. The reported omissions concern these finite
graphs only. The exact successful paths are retained as evidence assets;
the optional discovery driver reconstructs the entire finite profiles.

## A tested transient ladder and its missing exit

The first A step from K has the identity

$$
F_{(3)}K=LF_A,\qquad L(x)=\frac{34}{3}w-1.
$$

At the A fixed point the native negative path is $-3\to-1\to-1$.
It cannot reach either recurring A-state value $-5$ or $-7$.
Thus a pure A continuation from K cannot return to an A-recurring
state of the classified denominator class; a later B must participate.

After j source A blocks and m further target exponent-one steps after
the initial target 3, the scale is explicit:

$$
L_{j,m}(x)=\frac{34}{3}\left(\frac89\right)^{j-1}
                 \left(\frac32\right)^m w-1,\qquad j\geq1,
\quad m\geq0.
$$

Its denominator is supported on two and three. Whole target closure
could remove such denominators, but neither closure nor a suitable
B-containing exit follows from this identity.

The first exit test takes $P=BA^jBB$ under H68 for $1\leq j\leq24$
and decides all trailing A tails. At $j=1,2$ the first tail is one
and the full envelope descends; at $j=3$ the tail is zero and it
descends. At $j=4$ decoding succeeds but the complete envelope fails.
At $j=5,6,7,8$ the count difference is $(7,11)$, and at $j=15,16$
it is $(60,95)$; neither equals $(2t,3t)$. Every other tested j
enters the signed fixed point one. There is no all-j assertion.

A different B-containing exit could enlarge this particular family,
but a forced K placement at an A-run of length at least three ending at
the greatest source cut already exceeds the whole source height. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/limits|exact ladder calculation]]
states this placement hypothesis; it does not refute every source-dependent
selector in core 17. The successful H/K bridges establish that transient
offsets can work. L9703 uses separate A and B recurring states in another
slope class and supplies full ordinary A/B coverage. Splicing incompatible
cores or counting rational trajectories alone supplies no such theorem.

## Standing of the whole sketch and controls

The [[research/models_computation/native_offset_descent/closed_decoders/_index|whole sketch]]
still has open exceptional source forcing, inverse image membership,
resonant inverse residues, arithmetic exclusion of general nonmechanical
ordinary roots, and a source-wide selector outside A/B. The complete
H68 height obligation is closed; the universal coverage obligation is
unknown. A universal smaller-cycle supplier is equivalent to L526 by
minimality and vacuity, not a strictly weaker keystone.

Ordinary integrality enters through one actual closed integer source:
$w\in\mathbb Z_{>0}$, native cut residues, and integral target
endpoints. Rational cycles or two-adic cylinders do not supply these
conditions. The signed 5-cycle corresponds to $w=0$ and is only rotated
by H; the signed 17-cycle is outside this A/B language. The coefficient-five
$33\to17$ descent and least-17 obstruction keep their own native
valuations and complete heights; these coefficient-three identities do
not transfer. Terminal repetitions have $E=2n$. The matched-width
rational witnesses at denominator 1319 and 6005 retain opposite height
directions. Existing native evidence covers those controls, while
[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/_index|the local evidence checks the new exact obligations]].
