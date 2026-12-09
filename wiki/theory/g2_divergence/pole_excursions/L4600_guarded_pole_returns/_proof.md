---
name: theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns/_proof
title: "Guarded returns between the 17/32 pole and the two B phases \u2014 argument"
desc: "Exact proof, controls and limitations of L4600."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-12-09T08:21:53Z
---

# Guarded returns between the 17/32 pole and the two B phases — argument

***

Write a binary word in chronological order. For a word $U$ of length $L$
and weight $O_U$, define its carry by

$$
T_U(x)=\frac{3^{O_U}x+C_U}{2^L},\qquad
C_{i+1}=\begin{cases}3C_i+2^i,&U_i=1,\\C_i,&U_i=0.\end{cases}
$$

For affine maps $\phi(x)=ax+b$ and $\psi(x)=a'x+b'$, the identity
$T_Z\phi=\psi T_U$ is equivalent to

$$
a'=3^{O_Z-O_U}a,\qquad
2^L b'=3^{O_Z}b+C_Z-a'C_U.                 \tag{1}
$$

The elementary step update, for input bit $e$ and output bit $f$, is
$a'=3^{f-e}a$, $b'=(3^f b+f-a'e)/2$.

The six transitions are as follows.

| Source | Target | Input word | Output word |
|---|---|---|---|
| P | P | `111110100000000011` | `000111111100010000` |
| P | P | `111110000000000011` | `010000111101010000` |
| B2 | P | `11011101100` | `01111010101` |
| B3 | P | `11101101100` | `11101010101` |
| P | B2 | `1111101000000001110111` | `0001111111110011000100` |
| P | B3 | `11111000000000011111110` | `01000011111100101011001` |

The remaining edges are B2 to B2 with `110`/`110`, B2 to B3 with
`110`/`011`, B3 to B2 with `1110`/`1110`, B3 to B3 with `1110`/`1011`,
and P to P with `1`/`1`. Direct substitution in (1) proves every identity.
The retained checker independently computes the whole-word carries and all
one-step coefficients. Enumeration of these eleven specified paths, including
their endpoints, gives the stated 61 states and exact extrema. The displayed
arrows themselves prove strong connectivity of the three distinguished vertices.

An identity of rational affine maps is not alone a literal history. The unique
input residue of a length-$L$ word is $-C_U3^{-O_U}$ modulo $2^L$.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
If an actual input follows $U$ and $\psi(T_U(x))$ is 2-adically integral,
solving $T_Z(y)=\psi(T_U(x))$ backwards gives an integral $y$ with precisely
word $Z$. By (1), this $y$ is $\phi(x)$. The endpoint maps here have only
power-of-two denominators. Their integrality guards are respectively
$31,27,7\pmod {32}$. Initial integrality is therefore ordinary integrality,
and positivity makes all subsequent outputs positive ordinary integers.
Intermediate expressions with powers of three in their denominator are values
of this same actual orbit; their odd-prime divisions are thereby justified.

A pole guard is five future odd steps. A common-one pole edge needs the next
pole guard as well, hence six future odd steps in all. The B guards must be
checked as actual residue conditions; binary digits are not parity words.
An infinite concatenation must satisfy every terminal guard. Finite word
availability does not force such a concatenation on an already fixed source.

For the first six edges, replacing the map by $3x-1$ or $5x+1$ while retaining
the displayed source and target affine maps gives a nonzero offset residual;
the checker computes it exactly. Sign conjugacy changes the affine maps and
the ordinary positive domain. Neither formal transport nor strong connectivity
is a source-contraction theorem for those cousins.

The return lengths are explicit witnesses. No search-completeness or minimality
claim is used. A search that merges paths or restricts intermediate exponents
would not justify either assertion.
