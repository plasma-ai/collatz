---
name: theory/g2_divergence/L11806_paired_ternary_zero_boundary/_proof
title: Proof of the paired-prefix ternary-zero boundary
desc: A finite dyadic boundary calculation reduces every later inverse word to the positive
  1,2 cycle.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: '2026-10-29T07:10:42Z'
---

# Proof of the paired-prefix ternary-zero boundary

***


Write the actual source identity as
$$
2^t x_t=3^O n+C.
$$
An inverse word has slope and constant
$$
\alpha=2^{L-t}3^{O-A},\qquad
b=\frac{2^{L-t}C-c(w)}{3^A},\qquad m=\alpha n+b.
$$
Membership $b\in\mathbb Z[1/2]$ says that the odd-prime divisibility
condition holds at ternary source zero. For $A>O$, this condition together
with $3^{A-O}\mid n$ makes the endpoint numerator divisible by $3^A$;
for $A\le O$ the source term already has the required factors. The binary
source condition makes $x_t$ an integer. Every prefix of this inverse word
also has a dyadic constant: a denominator divisible by three, once acquired
under $b\mapsto 2b$ or $(2b-1)/3$, cannot later lose that factor.

Starting from $C/2^t$, enumerate these two inverse operations, allowing the
odd operation only when its result has denominator prime to three. At inverse
length $s$ and odd count $a$, its slope is $2^{s-t}3^{O-a}$. The exact
calculation for all $u$ in the statement checks the following facts through
$s=t$:

1. Every constant is nonnegative and every slope is at least one.
2. At $s=t$ all constants are integers. The only nodes with constant at most
   two are $(b,\alpha)=(0,1),(1,3),(2,3)$.
3. $0<C/3^O<3$.

| Blocks | Prefixes | Finite nodes | Integer-boundary nodes per prefix |
|---|---:|---:|---:|
| 1 | 2 | 78 | 12–13 |
| 2 | 4 | 1540 | 99–103 |
| 3 | 8 | 24614 | 765–795 |
| 4 | 16 | 373924 | 5725–5963 |

`evidence/main.py` constructs every node, checks the properties themselves,
and compares the exact per-prefix data with `evidence/assets/boundaries.json`.
At length $t$ denominators are integral because $C$ is odd, each inverse
step removes one possible factor of two, and no factor of three is permitted.
This computation is the finite part of the proof, not an inverse-depth survey.

After the integer boundary, zero permits only even inverses. Every positive
integer permits only positive integral inverses. Thus all later constants are
nonnegative. If $m=\alpha n+b<n$ for positive $n$, necessarily $\alpha<1$.
But the full carry identity then gives
$$
0\le b=\alpha\frac C{3^O}-\frac{c(w)}{3^A}<3.
$$
If $b=0$, its boundary constant was zero: no positive integral inverse step
can reach zero. Its slope is at least one, a contradiction. Otherwise $b$ is
one or two. Following its literal forward path to the integer boundary stays
in the cycle $1\mapsto2\mapsto1$. Its boundary constant is therefore also
one or two and has slope three. An inverse path within this cycle has relative
slope at least one when its target is one, and at least $2/3$ when its target
is two. Additional full cycles multiply that slope by $4/3$. The final slope
is consequently at least two, again a contradiction.

This proves the statement for every inverse length. It also covers any earlier
source clock within the same prefix: append the actual common suffix to a
proposed earlier join. This leaves its value, original slope and extra odd
count unchanged.

The ternary point zero is an evaluation of affine coefficients, not an ordinary
positive orbit. At a fixed tested prefix, a finite collection of paid ternary
classes therefore misses some positive source lift with sufficiently many low
ternary zeros. An infinite collection can still cover every nonzero ordinary
integer, and a later source position can add new classes. Neither possibility
is excluded.
