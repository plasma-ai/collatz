---
name: theory/g2_divergence/L4500_restricted_return_phase_descent/_proof
title: "Phase descent on two return alphabets \u2014 argument"
desc: "Exact argument and scope of L4500."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-12-09T08:21:53Z
---

# Phase descent on two return alphabets — argument

***

Put $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. A word $w$ of
length $K$, weight $a$, and carry

\[
c(w)=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}}
\]

has affine endpoint $(3^a x+c(w))/2^K$. Its source residue is uniquely
$-3^{-a}c(w)\pmod{2^K}$. Consequently, an identity between integer
endpoints with exactly this slope and carry forces the literal word.
This last assertion follows either by induction on $K$ or by the unique
parity itinerary of each residue modulo $2^K$. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For depths two and three, direct evaluation of the phase combinations gives

| current depth | $A(x)$ | $B(x)$ |
| --- | --- | --- |
| 2 | $(13x-15)/16$ | $(17x-75)/32$ |
| 3 | $(13x-11)/16$ | $(17x-55)/32$ |

The next return starts with at least two odd steps. This supplies the
lookahead in $T^4,T^5$ when the current depth is two. Thus integrality
comes from the actual integer iterates, not from division on an arbitrary
first-return cylinder. Substitution gives the complete output table:

| current, next depths | $A$ word, carry | $B$ word, carry |
| --- | --- | --- |
| 2,2 | 110, 5 | 110, 5 |
| 2,3 | 101, 7 | 011, 10 |
| 3,2 | 1110, 19 | 1110, 19 |
| 3,3 | 1101, 23 | 1011, 29 |

Every output word has length $d+1$ and weight $d$, so the affine
identity just proved establishes the locks at every return. At depth two
the prefix 11011 forces $x\equiv27\pmod{32}$, so $x\ge27$; at depth
three $x\ge7$ suffices. The displayed formulas now give $0<B<A<x$.

For the alphabet $\{2,4\}$, the same computation gives

\[
C(x)=\begin{cases}(23x-45)/32&d=2,\\(23x-25)/32&d=4.\end{cases}
\]

It equals $x+T^2(x)-T^5(x)$ on the actual input. Its code is

| current, next depths | word | carry |
| --- | --- | --- |
| 2,2 | 110 | 5 |
| 2,4 | 011 | 10 |
| 4,2 | 11110 | 65 |
| 4,4 | 11011 | 85 |

Again slope and carry match, proving every literal lock. The source bounds
$x\ge27$ at depth two and $x\ge15$ at depth four imply $0<C<x$.
For either input alphabet each return expands by at least $9/8$, with
positive additive term, so $x_j\to\infty$. Each output has a fixed positive
leading coefficient and one of finitely many offsets, hence its endpoints
are unbounded. An ordinary positive integer orbit with an unbounded
subsequence tends to infinity: otherwise a bounded interval is visited
infinitely often, some integer repeats, and the orbit is eventually periodic.

The $A,B,C$ output words, including all permitted boundaries, have odd
runs of length at most $4,5,6$, respectively. Depth is exactly the number
of consecutive odd steps from an odd state, and zero from an even state.
Bounded depth implies cofinal bounded-depth pd times by
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012's bounded-depth implication]].
No invariance of either input class under its output map is asserted.

For paired returns $32/23$ set $e=0/1$. Their seven-step carries are
$251+36e$, and the formulas become
$A=(13x-11-4e)/16$, $B=(17x-55-20e)/32$. Eliminating $x$ gives

\[
B=\frac{17A-33-12e}{26}.
\]

The paired source residues $39,91\pmod{128}$ give
$A\equiv5,21\pmod{26}$ respectively, justifying the division on this
image. The smaller $B_0$ is obtained from $A_0$ at its original source.
This is a second descent, not a closed infinite tower.

For the $5x+1$ map, the same phase recipes have leading coefficients
$-69/16,-563/32,-393/32$. They fail positivity. For the signed $3x-1$
cycle $5,7,10$, all three phase recipes equal the input. The result uses
one positive integer's literal iterates and does not claim contraction on
either control.
