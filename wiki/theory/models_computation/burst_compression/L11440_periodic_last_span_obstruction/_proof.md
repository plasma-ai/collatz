---
name: theory/models_computation/burst_compression/L11440_periodic_last_span_obstruction/_proof
title: Proof of L11440
desc: "Exact argument and limitations for an exact expensive direction in a periodic kernel."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11440

***

Let $p=\kappa+1$ and $p\le a+1<2p$. Suppose the digit word is
$p$-periodic. Let $C$ consist of the first $p$ columns of the Toeplitz
matrix $T$ in the statement. Folding coefficients gives

$$\pi(Q)_i=\sum_{k\equiv i\pmod p}Q_k,\qquad TQ=C\pi(Q).$$

For each retained window, $\operatorname{rank}C=p-1$. Let $h$ be its
primitive integer kernel generator. Every $\pi(Q)$ for $Q\in\ker T$
is an integer multiple of $h$. The vector $h$, placed on the first
$p$ coordinates and zero elsewhere, lies in $\ker T$. Thus any rational
spanning family must contain a $Q$ with nonzero projection, and

$$\|Q\|_1\ge\|\pi(Q)\|_1\ge\|h\|_1.$$

The kernel of $\pi$ is spanned by the available differences
$e_i-e_{i+p}$, each of norm two. These differences together with the
embedded $h$ span the full kernel. The resulting exact last spanning
minimum is $\max(2,\|h\|_1)$ for these windows, which have at least
one such difference and $\|h\|_1>2$.

The evidence retains the literal periods and primitive $h$, checks
$Ch=0$, rank $p-1$, primitivity, and the exact inequality

$$\|h\|_1\,9^a\ge8^{\kappa+a}.$$

The logarithms of these norms are $829.283$, $1035.564$, $1257.353$,
and $1470.355$, against budget logarithms $823.534$, $988.240$,
$1152.947$, and $1317.654$. These are lower bounds on every spanning
family, not unsuccessful lattice-reduction output. The associated
$(\kappa+1)$-row digit matrices have full row rank.

For the first witness, the evidence also retains the entire integer
spanning family after changing just bit $225$ (zero based).
It checks all $300$ kernel equations, dimension $151$, independence,
rank $D=301$, and maximum $\ell^1$ norm $29312$ with
$29312\cdot9^{450}<8^{750}$. All length-300 repeats at displacement
301 contained in that window disappear. Disappearance alone is not used
to infer the norm bound; the displayed vectors certify it.

This refutes an all-word, all-window paid-span assertion. It does not
refute a cofinal alternative on one fixed word. Each periodic infinite
word is already covered by the repeat consumer, and the changed finite
word is a test of a repair, not an infinite orbit.
