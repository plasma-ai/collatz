---
name: theory/g0_cycles/L12165_sparse_nonfour_exclusion/_proof
desc: "A signed zero-run conductor cut, its exact published logarithmic input, and the threshold excluding every sparse positive resonant survivor."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12165_sparse_nonfour_exclusion/_proof

***

Put $M_0=3^{21}$ and $g=1004872583$. The predecessor congruence gives
$251N\equiv16\pmod {M_0}$. Therefore

$$
Z=\frac{251N-16}{M_0}\in\mathbb Z_{>0},\qquad
2^{36+l}Z'=3^{21+l}Z+F_l,\quad F_l=16\cdot3^l-81\cdot2^l. \tag{1}
$$

The forcing is negative below four, zero at four and positive above
four. The positive N recurrence implies $D=2^a-3^t>0$ by multiplying
its strictly positive relative corrections around the cycle.

## Signed word weights and the ordinary divisor

Let m count non-four labels. If m=0, (1) forces Z=0, impossible.
For $m>0$, let L be the longest cyclic four-run and rotate it to the
end. The remaining segment Q has total length $t_Q$, clock $a_Q$,
and signed integer affine numerator $B_Q$, so closure is

$$
DZ=3^{25L}B_Q,\qquad t=t_Q+25L,\quad a=a_Q+40L.         \tag{2}
$$

Here ordinary integrality is essential. Since $\gcd(D,3)=1$ and
Z is a positive integer, (2) implies $D\mid B_Q$ and $B_Q>0$.
Thus $D\le B_Q$. Rational full-U boundary data give no such divisor.

Put $c=2^{40}/3^{25}$. Exact comparisons give $1<c<\sqrt2$,
using $2^{79}<3^{50}$. For every $l\ge0$,

$$
\frac{|F_l|}{3^{21+l}}\le\frac{65}{3^{21}}.
$$

A prefix of k blocks has inverse slope

$$
\frac{2^{\text{prefix clock}}}{3^{\text{prefix length}}}
=c^k(2/3)^{\sum_{\text{prefix}}(l-4)}
\le c^k(81/16)^m.
$$

Each negative contribution to the exponent sum has magnitude at most
four and comes from a non-four block. This is why labels below four
are covered. Expanding the signed numerator and summing absolute
values at only the m nonzero forcing positions yields

$$
0<\frac{B_Q}{3^t}
<\frac{65m}{3^{21}}(81/16)^m c^J2^{-40L}.                \tag{3}
$$

The removed factor $3^{-25L}$ combines with $c^{J-L}$ to give
$c^J2^{-40L}$. The strict bound uses prefix length smaller than the
whole remaining segment. Let $\Delta=a\log2-t\log3$. Then

$$
0<\Delta<D/3^t\le B_Q/3^t.                             \tag{4}
$$

The m cyclic gaps give $L\ge(J-m)/m$. If $1\le m\le64$, use
$m\le2^6$, $81/16<2^3$ and $c<\sqrt2$ in (3) to get

$$
0<\Delta<2^{238-J/8}.                                  \tag{5}
$$

Indeed the constant is $6+3\cdot64+40=238$ and the coefficient
of J is at most $1/2-40/64=-1/8$.

## The published premise and its specialization

The external input is E. M. Matveev (2000), *An explicit lower bound
for a homogeneous rational linear form in the logarithms of algebraic
numbers. II*, English translation, Corollary 2.3, printed p.1219,
display (2.6) and the following $B^*$ clause. The
[[../library/matveev_2000_linear_forms/_index|library digest records the definitions, checked statement and unread proof sections]].
The statement was checked against the held transcription and printed
page image; no reconstruction or independent verification of its proof
is claimed here.

For $\Lambda\ne0$, the corollary gives

$$
\log|\Lambda|>-C_1(n) d^2\Omega\log(ed)\log(eB^*),
\qquad C_1(n)\le2^{6n+20},
$$

where d is field degree, $\Omega=\prod A_j$,
$A_j\ge\max\{d h(\alpha_j),|\log\alpha_j|,0.16\}$ and
$B^*=\max|b_j|$. This is the additive form of the theorem.
Apply it over $\mathbb Q$ to
$\Delta=a\log2-t\log3$ with $n=2$, $d=1$, $A_1=1$,
$A_2=2$ and $\Omega=2$. Here $a>t>0$, so $B^*=a$;
the heights and all floors are met. Unique prime factorization gives
$\Delta\ne0$, already positive by (4). It follows that

$$
\log\Delta>-2^{33}(1+\log a).                          \tag{6}
$$

This uses the printed second branch, with a deliberately loose constant.
No multiplicative replacement of the additive form is needed.

## The explicit threshold

Since $2^{41}<3^{26}$, positivity gives $L_f<5J$ and $a<41J$.
For all $J\ge2^{43}$,

$$
J/16-119>2^{33}(1+\log(41J)).                           \tag{7}
$$

At $J=2^{43}$ use $41\cdot2^{43}<2^{49}$, $\log2<1$,
and $2^{39}-119>50\cdot2^{33}$. The derivative of the difference
in (7) is $1/16-2^{33}/J>0$ thereafter. Since $\log2>1/2$,
(5) implies $\log\Delta<119-J/16$, contradicting (6) and (7).
Thus m must be at least 65.

[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/_index|The all-label ordinary product bound gives $J\ge47518826196561$ in the positive resonant stratum]],
which is greater than $2^{43}=8796093022208$. It excludes every
such survivor with at most 64 non-four labels. Leastness is used only
in importing that stratum from the source-to-target sketch, never in
the general large-J exclusion just proved.

## One exceptional label and the remaining scope

For the order $(4+r),4^{J-1}$ with $r\ge1$, direct closure gives

$$
N_{\min}=\frac{16\cdot2^r(2^{40J}-3^{25J})}{251D},
\qquad D=2^{40J+r}-3^{25J+r}.
$$

If $N_{\min}$ is ordinary, $D\mid2^{40J}-3^{25J}$ because D
is odd. Reducing $D$ modulo this divisor gives
$D\mid3^r-2^r$, since D is prime to three. This is the full
ordinary-conductor condition absent from an abstract word obstruction.
Scaling a rational boundary cycle by D produces an ordinary cycle with
forcing D, but then the cancellation that supplied the unit-forcing
divisor is unavailable. The evidence retains that control.

When m grows proportionally to J and L is small, the right side of
(3) can increase. Nothing here bounds the number of non-four labels in
an arbitrary ordinary source. Thus the arbitrary-order selection gap is
open, and neither this theorem nor its rational controls give arbitrary
physical-source coverage or sign/multiplier separation.
