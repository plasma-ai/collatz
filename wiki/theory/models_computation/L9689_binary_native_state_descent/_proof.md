---
name: theory/models_computation/L9689_binary_native_state_descent/_proof
title: "Proof of L9689"
desc: "Four affine transition identities, exact native cut congruences, telescoping type changes and complete global peak bounds."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T06:46:00Z
---

# Proof of L9689

***

For a positive exponent word a of length m and total A put

$$
F_a(u)=\frac{3^m u+N_a}{2^A},\qquad
N_a=\sum_{j=0}^{m-1}3^{m-1-j}2^{a_1+\cdots+a_j}.
$$

The complete charge of a block is the maximum of its productions $3x+1$,
before any division. This also bounds all its halving steps. For the source
words and the two cut maps,

$$
F_R(u)=\frac{27u+23}{32},\quad
F_Q(u)=\frac{2187u+3443}{2048},\quad
H_Q(u)=\frac{4187u+12995}{2048},\quad
H_R(u)=\frac{4187u+9511}{3888}.
$$

Let $r=23/5$, the fixed point of $F_R$. The fixed point of $F_Q$ is
$-3443/139$. In a mixed positive cyclic cover all cuts exceed r: at a
minimum v below r, either predecessor map takes every cut at least v to
a value greater than v. If the minimum equals r, backwards propagation
through R eventually reaches Q and gives the same contradiction.
Thus R decreases and Q increases the cut. Pure R has only the nonintegral
fixed cut r; pure Q has no positive fixed point. Every ordinary cover is
therefore mixed.

## Four transitions and preservation of type

The state at a cut is the next source block. Direct expansion gives

$$
F_T H_Q=H_Q F_Q,\qquad F_I H_Q=H_R F_Q,\qquad
F_J H_R=H_R F_R,\qquad F_K H_R=H_Q F_R,
$$

where composition is read from right to left and

$$
T=(2,1,2,2,1,2,1),\quad I=(3,1),\quad
J=(2,2,1),\quad K=(2,1,1,2,2,1,2,1).
$$

Equivalently, a source run $Q^kR^j$ with $k,j\geq1$ becomes
$T^{k-1}IJ^{j-1}K$. This is an identity for all run lengths, not an
extrapolation from a finite search. The four source-to-target transitions
have the following changes in length and exponent sum:

| Transition | Source block | Target block | Change in $(n,E)$ |
|---|---|---|---|
| QQ | Q | T | $(0,0)$ |
| QR | Q | I | $(-5,-7)$ |
| RR | R | J | $(0,0)$ |
| RQ | R | K | $(5,7)$ |

There are equally many QR and RQ transitions on a cyclic cover. Both
totals are therefore preserved, and the target endpoints close by the
four displayed identities.

## Ordinary realization

An ordinary Q input has the exact cylinder
$u\equiv1095\pmod {4096}$. Writing $u=1095+4096t$, positivity gives
$t\geq0$ and

$$
H_Q(u)=2245+8374t,
$$

a positive odd integer.

Every R/Q cut has the five incoming exponents $(2,2,1,2,2)$.
For an incoming Q they are its last five exponents. For an incoming R,
its last three are $(1,2,2)$ and the preceding block ends in $(2,2)$.
The incoming endpoint identity gives

$$
u\equiv199\pmod {243}.
$$

The outgoing R cylinder is $u\equiv43\pmod {64}$. Combining the
two coprime congruences yields

$$
u=3115+15552t,\quad t\geq0,\qquad
H_R(u)=3357+16748t.
$$

This is again a positive odd integer. These computations use the incoming
word of the same integer orbit; a freely chosen rational word need not
satisfy the ordinary positive representative bounds.

Every target block now joins positive odd integer endpoints through its
positive-word affine identity. Such a block is native. Indeed, for length
$m>1$ write $N_a=3^{m-1}+2^{a_1}N_{\rm tail}$, with
$N_{\rm tail}$ odd. The endpoint equation gives

$$
3^{m-1}(3y_0+1)
=2^{a_1}\bigl(2^{A-a_1}y_m-N_{\rm tail}\bigr).
$$

The bracket is odd, so $v_2(3y_0+1)=a_1$. Divide and repeat with the
tail. For length one the odd endpoint gives the same valuation directly.
Every intermediate label is positive. The joined path is consequently one
positive ordinary cycle, with all stated exponents exact.

R has type $(3,5)$ and Q has type $(7,11)$, so $E<2n$ in both
the source and target. A target containing label one would be terminal
and have every exponent two. It is therefore nonterminal, whether or not
the displayed word is a repetition of a shorter primitive period.

## Complete global-height bounds

Let U be the greatest source cut. It starts R and immediately follows Q:
a Q at U would increase it, and an R predecessor would have a larger cut.
For $u\geq r$ the source complete charges are

$$
C_R(u)=\frac{9u+5}{2},\qquad C_Q(u)=\frac{27u+19}{4}.
$$

Every Q input is at most $F_Q^{-1}(U)$, and the Q immediately before U
attains this bound. Hence the largest Q charge is

$$
S(U)=C_Q(F_Q^{-1}(U))=\frac{512U-476}{81}.
$$

It dominates every R charge because
$S(U)-C_R(U)=(295U-1357)/162>0$ for $U>r$.
Thus $M_{\rm source}=S(U)$.

A T transition has two source Q steps ahead before leaving its second
Q endpoint, so its source input is at most $F_Q^{-2}(U)$.
An I input is at most $F_Q^{-1}(U)$, and every J or K input is at most
$H_R(U)$ after applying the cut map. All phase-production functions have
positive slope. Applying these input bounds gives the following complete
target bounds for $U\geq u_0=6838/187$:

| Target block | Input used for the bound | Complete charge bound |
|---|---|---|
| T | $H_Q(F_Q^{-2}(U))$ | $(1071872U+709516)/177147$ |
| I | $H_Q(F_Q^{-1}(U))$ | $(4187U+7567)/729$ |
| J | $H_R(U)$ | $(4187U+10807)/1296$ |
| K | $H_R(U)$ | $(4187U+14455)/768$ |

Here is a finite exact certificate for the table and its domain. Beginning
with an affine input $sU+t$, list the production $3sU+3t+1$ and
replace $(s,t)$ by $(3s/2^a,(3t+1)/2^a)$ at exponent a. Each
displayed block bound is one of the resulting lines. Subtract every line
from that block's bound: all slopes are nonnegative and all values at
$u_0$ are nonnegative. The same comparisons hold with the T bound in
place of each block's bound. These rational comparisons, including all
twenty target production lines, are retained in the exact evidence.
Therefore, even when T does not occur,

$$
M_{\rm target}\leq\frac{1071872U+709516}{177147},\qquad
M_{\rm source}-M_{\rm target}
\geq\frac{256(187U-6838)}{177147}.
$$

In an ordinary cover $U\geq3115>u_0$ by the R-cut congruence, so
the decrease is strict. The weaker Q-cylinder consequence
$U\geq F_Q(1095)=1171$ already suffices.

## Rational and control boundaries

The same affine construction closes positive rational periodic words.
At low cuts it need not decrease height: QR has
$U=160477/6487<u_0$, and its IK target has whole maximum
$996988/6487$, larger than the source's $976252/6487$.
This does not contradict the ordinary theorem.

The coefficients and cylinders are those of $3x+1$. At input 1095 the
first native valuation is one for $3x+1$, two for $5x+1$, and two
for $3x-1$, so the stated Q certificate is not shared by either control.
Terminal repetitions have only exponent two and do not have an R/Q cover.
Nothing here forces an arbitrary ordinary cycle into the covered language.
