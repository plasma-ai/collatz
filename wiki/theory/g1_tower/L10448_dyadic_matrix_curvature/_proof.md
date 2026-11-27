---
name: theory/g1_tower/L10448_dyadic_matrix_curvature/_proof
title: Four-entry valuation invariants on a tending-depth tape
desc: Exact quadratic support identities produce row widths that no dyadic diagonal change can remove.
created: 2026-10-28T18:12:00Z
updated: 2026-10-28T18:12:00Z
---

# Four-entry valuation invariants on a tending-depth tape

Set $d_i=i+4$, so $S_i=i(i+9)/2$. For odd $h\geq9$ define

$$
i_a=(7h-9)/2,\quad i_b=(13h-9)/2,\quad i_c=(17h-9)/2,
\qquad (a,b,c)=(S_{i_a},S_{i_b},S_{i_c}).
$$

Direct substitution gives

$$
a+c=2b,\qquad b-a=c-b=15h^2.
$$

First use unit even stretches until $i_b$, half-length stretches
$r_i=\lfloor(i+5)/2\rfloor$ on $[i_b,i_c)$, and unit stretches
elsewhere. Each obeys $2r_i<3d_{i+1}$. The source coefficient at $S_i$
has binary valuation $E_i=\sum_{j<i}r_j$.

Put $n=\lfloor41h^2/2\rfloor$, $m=\lfloor4n/5\rfloor$ and
$j=b-a$. The rows $b,c$ and columns $0,j$ lie in the kernel matrix:
$0\leq j\leq n<b<c\leq n+m$. Their four entries are

$$
\begin{pmatrix}c_b&c_a\\c_c&c_b\end{pmatrix},
\qquad
\begin{pmatrix}E_{i_b}&E_{i_a}\\E_{i_c}&E_{i_b}\end{pmatrix}
\quad\hbox{for their binary orders}.
$$

The magnitude of the alternating order sum is

$$
\Delta=E_{i_a}+E_{i_c}-2E_{i_b}
=\sum_{i=i_b}^{i_c-1}\lfloor(i+5)/2\rfloor-(i_b-i_a)
=\tfrac{15}{2}h^2+O(h)>0.                         \tag{1}
$$

Adding any constants to rows or columns of the order matrix preserves
its alternating sum. Dividing by whole row gcds also only subtracts
row constants from the binary orders; their odd factors change none.
After making the rows integral and primitive, all entry orders are
nonnegative. If every order were at most $C$, the absolute alternating
sum would be at most $2C$. Thus some entry has order at least

$$
\lceil\Delta/2\rceil
=\tfrac{15}{4}h^2+O(h)
=\tfrac{15}{82}n+O(\sqrt n).                     \tag{2}
$$

These are exact first cases:

| $h$ | $n$ | $\Delta$ | $\lceil\Delta/2\rceil$ |
| --- | --- | --- | --- |
| 9 | 1660 | 576 | 288 |
| 15 | 4612 | 1635 | 818 |
| 21 | 9040 | 3234 | 1617 |
| 33 | 22324 | 8052 | 4026 |

Only four entries are needed, not enumeration of a large matrix.

## One fixed formal tape

Take $h=9\cdot3^k$, $k\geq0$, and use the half-length stretch on each
$[i_b(h),i_c(h))$, with unit stretches elsewhere. These intervals are
disjoint. Moreover $i_c(h/3)<i_a(h)$, so the preceding heavy interval
lies before the three indices for the next rectangle. Earlier even
counts cancel from (1), and every rectangle still has the stated value.

There can be no fixed profile $E_i=\beta S_i+o(S_i)$. On each
$[i_a,i_b)$ the even-count increase is $3h=O(h)$ while the support
increase is $15h^2$, forcing $\beta=0$. On $[i_b,i_c)$ the even-count
increase is $(15/2)h^2+O(h)$ over the same support increase, forcing
$\beta=1/2$. The difference between coefficient log height and $E_i$
is at most $r_i=O(i)=o(S_i)$, so both versions of the profile fail.

The finite $h=9$ tape has a retained positive odd source bank of 3573
bits realizing all 72 complete resets through $i_c=72$. Exact shortcut
iteration checks all letters and depths. Finite realizability does not
supply an unchanged integer for the infinite tape. Consequently this
obstruction does not refute the target or an actual-source cofinal supplier.
