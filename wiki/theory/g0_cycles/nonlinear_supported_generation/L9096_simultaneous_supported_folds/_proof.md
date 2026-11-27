---
name: theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds/_proof
desc: "Proof and exact scope of L9096."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds/_proof

***

The fixed source states are

$$
\begin{gathered}
156793,117595,176393,132295,198443,297665,223249,167437,\\
62789,11773,4415,6623,9935,14903,22355,33533,12575,18863,\\
28295,42443,63665,47749,8953,6715,10073,7555,11333,2125,\\
797,299,449,337,253,95,143,215,323,485,91,137,103,155,233.
\end{gathered}
$$

The retained input `assets/simultaneous_fold.json` in the
[[research/g0_cycles/nonlinear_supported_generation/evidence/_index|shared evidence]]
contains these states, the word, support and parity certificates.
Replay generates the source from the fixed start and length, freezes
its support, and only then generates the target at $5\cdot156793/7$.
Every source and target equation is checked at its exact 2-adic exponent.

The first source boundaries are multiples of 7, and their $5/7$
images are the three target boundaries. Their new middles factor as

$$
167993=7\cdot103\cdot233,\qquad
188993=7^3\cdot19\cdot29.
$$

The source supplies 103 and 233 near its end, 19 at 95 or 323,
29 at 117595, and primes 5 and 7 elsewhere in its fixed states.
Thus all target states are supported. Each generated row occurs once.
Direct rational multiplication gives

$$
\begin{aligned}
&\rho(470379)\rho(352785)\rho(529179)\rho(396885)\\
&=\rho(335985)\rho(503979)\rho(377985)\rho(566979)
=\frac{1814336}{1814319}.
\end{aligned}
$$

For each prime in $S$, use the coordinate
$v_p(t+1)-v_p(t)$. These vectors give the full identity, not merely
the two displayed charges. Their reductions modulo 2 also describe
the quadratic class of $t(t+1)$. The parity sums at the prime sets

$$
\{5,17,19,29,31,43,97,883,1511,1609,1987,5659,26459\},
\qquad\{29,811\}
$$

annihilate all 42 source classes. The first evaluates to 1 on each
of the first two target classes; the second does so on each of the
last two. This certifies all four escapes without any completeness
claim about supported neighbors. Exact rational row reduction of the
explicit vectors gives ranks 42 and 44. These are dictionary ranks,
not a rank of 44 for an occupied family with 42 rows.

The target path has minimum 111995, below the first five source
states' minimum 117595. The entire donor context has minimum 91,
so this does not lower the full source minimum. The target endpoint
141745 differs from the old endpoint 198443, so the old tail cannot
simply be attached. Moreover

$$
3\cdot141745+1=4\cdot106309,\qquad106309=7\cdot15187.
$$

The prime 15187 is absent from the fixed support and from the
complete source path to 1. Determinism forces this successor in any
ordinary cycle containing the four target rows. Hence no such cycle
can stay on $S$. The four-row conductor is $2^6-3^4=-17$, so the
four rows alone cannot form a positive closed unit cycle either.

This finite construction establishes simultaneous literal acceptance
on one positive path. It supplies neither a positive periodic source
nor a universal closed-target construction.
