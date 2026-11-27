---
name: theory/g2_divergence/native_remainder/L9164_fixed_remainder_recoding_barrier/_proof
title: Proof of L9164
desc: The two constant tapes determine the initial intercept, after which the actual late-switch output cannot be altered by carry choices.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Proof of L9164

For a constant input deposit $c\in\{172,136\}$ the rational source
is $z=-c/115$. Bounded intercepts make the real output bounded. The
21 seven-letter five-one deposits range from 96 to 729, so unwinding
the output recurrence puts $Y_0$ in $[-729/115,-96/115]$.
The dyadic affine formula and 2-adic integrality give
$Y_0=n/115$ with integer $-729\le n\le-96$.

In $\mathbb Z[1/2]$ modulo 115, $13/128\equiv1$. Multiplying
$Y_0=(13/128)(-c/115)+\beta_0$ by 115 therefore gives
$n\equiv-c\pmod{115}$. There are just eleven candidates:

| $c$ | Candidate numerators $n$ | Actual first-block one-counts |
| --- | --- | --- |
| $172$ | $-632,-517,-402,-287,-172$ | $4,3,3,3,5$ |
| $136$ | $-711,-596,-481,-366,-251,-136$ | $3,3,4,4,4,5$ |

Each count is obtained by seven exact applications of $S$ to $n/115$;
odd denominator makes the branch unambiguous. Only $n=-c$ has five
ones. Thus $Y_0=-c/115$ and
$$
\beta_0=-\frac c{128}.
$$
This forces the initial intercept, without assuming it stays constant.

Let $d$ be the source-prefix length used to select $\beta_0$ and choose
a tape beginning $0^L1$, with $L>d$. Its initial intercept is the same
as on the constant-zero tape, so its output starts exactly at
$R_0=(13z_0-172)/128$. Put $R_i=(13z_i-c_{s_i})/128$.
For adjacent source symbols 00, $R_i\equiv92\pmod{128}$;
for 01, $R_i\equiv16\pmod{128}$. These follow by substituting
the two consecutive source block recurrences. The native words of
these residues are respectively 1101110 and 1111000.

On a 00 transition the affine updates give $S^7(R_i)=R_{i+1}$.
Thus until the first 01 transition the actual output remains the
zero-carry remainder. At that transition its already determined word
is 1111000, which has only four ones. In fact its deposit is 112 and
$$
3S^7(R_i)=R_{i+1}+1.
$$
No choice of subsequent intercept can change this native word. This
contradicts the required five-one property.

For any fixed $d$, take the least ordinary integer $r\ge2$ realizing
the finite source code $0^{d+1}10$. The source cylinder is obtained
by iterating $z_i\equiv(128z_{i+1}-c_{s_i})243^{-1}$ modulo
$128^{d+3}$. Its single remainder $R_0$ is integral and
$2\le R_0<r$. The same forced word occurs at the first 01 transition,
with count and carry $(K,B)=(1,1)$ afterward. The evidence reconstructs
these ordinary witnesses for $d=1,2,4,8,16,32$, preserving every literal
source value and its original floor. The argument gives all finite $d$.

## Scope and controls

Negative rational constant tapes constrain a universal construction;
they are not treated as positive ordinary infinite sources. The finite
ordinary witnesses do not assert such an infinite source either.
The theorem rules out a bounded universal repair at this fixed slope,
not variable-count windows, other slopes, or a source-specific repair.
An initial intercept that is integral on any ordinary cylinder member
with the stated dyadic slope is automatically dyadic, so deleting that
word alone does not evade the initial argument.

The proof uses the exact positive-three deposits and the congruence
$13/128\equiv1\pmod{115}$. Signed-three and native-five substitutes
do not preserve its eleven candidates or its forced transition.
