---
name: theory/models_computation/burst_compression/L11445_complete_divided_native_prices/_proof
title: Proof of L11445
desc: "Exact argument and limitations for finite complete divided image prices and jet bounds."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11445

***

The complete scalar gluing step uses [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433]]; the finite arithmetic and specified vectors are checked below.

For each selected pivot put $D=\det A_B$, $R=\operatorname{adj}(A_B)A_F$,
and divide by the full integral polynomial gcd $f=\gcd(D,R_{ij})$.
The evidence verifies $A_BR=DA_F$, all divisions in $\mathbb Z[Y]$,
$f(8/s)\ne0$, and the maximum degree of every quotient.
For any saved ordinary kernel vector $r$, the entire lift is

$$T_F=(D/f)r_F,\qquad T_B=-(R/f)r_F.$$

It satisfies $AT=0$ and $s^{L_B}T(8/s)=d_Br$, where
$d_B=s^{L_B}(D/f)(8/s)$. With integral Bezout coefficients for the
scalar gcd $g$, degree padding by $1-Y$ at $s=9$ and $1-3Y$ at
$s=25$ constructs a complete integral lift of $gr$. No claim of
minimal degree or minimum image height is made.

| Word | n | c | s | g | Full degree | Image height, log base two |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Thue--Morse | 6 | 5 | 9 | 1 | 70 | 139.569 |
| Thue--Morse | 12 | 7 | 9 | 1 | 557 | 494.663 |
| Period 1010010101 | 9 | 6 | 9 | 11 | 257 | 295.970 |
| Period 0011 | 12 | 2 | 9 | 125 | 619 | 316.994 |
| Period 1010010101 | 12 | 2 | 9 | 121 | 699 | 338.602 |
| Thue--Morse | 6 | 5 | 25 | 1 | 70 | 209.370 |
| Thue--Morse | 12 | 7 | 25 | 1 | 557 | 723.456 |

The ternary rows are paid by $R_n$; all comparisons use integers.
Every coefficient cost is reconstructed and bounded. These selected
family gcds are not asserted to be the index of the whole image.

For the three periodic saved vectors, Taylor expansion at $8/9$
modulo $p^6$, with four jets, supplies a rational dual certificate
integral on every allowed jet column and on $p^6I$. Its value on the
constant target has reduced denominator $p$, for $p=11,5,11$
respectively. Hence $p\mid t$ for any lift of $tr$. This proves the
factor eleven is necessary and sufficient for the original order-nine
saved vector. It does not prove that $5^3$ or $11^2$ is necessary for
the order-twelve vectors. Further chart selection is not an index theorem.

For each $n=2,3,4,5$ the verifier enumerates every binary word of
length $3n-3$ whose cutoff-two pair is strict, respectively
$6,48,384,3072$ words. It computes all maximal minors and their full
common factor, builds all divided pivot scalars with full degrees,
constructs and checks every coordinate of a glued polynomial vector,
and verifies its specified odd coordinate and paid height. The resulting
scalar gcds are one or five. This is the finite range stated, not a
universal assertion.

The same computations at $8/25$ retain all powers $25^L$ and padding
coefficient cost. They do not supply the positive ternary source margin;
the five-map source price remains adverse. All results are finite and
author-recorded.
