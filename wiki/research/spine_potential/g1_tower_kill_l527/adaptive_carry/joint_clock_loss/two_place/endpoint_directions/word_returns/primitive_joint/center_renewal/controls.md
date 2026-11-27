---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/controls
desc: "Complete small-word minima distinguish raw residuals, primitive residuals and the full center price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/controls

***

## Joint transport and fresh finite cores

[[theory/g1_tower/L3828_primitive_center_renewal/_index|L3828]] allows both centers to change while the primitive
core stays fixed. Complete covers W<2^(N-2), with the saturation guard
checked, compare consecutive prefixes of the unchanged 27,379,4099
histories. Joint recentering reaches the next global minimum in five of
nine comparisons; fixed-source-center transport reaches it in one.
The fixed-core theorem, rather than this finite count, is what bounds
its possible cofinal margin.

Fresh Euclidean renewal reaches four of these nine next minima, with
two genuinely new cheap directions. For example old cores (64,63) and
(8,9) give (80,81) with coefficients (1,2). At
(M,m,N,S)=(7,23,11,8), the centers q0=1/9,qj=-1/2 have cleared
pair (829440,839808), full gcd 10368, primitive Q=-1 and W=144.
This is the complete next minimum. The Euclidean test retains every
nonzero remainder and the two adjacent terminal Bezout solutions,
then requires both coordinates positive. Its bounded list is not an
exhaustion of all integer coefficients.

## Unbounded raw-unit repair

For two independent primitive cores v_i=(x_i,y_i) with coprime
Q_i=x_i-y_i, let Delta=x1*y2-x2*y1. Choose a0,b0 with
 a0 Q1+b0 Q2=1 and put Y0=a0 y1+b0 y2. Every raw residual
 epsilon=+/-1 has the diagonal progression

\[
 x=y+\epsilon,\qquad y\equiv\epsilon Y_0\pmod{|\Delta|}.
\]

The common divisor is necessarily one. Its exact largest denominator
factor follows by generalized CRT: for 0<=u<=N,0<=z<=S and each
sign solve that congruence together with y=-epsilon modulo 2^u and
y=0 modulo 3^z. Take the least positive solution with y+epsilon>0.
Any other pair lies in its exact capped valuation cell and has no larger
factor than that cell's least representative. This exhausts unbounded
coefficients, not just a finite coefficient box.

It does not exhaust primitive-unit residuals when raw common content is
allowed. At (M,m,N,S)=(7,13,15,10), the old basis is
(14336,14337),(80,81), with determinant 14256. The best primitive-unit
center has

\[
 q_0=5/9,\quad q_j=8/13,\quad W=936,\quad
 (x,y)=(483328,483327).
\]

Its coprime coefficients are (373,-384), common content 11 and raw
residual 11. The complete raw-unit-family minimum is 1008. Omitting
content therefore loses the best primitive-unit center on this actual word.

Allowing every content divisor repairs that omission, but L3828's
adjugate identity then reaches every primitive rational direction.
It imposes no extra restriction merely from belonging to the old span.
The primitive-unit restriction itself also loses the global optimum:

\[
 q_0=1,\quad q_j=17/12,\quad (x,y)=(177152,177147),
 \quad Q=5,\quad W=680<936.
\]

Here the coefficients are (137,-192), content is 11 and raw residual
is 55. Both global assertions follow from a complete cover below 8192,
not from a center-height truncation. In this cheap interior the primitive
residual is prime to six; permitting smooth primitive residuals adds only
+/-1. Saturated axes are excluded only with the actual saturation guard.

| Original word, birth prefix p | Next N | Complete primitive-unit minimum W | Complete global minimum W | Global Q |
| --- | ---: | ---: | ---: | ---: |
| 27, 1 | 11 | 144 | 144 | -1 |
| 27, 2 | 15 | 936 | 680 | 5 |
| 27, 3 | 20 | 24624 | 5760 | 5 |
| 27, 4 | 27 | 1018720 | 320416 | 527 |
| 379, 2 | 19 | 19392 | 7680 | 5 |
| 379, 3 | 29 | 11031552 | 2657280 | 5 |
| 4099, 2 | 21 | 60534 | 30780 | 5 |
| 4099, 3 | 25 | 841320 | 164160 | 5 |
| 4099, 4 | 37 | 1045206720 | 328746816 | 527 |

These are finite optimization counterexamples. They do not refute a
cofinal supplier restricted to unit residuals on a hypothetical H1 path,
nor privilege 5 or 527 asymptotically.

## Fixed nonunit residuals and their alignment

[[theory/g1_tower/L3829_fixed_residual_envelope/_index|L3829]] gives the exact envelope E_k(N,S) over every
positive primitive pair with residual +/-k, k prime to six. It is tested
for k=1,5,527 on the terminal clocks of ten original words, including
regular ramp (N,S)=(924,825), shallow burst (119,94), and phase-four
clocks (1214,585),(2269,1066). There are 23676990 clock/sign cells;
all rational comparisons and maximizing witnesses are regenerated.
Independent exhaustive checks cover 80 small clock/residual cases.
Some compact exact values are:

| Original word | N,S | E_1 | E_5 | E_527 |
| --- | --- | --- | --- | --- |
| seven | 2,3 | 4 | 4/5 | 4/527 |
| 27 | 27,17 | 4194304/31835 | 1024/5 | 4194304/10013 |
| 379 | 29,14 | 4194304/31835 | 1024/5 | 4194304/30039 |
| 4099 | 37,17 | 68719476736/257407169 | 1024/5 | 4194304/10013 |
| 507 | 6,4 | 16 | 32/5 | 32/527 |

Every tied maximizing core is recovered by L3829's finite list. For
R=3^S x/(2^N y), three specified alignments A are reconstructed:
A=M, A=m/R, and one minimizer of the continuous penalty

\[
 (M+1)\max(1,|A-M|)\max(1,|RA-m|)/A.
\]

Both reduced center heights and the full gcd are then paid. This is
103 exact reconstructions, not all rational alignments. On the regular
ramp and shallow burst even the source price M+1 has already consumed
essentially the complete clock; a positive core envelope does not give
a cheap paid center. Seed seven's tied unit cores include (4,3),(8,9)
and its admitted original (28,27). No arbitrary tie is used to reject it.
The large-clock envelope computations establish no cofinal or polynomial
bound over varying residuals.

## Accumulated small heights

Individual small-target conditions do not prove a small accumulated cost.
Take (x0,y0)=(1,1),

\[
 (x_i,y_i)=(2^ix_{i-1}+y_{i-1},x_{i-1}),\qquad N_i=i(i+1)/2.
\]

The matrices have determinant -1, so all pairs are primitive. Their
logarithmic maximum-entry heights are i=o(N_i), but their sum is N_i.
Induction and product_(i>=1)(1+2^(-i))<4 give
2^N_i<=x_i<2^(N_i+2). Therefore

\[
 \sum_{i\le j}\log_2x_i\ge j(j+1)(j+2)/6,
\]

whose ratio to N_j is (j+2)/3. Summing epsilon times every global point
height is not a charge of epsilon N_j. Varying epsilon also changes the
fixed-dimensional theorem constant. The 64-step exact check is an
abstract height control, not a Collatz word or a cheap-center path.
A useful repeated renewal needs a proved telescope or another explicit
bound on all accumulated coefficient and alignment prices.

## Evidence and standing

These finite results and their explicit reductions are author-recorded.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|The entry point]] recomputes the complete covers,
raw-unit CRT maxima, primitive adjugate representations and fixed-residual
envelopes. The open cofinal supplier and arbitrary-length PC_h(b) remain
in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/_index|the argument]].
