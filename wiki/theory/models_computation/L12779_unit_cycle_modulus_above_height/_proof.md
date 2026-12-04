---
name: theory/models_computation/L12779_unit_cycle_modulus_above_height/_proof
title: "Proof of L12779"
desc: "An exact finite reduction and integer interval injectivity exclude individually neutral insertions."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Proof of L12779

***

This proves the qualified statement of
[[theory/models_computation/L12779_unit_cycle_modulus_above_height/_index|L12779]].
Write Q=2^p, A=3^k, D=Q-A. A positive cycle has k>=1 and D>0.
For one positions t_0<...<t_(k-1), its affine numerator is

    S=sum_j 3^(k-1-j)*2^t_j.

Since t_j<=p-k+j, every rotated numerator obeys

    S_i<=Bmax=2^(p-k)*(A-2^k),      M<=Bmax/D.            (1)

We retain precisely the qualified input
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|D>A/(540 k^14) from L9583]].
Its L328/Rhin published-source qualification is not discharged here.

For fixed k and Q_2>Q_1>A,

    (Q_2-A)^2/Q_2-(Q_1-A)^2/Q_1
       =(Q_2-Q_1)*(1-A^2/(Q_1 Q_2))>0.                  (2)

Since Bmax/Q=(A-2^k)/2^k is fixed, it suffices to prove D^2>Bmax
at the least power Q_0 of two above A. It satisfies Q_0<2A, so

    Bmax<2 A^2/2^k,        D^2>A^2/(540^2 k^28).

The exact inequalities

    2^241>2*540^2*241^28,       41^28<2*40^28

show that 2^k>2*540^2*k^28 for every k>=241. For the monotonicity,
2^k/k^28 increases once ((k+1)/k)^28<2, and this ratio decreases
with k. Thus (1) gives M<D throughout the infinite tail.

For 1<=k<=240, compute Q_0=2^bit_length(3^k). The complete exact
comparisons leave only these failures of D^2>Bmax:

| p | k | D | Bmax |
| --- | --- | --- | --- |
| 2 | 1 | 1 | 2 |
| 5 | 3 | 5 | 76 |
| 8 | 5 | 13 | 1688 |

The next power of two passes in each row; (2) handles every larger p.
The evidence enumerates all binomial(2,1)+binomial(5,3)+binomial(8,5)=68
words of these three types and tests the full divisor D|S. Only 10 and
01 pass. Their phases are {1,2}. Excluding this terminal cycle proves
M<D for every nonterminal ordinary unit cycle. Repeated displayed words
cause no difficulty: the argument concerns their actual p,k,D.

## Individually neutral insertions

Suppose a literal positive integer output below M retains w^n, n>=1,
and has inserted blocks whose endpoints are congruent modulo D. The two
endpoints of each block lie in (0,M), an interval of width less than D.
They are therefore equal. Delete these blocks. Every retained letter still
carries its original pair of endpoint labels and parity, and the retained
walk closes under w^n. That affine map has slope (A/Q)^n<1 and the unique
fixed point of the source. Its phases include the source maximum M,
contrary to the strict cap.

A block need only be neutral at its actual entry; it need not act as the
identity on every residue. There is no bound on its length or on the
number of insertions. Joint corrections whose separate blocks move
nontrivially modulo D are not excluded.

The numerator and analytic bounds apply to rational unit words. Unit
integrality is used to remove the exceptional types and to make congruent
bounded endpoints equal. Native D|dS does not supply D|S, and the theorem
is not transferred to offset 13 or 235 or to another multiplier/sign.
