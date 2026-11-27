---
name: theory/g0_cycles/L9077_strong_binary_pair_selector/_refutation
desc: "Strong normalized ordinary quotient sizes do not force a two-sided pair-spacing certificate, even for binary words."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9077_strong_binary_pair_selector/_refutation

***

The statement quantifies over complete rational binary words satisfying
the indicated normalized size screen. It is false on the word below.
It does not quantify only over actual ordinary sources, and the
counterexample does not refute ordinary-only selection.

Concatenate the following six lines to obtain the exact exponent word:

    121112221111222211112122122221222112112122212112121
    111212112121121122221212222221221222121211122112112
    121221222112121122222122221211212212211212122212222
    111222212211122212122221111211221112122111211212212
    222222122222121122222222112212122111212222211122121
    222112222122222211122212212211221122122222121212222

The same word is retained as `binary_pair_word.json` in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|exact evidence inputs]].
Its literal recursion gives

\[
K=306,\quad A=485,\quad D=2^{485}-3^{306}>0,\quad
G=\gcd(N,D)=1,\quad \delta=D.
\]

All 306 phases are distinct, and the word is cut at its minimum with
$9452<x_0<9453$. Thus it is primitive and nontrivial. Its native
integer labels are $X_i=Dx_i$. At each valley let $r_i$ be the
following run of ones and $n_i^-$ the preceding run of twos. Define

\[
H_i=\frac{X_i+\delta}{2^{r_i+1}},\qquad
T_i=\frac{X_i-\delta}{2\cdot3^{n_i^-}}.
\]

They are odd integers, and every complete pair of valley rows is
verified exactly:

\[
2^{r_i}H_i-3^{n_i^-}T_i=\delta,\qquad
3^{r_i}H_i-4^{n_i^+}T_{i+1}=\delta.
\]

Here $n_i^+$ is the run of twos after valley $i$'s following
one-run. In fact

\[
7<\min_i(T_i/\delta)<8,\qquad
473<\min_i(H_i/\delta)<474,
\]

so every stated strong size bound holds.

## Complete pair check

For every distinct pair $i,j$, compute its maximal shared future
length $\alpha$, future exponent sum $A_\alpha$, and shared past
length $\beta$. The checker reconstructs all $\binom{306}{2}=46665$
pairs using exact fractions. Every ratio

\[
\frac{|x_i-x_j|}{2^{A_\alpha+1}3^\beta}
\]

exceeds one. Its minimum occurs at $(i,j)=(24,259)$, lies strictly
between one and $11/10$, and has $A_\alpha+1=17,\beta=0$.
The asset retains the exact minimum as an independently recomputed
rational value, rather than a decimal tolerance.

The same check removes *all* factors of two and three from each
reduced numerator difference. The resulting valuations are exactly
$(A_\alpha+1,\beta)$. This agreement also follows directly for binary
words. At the first unequal future exponents one branch has exponent
one and the other two, giving valuation one of their difference;
transport backwards through the common future adds $A_\alpha$.
Immediately after unequal past exponents the two phases have different
residues modulo three, since their exponents have different parities.
The common past then contributes exactly $\beta$ factors of three.
All denominators are prime to six. Hence longer factor extraction does
not repair the failed pair test on this witness.

The general pair transport already appears in
[[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|the absolute-context account]],
including a nonbinary pair obstruction and a four-value repair. The
present witness adds the binary alphabet and the strong normalized
quotient bounds. It makes no claim that arbitrary integer forms fail.

## A repair which succeeds on this same complete word

The exact four-value combination is

\[
\frac1{1000}<x_{40}+x_{51}-x_{49}-x_{266}<\frac1{999}.
\]

For actual odd integer phases it would be an even integer, so this
is a valid finite ordinary-exclusion certificate for the given word.
Native forcing remains $\delta=D$; multiplying every phase by $D$
also multiplies the combination. No native integer cycle is excluded
by treating its normalized values as actual integers.

The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/integer_forms|integer-form account]]
retains the exact real interval needed by this repair and the failed
nonvanishing step of an adaptive replacement. Uniform selection at
actual ordinary forcing and arbitrary height remains open.
