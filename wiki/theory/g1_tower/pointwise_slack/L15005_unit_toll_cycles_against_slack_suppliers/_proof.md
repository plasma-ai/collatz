---
name: theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_proof
desc: |
  Repeat a cycle from its own bank. A unit toll pays nothing, so
  the segment inequality fails linearly. The pointwise slack bound
  caps the mean clock, which the product identity forces above
  d log2 3.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_proof

***

This proves [the statement](_index.md). It uses the mean-clock
clause of
[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|L8489]],
and it applies the statements of the open
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]]
and
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
to repeated cycles in order to contradict them, with
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]
supplying the cycles in the last step. All logarithms are base two.

## 1. Repeating a cycle

Let a cycle have edges $2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$ for
$0\le i<t$, with $m_t=m_0$, positive integer banks and tolls prime
to six. Put $N_0=\sum_iK_i$ and $P=\prod_iC_i$. For $r\ge1$ the
$r$-fold repetition from $M=m_0$ is the path of $n=rt$ edges whose
$j$-th edge is edge $j\bmod t$ of the cycle. Its banks are
$m_{j\bmod t}$, so $m_n=m_0$, and its totals are
$N=\sum_{j<n}K_{j\bmod t}=rN_0$ and $\sum_{j<n}\log C_{j\bmod t}=r\log P$.
Every clock, toll and bank of the repetition is one of the cycle's,
so each pointwise hypothesis on edges that the cycle meets, the
repetition meets too.

For a unit-toll cycle $D_i=d$ and $C_i=1$ for all $i$, so $P=1$.
The toll $1$ is prime to six and $\log1=0\le951K_i/1000$.

## 2. Part (a) for L8843

L8843 reads: there exist integers $k_0\ge2$ and a real $B_0\ge0$
such that every finite positive integer path $m_0=M$,
$2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$, "with M, all banks and tolls prime
to six, D_i,K_i>=k0 and log2 C_i<=951K_i/1000", satisfies
$$
 N-\log M-\sum_i\log C_i\le\tfrac1{100}(N+\log m_n)+\tfrac1{50}N+B_0 .
$$
Fix $k_0\ge2$ and $B_0\ge0$, and take a unit-toll cycle with
$d\ge k_0$ and all $K_i\ge k_0$. Its $r$-fold repetition from
$M=m_0$ meets every hypothesis: the banks and tolls are prime to
six, $D_i=d\ge k_0$, $K_i\ge k_0$, and the floor holds by Section 1.
With $m_n=m_0$ and $P=1$, the left side minus the right side is
$$
 rN_0-\log m_0-\tfrac1{100}(rN_0+\log m_0)-\tfrac1{50}rN_0-B_0
 =\tfrac{97}{100}rN_0-\tfrac{101}{100}\log m_0-B_0 .
$$
Since $N_0\ge t\ge1$, this is positive once
$r>(101\log m_0/100+B_0)\cdot100/(97N_0)$. So the inequality fails
at $(k_0,B_0)$. As $B_0$ was arbitrary, it fails at cutoff $k_0$.

## 3. Part (a) for L8833

L8833 reads: there exist an integer $h\ge2$ and a finite
$A_h\ge0$ such that for each positive integer $M$ prime to six and
each real $c\ge0$ there is a finite $B_{M,c}$ such that every
finite path of positive integer banks and tolls prime to six with
$m_0=M$, integer clocks $D_i,K_i\ge h$, $\log C_i\le951K_i/1000$
and
$$
 \log m_j-\log M\le(\log3-1)\sum_{i<j}K_i+c\qquad\text{for all }j
$$
obeys
$$
 N-\log M-\sum_i\log C_i-\tfrac1{100}\log(2^Nm_n)
 \le A_h\sum_i\bigl(1+\log(K_i+1)\bigr)+B_{M,c}.
$$
Fix $h\ge2$ and $A_h\ge0$. Put
$g(x)=\tfrac{99}{100}x-A_h(1+\log(x+1))$ for $x\ge0$. The function
$g$ is convex, because $-\log(x+1)$ is convex, and $g(x)\to\infty$.
So the set $\{x\ge0:g(x)\le0\}$ is a bounded interval; choose a real
$X$ with $g(x)>0$ for every $x\ge X$.

