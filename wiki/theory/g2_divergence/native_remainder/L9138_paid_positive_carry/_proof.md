---
name: theory/g2_divergence/native_remainder/L9138_paid_positive_carry/_proof
title: Proof of the positive carry and its original price
desc: Exact switch residues start a positive recurrence, and a dyadic divisibility bound pays the initial switch time.
tags: []
sources: []
created: 2026-10-28T06:43:00Z
updated: 2026-10-28T06:43:00Z
---

# Proof of the positive carry and its original price

The [[theory/g2_divergence/native_remainder/L9135_paid_variable_clocks/_index|native construction]]
gives $3\le R_0<r$ and
$128R_{i+1}=243R_i+D_i$, where
$D_i=172-36(2s_i-s_{i+1})\in\{100,136,172,208\}$.
For an actual output word of length seven, with $o$ ones and deposit $E$,
substitution in the definitions gives

$$
K_{i+1}=K_i+5-o,\qquad
B_{i+1}=\frac{243B_i+3^{K_{i+1}}E-D_i}{128}. \tag{1}
$$

The output word is read from $S^{7i}(R_0)$; its guards are not an
independent choice. Thus (1) describes one literal orbit for every $i$.

## The initial switch and its guards

Before the first switch, $(K,B)=(0,0)$. The remainder residues modulo
128 for the pairs 00,01,10,11 are respectively 92,16,116,40. The constant
pairs have the matching native word. The switched words are 1111000
and 1100101, with four ones and deposits 112 and 204, giving
$(K,B)=(1,1)$ and $(1,4)$ respectively.

After a source block, $z_i\equiv z_{i+1}\equiv2$ modulo 3, so
$R_i\equiv2$ modulo 3. Combined with the residue modulo 128, this fixes
the next output residue modulo 128 after division by three. It yields:

| Symbols beginning at the first switched pair | Actual output words | Successive $(K,B)$ |
| --- | --- | --- |
| 010 | 1111000, 0110011 | $(1,1),(2,22)$ |
| 011 | 1111000, 0101000 | $(1,1),(4,85)$ |
| 100 | 1100101, 1111101 | $(1,4),(0,7)$ |
| 1010 | 1100101, 1101110, 1011111 | $(1,4),(1,10),(0,22)$ |

For example, after 01 the output residues for the following pairs 10
and 11 are 39 and 99; after 10 they are 32 and 92. These determine the
seven actual bits. Substituting the deposits in (1) gives the table.
An initial constant prefix does not change these calculations.

Hence at some index $j$, at most one block after the first switch,
$B_j\ge2$. Earlier carries are zero or the single value 1. Since $E\ge0$
and $D_i\le208$, equation (1) gives

$$
B_{i+1}\ge\lambda B_i-208/128,
\qquad B_i\ge C+(B_j-C)\lambda^{i-j}\quad(i\ge j),
$$

where $C=208/115<2$. This proves nonnegativity and the lower bound
without assuming that $K$ is nonnegative.

## Paying the switch from the original integer

Let $q$ be the number of initial constant symbols before the first
different symbol. Iterating that constant affine source branch gives

$$
128^q(115z_q+c_0)=243^q(115r+c_0),\qquad c_0=172-36s_0.
$$

Coprimality forces $128^q\mid115r+c_0$. Positivity of this fixed integer
implies $q\le L$. It also rules out an infinite constant positive
ordinary source. Thus a first switch exists and $j\le L+1$.
This is where one fixed ordinary integer, rather than a 2-adic tape,
pays the initial delay.

The remainder recurrence also gives
$0<R_i\le\lambda^i(R_0+C)$. Put
$c_*=(B_j-C)\lambda^{-j}>0$. Then $B_i\ge c_*\lambda^i$, so

$$
\frac{Z_i}{H_i}=1+\frac{R_i}{B_i}
\le1+\frac{R_0+C}{c_*}=A.
$$

Using $B_j-C\ge22/115$ and $j\le L+1$ proves the stated original-paid
upper bound for $A$. Both inequalities apply to the same literal output
at every later block anchor. Between anchors each step decreases a state
by at most a factor of two; thus divergence at these anchors is equivalent
to divergence of the whole output. This proves the stated equivalence
with $H_i\to\infty$, and supplies no estimate controlling $K_i$.

## Controls and verification record

The argument uses the plus-three deposits and the exact switch values.
For the reflected $3x-1$ dynamics the forcing is negative; the positivity
used here is unavailable. For $5x+1$ the five-one seven-step multiplier is
$3125/128>2$, so the analogous temporal remainder has negative leading
coefficient, instead of $256-243=13>0$. No growth claim here excludes
either control.

Author proof, with finite exact checks of the recurrence, guards, price
and comparison in the [[research/g2_native_remainder/evidence/_index|evidence]].
No independent review or formal verification. The carry is an affine state,
not an ordinary orbit: its possible successive values 4 and 7 cannot be
joined by any native return of 4, whose orbit is $4,6,9,5,3,2,3,2,\ldots$.
