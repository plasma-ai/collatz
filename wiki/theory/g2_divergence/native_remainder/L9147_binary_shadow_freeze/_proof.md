---
name: theory/g2_divergence/native_remainder/L9147_binary_shadow_freeze/_proof
title: Proof of L9147
desc: Positive binary carry and bounded numerator height forbid cofinally changing suffix shadows of one positive ordinary source.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9147

***

Use the binary notation of
[[theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_proof|L9144]]:
$c_i=172-36s_i$, $128z_{i+1}=243z_i+c_i$,
$R_i=(13z_i-c_i)/128$, $Z_i=S^{7i}(R_0)$,
$K_i=5i-O(7i)$, and $B_i=3^{K_i}Z_i-R_i$.
Set $\lambda=243/128$ and $I=[-172/115,-136/115]$.

There must be a first switch of source symbols. A constant prefix of
length $q$ and deposit $c$ gives $128^q\mid115r+c$.
A fixed positive integer cannot satisfy this for every $q$.
The exact switch recurrence in
[[theory/g2_divergence/native_remainder/L9138_paid_positive_carry/_proof|L9138]]
therefore supplies an index $j$ with $B_j\ge2$. Its forcing is at least
$-208$, so for $i\ge j$,

$$
B_i\ge\frac{208}{115}
  +\left(B_j-\frac{208}{115}\right)\lambda^{i-j}
\ge\frac{208+22\lambda^{i-j}}{115}. \tag{1}
$$

For a selected shadow at length $N=i+1$, let $a^{(i)}$ be its source
state at block time $i$ and set $d=(13a^{(i)}-c_i)/128$.
L9144's interval argument puts both $a^{(i)}$ and $d$ in $I$.
Affine transport along the actual output word gives the exact identity

$$
w_N=3^{-K_i}(B_i+d). \tag{2}
$$

Suppose all selected heights are at most $C\ge1$. When the selected
initial source shadow changes between $N$ and $N+1$, L9144's rational
separation estimate is

$$
3^{K_i}\le(4212/115)C^2.
$$

Indeed the two shadows compared at time $7i$ have denominators at most
$C$ and $3^7C$, while their difference is at most
$[468/(115\cdot243)]3^{-K_i}$. Combining (2), $|w_N|\le C$, and
$d\ge-172/115$ shows that every change satisfies

$$
B_i\le\frac{172+4212C^3}{115}.
$$

By (1), changes are impossible once

$$
\lambda^{i-j}>\frac{4212C^3-36}{22}. \tag{3}
$$

The selected initial shadow is thus eventually one fixed negative
rational $a\in I$. But the native guards give $a\equiv r\pmod{128^N}$
at every selected precision. Clearing the fixed odd denominator of $a$
makes a nonzero integer divisible by arbitrarily large powers of two.
This contradiction proves the statement.

Only (3), not the existence of the shadows, forces the contradiction.
The open supplier
[[theory/g2_divergence/native_remainder/L9143_joint_shadow_height/_index|SH]]
would imply the hypothesis for one fixed positive source because each
least representative is at most that source. Bounded denominators alone
do not supply the cubic numerator bound used here.

The inputs are the plus-three binary deposits, their positive ordinary
carry, and the odd-denominator separation. The argument is not asserted
for arbitrary return words or for the control maps. Its integer use is
the final fixed numerator, rather than a limit of changing CRT originals.
