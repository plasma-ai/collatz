---
name: theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms
desc: |
  For independent geometric gaps, the most likely ternary Syracuse
  residue at every positive depth is minus one. The runner-up is
  unique and its probability divided by the largest tends to a number
  strictly between 0.752706 and 0.752801. This concerns a random word.
tags: []
sources: []
id: L14157
statement: |
  Let g_i be independent with P(g_i=g)=2^(-g) for integer g>=1
  and H_i=sum_(j=1)^i g_j. For n>=1, v mod 3^n, set
  D_n(v)=2^n P(sum_(i=1)^n 3^(i-1) 2^(-H_i) = v mod 3^n).
  Put C_n=D_n(-1) and N_n=max_(v != -1 mod 3^n) D_n(v).
  The unique maximum is at -1. The unique second class is
  -1+3^r/2^(r+1) mod 3^n where r=0,1,1,2 at n=1,2,3,4
  respectively and r=n-3 for n>=5. For all n, N_n<0.754 C_n.
  Both C_n and N_n increase strictly to finite limits C and N
  with 1.462192<C<1.462254, 1.100648<N<1.100739 and
  0.752706<N/C<0.752801. [map: Syracuse offset law]
status: proved
tier: 0
depends_on: []
created: 2026-12-21T20:53:45Z
updated: 2026-12-21T21:22:26Z
---

# theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|_proof]]: First visits to 1 for the odd part of three times the input minus
one give a displaced sum for every competing class. Three vertices
reduce the comparison to one family. Two finite calculations bound
the omitted subtrees and separate the leading classes.

[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/_index|evidence/]]: Two integer and rational calculations enclose the first two
rescaled Syracuse masses. Their gap tables and treatments of the
first omitted edge are different.

***

**At every depth the most likely Syracuse residue is $-1$, and
the second most likely residue is unique.**

## Statement

Let $g_i$ be independent positive integers with
$\Pr(g_i=g)=2^{-g}$. Put $H_i=\sum_{j=1}^i g_j$ and
$$
 Y_n=\sum_{i=1}^n3^{i-1}2^{-H_i},\qquad
 D_n(v)=2^n\Pr(Y_n\equiv v\bmod 3^n).
$$
Use modular inverses for powers of two. For $n\ge1$ write
$C_n=D_n(-1)$ and $N_n=\max_{v\ne-1\bmod 3^n}D_n(v)$.
Then $N_n<0.754C_n$. Exactly one class attains $N_n$,
$$
 x_r=-1+\frac{3^r}{2^{r+1}}\pmod{3^n},\qquad
 \begin{array}{c|ccccc}
 n&1&2&3&4&n\ge5\\ \hline
 r&0&1&1&2&n-3 .
 \end{array}
$$
Both $C_n$ and $N_n$ increase strictly to limits satisfying
$$
 \begin{gathered}
 1.462192<C_\infty<1.462254,\qquad
 1.100648<N_\infty<1.100739,\\
 0.752706<N_\infty/C_\infty<0.752801 .
 \end{gathered}
$$

## What it says

For $n\ge5$ the first two classes agree in exactly $n-3$ low
trits. In particular one must allow the second address to move.
The largest probability is $2^{-n}C_n$ and the second is
$2^{-n}N_n$. Scaling cancels in their ratio.

The law is $\pi_n=2^{-n}D_n$ in
[[../library/pratiher_2016_residue_automata/_index|Pratiher's version 9]],
p. 6, Proposition 4.2(b,c), equations (6) and (7).
[[../library/pratiher_2016_residue_automata/conjecture_4_8|Conjecture 4.8]]
on p. 8 asks for the unique mode at every depth and a limiting
ratio near $0.753$. Question Q3 on p. 23 repeats the request about
the mode. The comparison here answers both parts and identifies
the runner-up at every depth.

## What it does not give

This is a statement about a probability distribution. It supplies
no conclusion about convergence from an individual positive integer.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(b)]]
gives a finite positive limit for $(2/3)^n\max_v R_n(v)$, where
$R_n=(3/2)^nD_n$. The present calculation identifies both leading
classes and gives numerical enclosures. Pratiher, p. 8, credits
the first-visit tree at minus one to Winkler and gives the family
$x_r$ and finite comparisons. The proof here keeps the displacement
of each vertex for all residues agreeing with minus one through
a prescribed depth.

**The search behind "new".** On 2026-12-21 the ledger, research,
theory and library cards were searched for Syracuse laws, ternary
densities and offsets, mode, runner-up, largest atom, maximizing
residue, Pratiher and the arXiv identifier. The comparison included
$2^n\pi_n$ and $(2/3)^n R_n$. A literature search included the
mode and rescaled mass at minus one. This comparison makes no
claim of priority.

## Standing

Proved, tier 0. The [[research/models_computation/tao_power_rate/two_syracuse_atoms|report on the two working proofs]]
records their contributions and the scope of the second reading.
The first supplied the location argument and the truncated-gap
calculation. The second derived a different enclosure by following
division by two. A separate GPT-6 reader checked the first argument
independently of its writer and the GPT-6 card author. The card
author derived both comparisons and ran both certificates. The
argument uses no other claim or external theorem. The references
above supply context.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|proof]], including the reductions for
omitted children and long continuations. From the repository root
run both [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/_index|finite certificates]] with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/main.py
~~~

## Roadmap

The location and ratio bounds require no further mathematical input.
