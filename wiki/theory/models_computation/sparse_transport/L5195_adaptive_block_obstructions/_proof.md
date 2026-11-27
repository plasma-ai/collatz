---
name: theory/models_computation/sparse_transport/L5195_adaptive_block_obstructions/_proof
title: "L5195: Actual-source obstructions to short block suppliers — proof"
desc: "Compatible source families refute one-block contraction and constant-error odd budgets; an exact original remains unpaid through three blocks."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5195: Actual-source obstructions to short block suppliers — proof

***

Use the shortcut map and canonical rank, and keep the original-source
constructor in [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|L5190]].
Fix $p=q=1,K=4,e=1$. Thus $a_0=51$, $L=78$, $M_3=3^{54}$ and $v_0$
is the least positive odd representative of the class in L5190. The
source carry $B_0$ is specified by L5194's recurrence. The same original
$n,R=n+1,m=(3n+11)/4$ reaches

$$ x=(81v-1)/2 $$

at source literal clock 86 and quotient clock 23. All constructed $v$
remain in $v\equiv v_0\pmod {2M_3}$. Consequently the original guards,
companion and clocks are retained. Write
$\mathcal B(x)=T^{\operatorname{bitlength}(x)}x$.

## One bitlength block can increase height by the maximal leading factor

For $J\ge1$ let $w_J$ be the least positive odd representative of

$$ w_J\equiv(81v_0+1)2^{-(J+1)}\pmod {3^{58}},\qquad
 v=(2^{J+1}w_J-1)/81. \tag{1} $$

It is a three-unit. Formula (1) makes $v$ a positive odd integer in the
full original class, for all sufficiently large $J$; it gives
$x=2^Jw_J-1$ and the exact even tail $e=1$. Since
$1\le w_J<2\cdot3^{58}$, the bitlength of $x$ is $J+O(1)$.
Its first $J$ steps are odd and reach $3^Jw_J-1$. Only $O(1)$ steps
remain in the block. The elementary bounds $t/2\le T(t)\le2t$ give

$$ \operatorname{bitlength}(\mathcal B(x))=J\log_2 3+O(1). $$

The original rank $R$ is a positive affine function of $x$, so its
logarithmic height is also $J+O(1)$. This refutes a uniform one-block
proportional height loss even on this one actual source class. The
original varies with $J$; no infinite orbit is constructed.

## An exact original remains unpaid through three blocks

Replace $w_J$ in (1) by $w_J+2\cdot3^{58}\ell$. For $J=4096$ and
$\ell=1$, this specifies one exact positive original. Its full decimal
integer and $w$ are retained in `evidence/phases/assets/counterexamples.json`
under the owning research folder, together with the constructor parameters.
The original has 4186 bits and $x$ has 4190 bits. The block endpoint
bitlengths, including the initial boundary, are

$$ 4190,6570,5208,4232,3309,2684,2136,1648,1313. $$

The exact checker replays the original prefix and verifies canonical
rank at least $R$ throughout the first three blocks, including their
interiors. Within an odd run and its even tail the quotient state is
constant until the next burst transition, so checking every such
transition suffices. The first own-rank drop occurs in the fourth block,
at original literal clock 16247 and quotient clock 2990. This refutes
payment within three blocks for all sources in this family.

The additional panel consists of $J=64,128,256,512,1024,4096$ and
$\ell=0,1,7$. All eighteen eighth endpoints satisfy $x_8^{10}<n^9$.
This is only a finite diagnostic. No uniform eight-block estimate is
asserted; the finite panel does not control every $v$, $J$, or any fixed
original's whole tail.

## Two long runs refute constant-error odd budgets

Let $w_J$ now denote the residue in (1), without choosing a bounded
representative for the actual odd cofactor. Choose a sufficiently large
even exponent $t$ in the class

$$ 2^t\equiv1+3^Jw_J\pmod {3^{J+58}}, $$

and set

$$ w=\frac{2^t-1}{3^J},\qquad v=\frac{2^{J+1}w-1}{81},\qquad
 x=2^Jw-1. \tag{2} $$

Two is primitive modulo the displayed power of three. The logarithm
class has period $2\cdot3^{J+57}$; ternary LTE gives
$v_3(t)=J-1$, so $w$ is an odd three-unit. Taking the least representative
above $2J+100$ gives $t$ bounded above and below by fixed positive
multiples of $3^J$ for large $J$. The full congruence ensures
$v\equiv v_0\pmod {3^{54}}$; its oddness gives the class modulo $2M_3$.
The same source reconstruction therefore applies.

The actual path starts

$$ 2^Jw-1\ \xrightarrow{J\text{ odd steps}}\ 2^t-2
 \ \xrightarrow{1\text{ even step}}\ 2^{t-1}-1. $$

The next odd run has length $t-1$ and ends at $3^{t-1}-1$.
As $t$ is even, this endpoint has exact even tail one too.
Thus the first two odd runs have total count $A_2=J+t-1$, with one
intervening even step or two even steps if both complete tails are counted.

From [[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194's affine original rank]],
$R=\lambda v+\delta$, where $\lambda=2^{85}/3^{53}$ and $\delta<0$.
Substitution in (2) yields

$$ \frac{2^{J+t-1}}R>\frac{3^{57}3^J}{2^{87}},\qquad
 \frac{2^{J+t-1}}{x+1}>\frac{3^J}{2}. \tag{3} $$

Consequently $A_2-\log_2R$ and $A_2-\log_2(x+1)$ are unbounded.
The fixed-$r$ proportional slack in L5196 cannot be replaced by a
source-independent constant, already for two runs.

Neither transition pays the original rank. At the intermediate endpoint,
its rank $2^{t-1}$ satisfies

$$ \frac{2^{t-1}}R>
 \frac{3^{57}}{2^{87}}(3/2)^J>1. $$

The next rank is $(3^{t-1}+1)/2$, larger still for $t\ge4$.
The original prefix is covered by L5190's $(1,1,4)$ whole-progression
certificate and L5194's $e=1$ normalization. Within each odd run the
rank is unchanged, so there is no concealed earlier payment.
Since the number of even steps is fixed, this also refutes

$$ A\le\log_2R+\theta E+C $$

for every fixed finite $\theta,C$ on actual unpaid windows of this class.
Adding the fixed original prefix changes only constants. This refutes
only unit logarithmic coefficient with constant error; a positive
proportional slack is a different question. No contradiction with L5196
results, since the excess in (3) is negligible compared with $t$.

The enormous originals in (2) are retained by exact exponent expressions.
The checker verifies the full modulus $3^{J+58}$ at
$J=1,2,3,8,16,32,64$ without expanding $2^t$, and expands five smaller
precision models to check the literal phase identity. These finite checks
supplement the all-$J$ primitive-root construction.

## Controls and verification

All witnesses are ordinary positive integers, with both prime conditions
and the unchanged original rank. Large $5x+1$ samples fail the tested
eight-block power gain; the corresponding $3x-1$ samples can pass it and
still reach their small nontrivial cycles. Thus any eventual block supplier
needs an actual arithmetic proof and a justified finite base. Positive
cycle atoms still give quadratic occupation and a ray atom linear occupation.

The one-block and nested families have complete algebraic constructions;
the three-block assertion is an exact finite witness with full replay.
These are author-recorded obstructions at the stated scopes. They do not
refute a longer-block theorem, a growing-burst inequality with proportional
slack, or the original positive-source transport target.
