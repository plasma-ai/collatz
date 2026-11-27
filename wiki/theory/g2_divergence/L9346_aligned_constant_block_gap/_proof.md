---
name: theory/g2_divergence/L9346_aligned_constant_block_gap/_proof
title: "A finite rational certificate for the all-depth aligned gap"
desc: "Parity cylinders transfer both anchor words to the actual pair; period expansion of the input derivative and contraction of the output derivative extend the finite gap inequalities."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A finite rational certificate for the all-depth aligned gap

***

Extend the shortcut map to rationals with odd denominator, using
the parity of their numerator in lowest terms. Put

$$
Z_*=-17/115,\quad X_*=-251/115,\quad Y_*=-481/345.
$$

Then $X_*=8Z_*-1$, $Y_*=(X_*-2)/3$.
The input anchor has the literal periodic word $M_1=1110110$;
substitution in $(243x+251)/128$ shows period seven.
The output anchor reaches $77/115$ after 23 steps and then follows
the period-27 word

$$
111111000101000110100010001,                       \tag{1}
$$

which contains 13 ones. The exact finite orbit and all certificate
inequalities below are recomputed by the anchor_barrier function in
the [evidence helper](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/util/growing_mergers.py).
The entry point runs that helper using exact rational arithmetic
and fails on any failed obligation, including under Python optimization.

## Transfer of the literal words

An actual input with $M_1^K$ is congruent to $X_*$
modulo $2^{7K}$ in the odd-denominator rationals. This follows
from uniqueness of the length-$7K$ parity cylinder.
Because division by 3 is invertible modulo this power,
its actual $Y_0=(X_0-2)/3$ is congruent to $Y_*$ too.
Thus both actual parity words agree with the anchors through these
$7K$ steps. No independent output parities are being chosen.

Write their affine branches as

$$
X_j=X_{*,j}+a_j(Z+17/115),\qquad
Y_j=Y_{*,j}+b_j(Z+17/115).
$$

Initially $a_0=8$, $b_0=8/3$; at each step each derivative
multiplies by 3/2 or 1/2 according to its own anchor parity.
Every derivative is positive.

## Finite certificate and extension to all depths

At steps 23 and 212 the anchor pair is
$(-421/115,77/115)$. It therefore repeats with period
$189=\operatorname{lcm}(7,27)$ after step 23. The derivatives
over each such period multiply by

$$
A=3^{135}/2^{189}>1,\qquad B=3^{91}/2^{189}<1.        \tag{2}
$$

For each of the 213 phases $0\le j\le212$, exact rational
calculation gives

$$
a_j-b_j\ge16/3,\qquad
X_{*,j}-Y_{*,j}+(a_j-b_j)\frac{132}{115}\ge16/3.     \tag{3}
$$

These are finite certificate obligations, not rounded estimates.
Their value $132/115$ is $1-Z_*$. For $Z\ge1$, positivity
of $a_j-b_j$ makes (3) a lower bound for $X_j-Y_j$.
Evaluating this affine bound at $Z=1$ does not assert that $Z=1$
itself has the prescribed actual words.

For any phase $23\le j<212$ and $k\ge0$, the anchor values repeat
and the derivative difference is
$A^k a_j-B^k b_j\ge a_j-b_j$ by (2). Since $Z-Z_*>0$,
the same bound holds at $j+189k$. This covers every nonnegative
time, hence every time of an actual constant-$M_1$ episode.

## Ordinary sources and the exact limitation

For $n=u2^{h+3}-1$ and $m=u2^{h+2}-1$, the states at
input clock $h$ and output clock $h-1$ are
$8u3^h-1$ and $(8/3)u3^h-1$. Thus the proven bound applies
with $Z=u3^h$, which is divisible by 3.

By
[[theory/g2_divergence/L9344_finite_postbit_ge_words/_index|L9344's ordinary finite-word realization]],
each $M_1^K$ is realized with $u=61$ and an appropriate fixed
$h$. The source bit boundary is $h+9$, while the episode ends
at $h+7K$. Choosing $K$ arbitrarily large proves the uniform-bound
consequence. The two originals vary with $K$; no ordinary infinite
word or single nonmerging infinite orbit has been constructed.

The period-seven negative rational input anchor is a proof device
for actual finite cylinders. The unequal multipliers in (2) are
specific to its positive-three output word. Native signed-three
cycles and native-five cycles do not satisfy this anchor certificate
or the positive-three original odd-prehistory identity. This result
does not infer their exclusion.
