---
name: theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/_proof
desc: |
  Lift the full word to ordinary inputs, sum reciprocal
  corrections by size and enumerate candidates for three
  edges by splitting the word at a fixed position.
tags: []
sources: []
created: 2026-12-23T04:50:24Z
updated: 2026-12-23T04:50:24Z
---

# theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/_proof

***

We use the [card notation](_index.md) and the exact input and
image classes of
[[theory/g0_cycles/L13062_paired_window_lift_graphs/_proof|L13062]].

## 1. Where the walk starts

At a context $bf$ of two words of length $L$, the representative
$r$ is the unique integer in $[0,P_f Q_b)$ with
$$
 r\equiv-\tau_f Q_f^{-1}\pmod{P_f},\qquad
 r\equiv\tau_b P_b^{-1}\pmod{Q_b}.
$$
An edge shifts one place and applies the first label of $f$
to $r$, obtaining exactly the new representative.

In the native graph the single-letter input classes are
$0\bmod16,13\bmod32,11\bmod64$, pairwise disjoint. The image
classes $0\bmod9,11\bmod27,14\bmod81$ are also disjoint.
The first context determines the state just after its future,
so at most one new label can be appended. Inverting its past
likewise permits at most one preceding label. Zero occurs only
at the deleted context.

A walk therefore gives an integral path $z_0,\ldots,z_{2L+m}$
along $W$, with $z_{L+i}$ the representative at vertex $i$.
Invert the first past and append the final future. Overlaps
agree because the middle states are linked by actual steps.
All states are positive by the native inverse classes. Conversely
such a path gives a walk exactly when
$$
 z_{L+i}<P_{W[L+i:2L+i]} Q_{W[i:L+i]}\quad(0\le i\le m)
 \tag{1}
$$
since both congruences hold automatically. Inverting the past
and dropping its nonnegative translation gives $z_i<H_i$.
Hence $z_0$ is the least nonnegative residue
$-\tau_W Q_W^{-1}\bmod P_W$. One word gives at most one walk.

If the whole word has period $r\le m$, vertices zero and $r$
coincide. Inverting the same past gives $z_r=z_0$, proving the
fixed point assertion. Periodicity just of the central labels
does not suffice. The native word $01111022$ at depth three
has central labels $11$ but $F_1$ fixes only $1/5$.

## 2. The cost on a simple walk

The inputs $z_i$ for $0\le i\le m$ are distinct on a simple
walk, since each determines its next $2L$ labels. In
$[16^k,16^{k+1})$, at most $3^{k+1}$ such inputs have
$k+1$ more labels available. Each such word fixes a class
modulo at least $16^{k+1}$. At most $k$ more inputs lack
that much future. Consequently
$$
 \sum_{i=0}^m z_i^{-1}
 \le\sum_{k\ge0}(3^{k+1}+k)16^{-k}<4.
$$
Along any indicated segment the ratio $z_b/z_a$ equals
$Q_U/P_U$ times a product of factors $1+t_j/(q_j z_i)$.
Their product lies between one and $\exp(20/81)<4/3$,
using $\exp(u)\le1/(1-u)$ for $0\le u<1$.
Now $1\le z_i<H_i$ gives the ratio bounds. For $U=W[0:m]$
the ratio is at most $(27/32)^m(3/2)^B$ and
$H_0\le64^{2L}$. Taking logarithms gives the length bound.

## 3. Native counts

The [integer check](evidence/_index.md) gives the following
numbers of starting vertices with a walk of at least $s$ edges.

| $L$ | $s=3$ | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 2991 | 262 | 31 | 6 | 1 | 0 | |
| 8 | 27562 | 2605 | 271 | 34 | 9 | 2 | 0 |

To cover all starts with three edges split their first $2L+3$
letters into $A,B$ of lengths $L+1,L+2$. Write $B_0$ for
$B$ without its last three letters, and $a(U)$ for the least
nonnegative input of a word $U$ modulo $P_U$. Then
$$
 z_0=a(A)+P_A n,\quad 0\le n<P_{B_0}\le P_B/16^3,
 \qquad n\equiv (a(B)-F_A(a(A)))Q_A^{-1}\pmod{P_B}.
$$
The range follows from $z_0<H_0$. For each $Q_A,P_B$ sort the
residues $a(B)Q_A^{-1}\bmod P_B$. For each $A$ read the circular
half-open interval of width $P_B/16^3$ beginning at
$F_A(a(A))Q_A^{-1}\bmod P_B$. The offsets give all candidate
$n$. Exclude zero starts, then follow the unique native labels,
testing (1) at every vertex through $L+1$ edges or the first
failure. Extra candidates from the enlarged interval cannot
survive unless they describe a walk. No start is counted twice,
since it determines the entire prefix $AB$.

At depths twelve and thirteen direct use of (1) with the least
input of each word gives the simple walks
$10022201120121120011222212001210020$ and
$01100011012011121022020102102012121000$ respectively.

## 4. Changed maps

For each row of the table on the card, solve the two congruences
for every nonzero context, testing all three possible appended
labels. Start with all nonzero contexts and replace the set by
its set of successors until empty. By induction the set after
$s$ steps consists precisely of endpoints of walks of length
$s$. The first empty sets occur at $4,5,7,8$ respectively.
The following words and starting integers attain the maxima.

| $L$ | $(t_1,t_2)$ | Word | $z_0$ |
| --- | --- | --- | ---: |
| 2 | $(1,37)$ | 1001002 | 67053 |
| 3 | $(7,31)$ | 2112122201 | 489241937 |
| 5 | $(1,29)$ | 1120200001120110 | 38855154541773 |
| 5 | $(17,37)$ | 01010011201021000 | 8063110160720 |

Here the check compares each middle state directly with its
representative. The enumeration uses no disjointness assumption
for the changed maps.
