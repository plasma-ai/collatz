---
name: research/g2_native_remainder/source_arithmetic
title: Canonical source arithmetic and the scope of coupling obstructions
desc: The exact two-digit rational-power condition, restricted filter and affine-state rigidity, and a formal-word obstruction to non-arithmetic extraction.
tags: []
sources: []
created: 2026-10-28T06:43:00Z
updated: 2026-10-28T06:43:00Z
---

# Canonical source arithmetic and the scope of coupling obstructions

These are author arguments supporting the
[[research/g2_native_remainder/_index|native-remainder sketch]], not a
proof of its count supplier. No external nonexistence theorem is assumed.

## The exact two-digit condition

At integral canonical anchors write $z_n=36u_n+32$ and
$\lambda=243/128$. The binary native recurrence becomes

$$
128u_{n+1}=243u_n+d_n,\qquad d_n\in\{106,107\}. \tag{1}
$$

For a specified integer $u_0\ge0$, such an infinite sequence is equivalent
to a real $\beta$ satisfying $\lfloor\beta\rfloor=u_0$ and

$$
243\{\beta\lambda^n\}-128\{\beta\lambda^{n+1}\}
\in\{106,107\}\qquad(n\ge0). \tag{2}
$$

Indeed (1) gives the convergent limit
$\beta=\lim_n u_n\lambda^{-n}$ and

$$
\beta\lambda^n-u_n
=\sum_{j\ge0}\frac{d_{n+j}128^j}{243^{j+1}}
\in[106/115,107/115]\subset(0,1).
$$

Thus its integer part is $u_n$ and (2) follows. Conversely take integer
parts in (2); they satisfy (1) and start at the prescribed $u_0$.
The initial floor condition cannot be dropped when the original is fixed.
The fractional interval alone is weaker: the possible integer values of
$243f_n-128f_{n+1}$ for two points in that interval also include 105 and
108. No interval-containment theorem alone supplies the exact digit guard.

Integrality determines at most one digit at each step. It permits just
$u_n\equiv18,87$ modulo 128, and on these classes (1) is exactly
$u_{n+1}=\lceil243u_n/128\rceil$. Thus the remaining existence problem
is whether a positive integer can stay forever in those two classes.
Each original determines at most one $\beta$. The native parity guards
follow from the same congruences, so the equivalence is arithmetic, not
merely formal affine evolution. No exclusion of such an integer is proved
here. Excluding it would address this binary laboratory, not arbitrary H2.

## Fixed filters have a limited rigidity statement

Let $H(X)=\sum_{i=0}^d h_iX^i\in\mathbb Z[X]$ with $\sum h_i=1$.
Suppose a binary word contains, for every $0\le i<j\le d$, both the
window with a single one at position $i$ and the window with ones exactly
at $i,j$. If every filtered innovation $\sum h_i s_{n+i}$ is binary,
then $H$ is a monomial. For $d\ge1$, the singleton windows give
$h_i\in\{0,1\}$ for $i<d$. The pair windows among those indices
allow at most one such coefficient to be 1, and their sum determines
$h_d\in\{0,1\}$. For $d=0$ the assertion is immediate.
Consequently $H(243/128)\ge1$.

The hypothesis concerns one fixed polynomial and its stated windows.
It says nothing about an unbounded family chosen from the source,
nonlinear states, or variable actual clocks. Writing a corrected filter
as a remainder plus an unknown carry parametrizes the missing orbit;
that alone neither constructs it nor rules out a useful estimate.

## A finite affine-state obstruction needs a length hypothesis

Suppose $Z_i=\alpha_i z_i+\beta_i$ and the two actual return maps are
$z_{i+1}=m_i z_i+c_i$, $Z_{i+1}=m'_iZ_i+c'_i$. Then

$$
(\alpha_{i+1}m_i-\alpha_i m'_i)z_i
=m'_i\beta_i+c'_i-\alpha_{i+1}c_i-\beta_{i+1}. \tag{3}
$$

If return lengths are bounded, the affine states form a finite set, and
$z_i\to\infty$, there are finitely many possible coefficients and right
sides. Every nonzero coefficient has a positive minimum absolute value.
Thus the coefficient in (3) eventually vanishes, and the deposit identity
follows. This proves the bounded-length statement.

There is also a quantitative unbounded-length version. Suppose the
$\alpha_i$ are rational with common denominator $Q$,
$|\alpha_i|\le A$, $|\beta_i|\le B$, and $m'_i\le M$. Let $L_i$
be the larger actual return length. A nonzero coefficient in (3) has
absolute value at least $1/(Q2^{L_i})$. The additive deposit of any
native word of length $L$ is at most $(3/2)^L-1$, by induction on the
two shifted affine branches. Hence nonmatching coefficients require

$$
z_i\le Q\big((M+1)B+A+1\big)3^{L_i}. \tag{4}
$$

In particular $3^{L_i}=o(z_i)$ forces eventual matching. Compact
multipliers alone do not give this length bound: the finite word
$0^k1^a$ has multiplier $m=3^a/2^{k+a}$ and deposit $c=m(2^k-1)$.
Choose $a$ so that $1\le m<3/2$. The multipliers stay compact while
the deposits are unbounded. These words have positive finite ordinary
realizers. This refutes the bounded-deposit inference, not a general
infinite-orbit coupling theorem. Actual long clocks remain allowed.

## Shallow depth and formal growth do not force finite-code extraction

The formal word

$$
\prod_{j\ge1}0^j(1110)^{j^2}
$$

has one-runs of length at most three, so its full discounted-depth
envelopes are at most nine and it has cofinal shallow pd points. Its
homogeneous product tends to infinity: at chunk boundaries its logarithm is
$\sum_{j\le J}j^2\log(27/16)-\sum_{j\le J}j\log2$, and the next
zero run subtracts only $(J+1)\log2$. Prescribed positive affine
evolution therefore grows. Nevertheless its zero runs are unbounded.
Every word in a fixed finite collection with common multiplier greater
than one contains a one, so a concatenation from that collection has
bounded zero runs. No such collection encodes a tail of this example.

Each finite prefix has positive ordinary CRT realizers. No infinite
ordinary realizer is asserted. The example refutes extraction from word
depth and formal growth alone; extraction from one divergent ordinary
integer remains open. The
[[research/g2_native_remainder/_index|direct arbitrary-source height clock]]
avoids this extraction premise, with its own output estimate still open.

**Controls and standing.** These author arguments have no independent
review. The digit and ternary formulas use the particular plus-three
deposits. The filter and finite-state lemmas are general algebra and
cannot alone distinguish the $3x-1$ or $5x+1$ controls. The formal-word
example deliberately omits ordinary integrality. None is a proof that
all unbounded actual count/carry estimates must fail.