Take a unit-toll cycle with all $K_i\ge h$ and depth
$d\ge\max(h,\,X/\log3)$, which the hypothesis provides. Put
$M=m_0$ and $c=\max_{0\le j<t}(\log m_j-\log m_0)$; then $c\ge0$,
the term $j=0$ being zero. Every repetition meets the hypotheses:
banks and tolls are prime to six, $D_i=d\ge h$, $K_i\ge h$, the
floor holds by Section 1, and for each $j$
$$
 \log m_{j\bmod t}-\log M\le c\le(\log3-1)\sum_{i<j}K_i+c,
$$
since $\log3>1$ and the clock sum is nonnegative. The constant
$B_{M,c}$ is therefore one finite number for all $r$. With
$N=rN_0$, $m_n=m_0$, $P=1$ and entropy $rE_0$ where
$E_0=\sum_{i<t}(1+\log(K_i+1))$, the bound reads
$$
 \tfrac{99}{100}rN_0-\tfrac{101}{100}\log m_0\le A_h rE_0+B_{M,c}.
$$
Divide by $r$ and let $r\to\infty$: $\tfrac{99}{100}N_0\le A_hE_0$.
By concavity of $\log(x+1)$ (Jensen's inequality),
$E_0\le t\bigl(1+\log(\kappa+1)\bigr)$ with $\kappa=N_0/t$. Dividing
by $t$ gives $g(\kappa)\le0$.

L8489 states, for $(q,s)=(3,1)$, that positive integer cycles
$2^{K_i}m_{i+1}=3^dm_i+1$ with $K_i\ge1$ and $m_t=m_0$ satisfy
"For s=1, N/t>d log2 q". The cycle has these hypotheses, so
$\kappa>d\log3\ge X$ and $g(\kappa)>0$, a contradiction. Hence no
finite $A_h$ works at $h$.

## 4. The conclusion from L10771

L10771 says: for every integer $h\ge1$ and every integer $D\ge1$
there are $d\ge D$, $t\ge1$, positive integers $m_i$ prime to six
and integers $K_i\ge h$ with $2^{K_i}m_{i+1\bmod t}=3^dm_i+1$.
These are unit-toll cycles. If L8843 held with some $k_0\ge2$,
L10771 at $h=D=k_0$ would give a cycle that Section 2 shows
violates it. If L8833 held with some $h\ge2$ and $A_h$, L10771 at
this $h$ and every $D$ would give cycles with all $K_i\ge h$ at
arbitrarily large depth, which Section 3 shows is impossible. So
neither supplier holds together with L10771.

## 5. Part (b)

The seven edges and the rule $m_{i+1}=\lceil3^{D_i}m_i/2^{K_i}\rceil$
give, by exact integer computation in the
[evidence](evidence/_index.md), banks
$$
 1,\ b_1,\ 1703,\ b_3,\ b_4,\ b_5,\ 53,\ 1
$$
with $b_1,b_3,b_4,b_5$ of 117, 36, 115 and 59 bits. Since
$3^{D_i}m_i$ is odd it is not a multiple of $2^{K_i}$, so
$0<C_i<2^{K_i}$. The computation checks that every bank and toll is
prime to six, that $C_i^{1000}\le2^{951K_i}$ for each $i$, that
$N=1539$ and $\sum D_i=971$, and that
$$
 2^{97N-3690}<P^{100}<2^{97N-3680},
$$
which is $36.8<\tfrac{97}{100}N-\log P<36.9$. The floor alone gives
$\log P\le\tfrac{951}{1000}N$, hence a margin of at least
$\tfrac{19}{1000}N=29.241$, so the sign of the margin does not
depend on the last computation.

Now fix $k_0\le99$ and $B_0\ge0$. Every $D_i\ge99\ge k_0$ and
every $K_i\ge183\ge k_0$, so the $r$-fold repetition from $M=1$ is
a path of L8843's class by Section 1, with $m_n=1$. The left side
of L8843 minus its right side is
$$
 r\bigl(\tfrac{97}{100}N-\log P\bigr)-B_0>36.8r-B_0,
$$
which is positive for $r>B_0/36.8$. So L8843 fails at every
cutoff $k_0\le99$, and any pair $(k_0,B_0)$ for which it holds has
$k_0\ge100$.
