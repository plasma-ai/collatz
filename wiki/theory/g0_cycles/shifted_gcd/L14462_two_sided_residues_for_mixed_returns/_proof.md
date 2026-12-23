---
name: theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/_proof
desc: |
  Combine residues from both directions and count the
  ternary residues again to bound the logarithmic correction.
  Control the growth between expanding letters from the minimum.
tags: []
sources: []
created: 2026-12-23T04:45:34Z
updated: 2026-12-23T04:45:34Z
---

# theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/_proof

***

We prove [[theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/_index|L14462]]
using the ordinary recurrence, the finite approximation
bound of L376 and the uniform estimate of L2921.

## 1. Two residue lists

On an edge $u\to v$ with letter $t$,
$$
 u=2^{t+5}(8v-1)3^{-t},\qquad
 v=1/8+3^tu2^{-t-8}.
$$
Thus $t=v_2(u)-5$ and the next value is unique. It suffices
to work on a least period, whose coordinates are distinct.

Let $A_r$ be a list of possible residues of $u$ modulo
$2^r$ allowing extra residues. Use the single entry zero
for $r\le16$, including nonpositive subscripts. For $r>16$
retain zero for all $t+5\ge r$ and adjoin
$$
 2^{t+5}(8v-1)3^{-t}\bmod 2^r,\qquad
 11\le t<r-5,\quad v\in A_{r-t-8}.
$$
The coefficient of $v$ has valuation $t+8$, so this
covers all possibilities even for the last few letters.

For residues of $v$ modulo $3^r$, $r\ge1$, begin $B_r$
with $1/8\bmod 3^r$, covering all $t\ge r$. Adjoin
$$
 1/8+3^tu2^{-t-8}\bmod 3^r,\qquad
 11\le t<r,\quad u\in B_{r-t}.
$$
This time the coefficient of $u$ has ternary valuation $t$.
Induction in each direction covers every cyclic coordinate.

Take $a=2^{105}$, $b=3^{70}$ and $P=ab>2^{200}$. Lift each
of the $84549$ entries of $A_{105}$ to $[0,P)$ by requiring
zero modulo $b$, and each of the $45838$ entries of $B_{70}$
by requiring zero modulo $a$. For each first lift $x$ list
the second lifts $y$, also allowing $y+P$, in
$(P-x,P-x+2^{200}]$. Each gives the representative
$x+y-P$ using the selected copy of $y$. This covers the
entire positive range through $2^{200}$ exactly once per
compatible pair.

On each representative recover $t=v_2(u)-5$, rejecting
$t<11$ or a nonintegral successor. Repeat from that successor.
The [finite calculation](evidence/_index.md) gives the
following counts by number of completed returns before
rejection.
$$
\begin{array}{c|rrrrrrr}
 \text{returns}&0&1&2&3&4&5&\ge6\\ \hline
 \text{count}&1&107&2645&19972&34328&3367&0
\end{array}
$$
In particular every cyclic $u$ exceeds $2^{200}$.

## 2. Counting the past

Put $c=119/100$ and $b_r=|B_r|$, counting repetitions.
We have $b_r=1$ for $1\le r\le11$ and
$b_r=b_{r-1}+b_{r-11}$ thereafter. Thus $b_r\le c^r$
since $c^{10}(c-1)>1$. At most $b_r$ coordinates lie in
$(0,3^r]$ by distinctness. Multiplication of the edge
identities gives, with $E=T+8m$,
$$
 0<\Lambda=E\ln2-T\ln3=\sum_i\ln(1+1/(8u_i-1)).
$$
Each summand is below $1/(7u_i)$. Count first up to
$3^{127}>2^{200}$ and then on $(3^{r-1},3^r]$, $r>127$.
The geometric series gives
$$
 \Lambda<\frac{c^{127}}7
 \left(2^{-200}+\frac{c}{3^{127}(1-c/3)}\right)<2^{-169}.
$$
For $\alpha=\log_2 3$ we have $1.58<\alpha<1.585$
by integer powers. Thus $13.5m<T<14m$ from
$0<8m-(\alpha-1)T<2^{-168}$.
For $T<2^{300}$, L376's Lemma PW gives
$\Lambda>\ln2/(57T)>1/(100T)$ since $q_{217}>10^{100}$.
Hence in all cases $T>2^{162}$ and $m>2^{158}$.

## 3. Expanding letters

Write $r=\#\{i:t_i\ge14\}$ and $B$ for their sum.
Then $B\ge T-13m>T/27$.
At a minimum $u_*$ the last logarithmic identity gives
$\Lambda<m/(7u_*)$, so $u_*<T/\Lambda$.
For $t\le13$, $R_t(u)<u$ on positive integers by
$3^{13}/2^{21}+1/8<1$. For $t\ge14$, $t\le\log_2 u-5$,
whence $R_t(u)\le u^\alpha$ by direct substitution.
Starting at the minimum, the successive expanding letters
are at most $\alpha^j\log_2 u_*$ for $0\le j<r$.
If $r\le221$, summing gives $B<2^{148}\log_2 u_*$
by the finite geometric sum at $317/200$.

For $T<2^{300}$ we have $\log_2 u_*<7+2\log_2 T$.
For larger $T$ put $n=2T-E$ and $d=2E-3T$.
Since $3/2<E/T<8/5$, we have $0<d<n/2$.
Then $\Lambda=d\ln(4/3)-n\ln(9/8)$, so L2921 gives
$\Lambda>2^{-18433}T^{-14/3}$ and
$\log_2 u_*<18433+6\log_2 T$.

In each range the stated upper bound for $\log_2 u_*$
times $27\cdot2^{148}$ is below $T$. Check at $2^{162}$
and $2^{300}$ respectively, then use that each bound
divided by $T$ decreases. This contradicts $B>T/27$
and proves $r\ge222$.
