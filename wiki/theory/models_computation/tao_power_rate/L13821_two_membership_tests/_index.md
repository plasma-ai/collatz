---
name: theory/models_computation/tao_power_rate/L13821_two_membership_tests
desc: |
  Two tests for membership in the same set of word
  numerators have the same asymptotic size. Their
  intersection detects every failure of convergence.
tags: []
sources: []
id: L13821
statement: |
  Take positive integers J tending to infinity with
  J=o(sqrt(s)), N=s+2J and M=2^(s-1-ceil(log_2 s)).
  Start with P_0={0} and form P_(n+1) by adjoining
  2^n+3P_n to P_n. For 0<=j<=J let C_j contain the
  integers K in [1,M] for which 2^N+4^(J-j)3^j K is
  in P_N modulo 2^(N+1). Each size is asymptotic to
  M/sqrt(pi s) uniformly. The fraction of C_J also
  in C_floor(J/4) tends to the sum of 2f(y) over
  positive odd y reaching one, with f from L13786.
  With M replaced by 2^(s+floor(J/4)), the size of C_J
  divided by the new M/sqrt(pi s) tends to the
  complementary mass. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13820]
created: 2026-12-13T03:29:12Z
updated: 2026-12-13T03:37:57Z
---

# theory/models_computation/tao_power_rate/L13821_two_membership_tests

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13821_two_membership_tests/_proof|_proof]]: Cut at an odd state. Separate all candidate cuts
at once by comparing the adjusted counts of paths
that start a power of three apart.

***

**Almost every integer passing the last test also passes
the earlier one if and only if every positive integer
reaches one. Each test alone has a known asymptotic size.**

## Statement

Let $s$ tend to infinity through the positive integers.
Choose positive integers $J=J(s)\to\infty$, $J=o(\sqrt s)$.
Put $N=s+2J$, $a=\lfloor J/4\rfloor$ and
$$
 M=2^{s-1-\lceil\log_2s\rceil},\quad
 M'=2^{s+a},\qquad L(B)=B/\sqrt{\pi s}.
$$
Starting with $\mathcal P_0=\{0\}$, form sets of integers
$$
 \mathcal P_{n+1}=\mathcal P_n\cup(2^n+3\mathcal P_n).
$$
For $0\le j\le J$ put
$$
 C_j(B)=\{1\le K\le B:\ 2^N+4^{J-j}3^jK
                \in\mathcal P_N\bmod 2^{N+1}\}.
$$
Each integer $K$ is counted once. Abbreviate $C_j=C_j(M)$.

Use $T(2x)=x$, $T(2x+1)=3x+2$. Write $\pi_y=2f(y)$
on the positive odd integers, with $f$ the real density
of [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]. These are positive
masses summing to one. Put $v=\sum_{y\ {\rm reaching}\ 1}\pi_y$.
Then
$$
 \begin{aligned}
 \sup_{0\le j\le J}\left||C_j|/L(M)-1\right|&\longrightarrow0,\\
 |C_J\cap C_a|/L(M)&\longrightarrow v,\\
 |C_J(M')|/L(M')&\longrightarrow 1-v.                          \tag{1}
 \end{aligned}
$$
The use of $M'$ only enlarges the interval for $K$.

In fact let $S$ be the next odd state after leaving an
odd input and $H_j(y)$ the number of shortcuts through
$j$ such returns, with $H_0=0$. Write $d_j(y)=2j-H_j(y)$.
For **any** $0\le i\le J$, take $K$ uniform in $C_i$.
The law of the entire set
$$
 \{j:K\in C_j\}
$$
differs in total variation by $o(1)$, uniformly in $i$,
from the law of
$$
           \{0\le j\le J:d_j(y)=d_i(y)\},\qquad y\sim\pi.       \tag{2}
$$
Moreover,
$$
 \frac{|\bigcup_{j=0}^J C_j|}{J L(M)}
  =\sum_y\pi_y\frac{\max_{0\le j\le J}d_j(y)}{J}+o(1).          \tag{3}
$$
The lower limit in (3) is at least
$\log_2(6/5)(1-v)$ and the upper limit is at most $1-v$.

Since $\pi_y>0$ at every positive odd integer, $v=1$ is
equivalent to full convergence. It suffices that the
intersection ratio have limsup equal to one, or that
the enlarged interval ratio or the union ratio in (3)
have liminf equal to zero. These bounds remain open.

## Standing

Proved, tier 0, recorded by Plasma AI. The comparison covers
the ledger, theory, research and library on word numerators,
residue tests and intersections. [[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|L13813]]
counts words for a pattern of leading bits.
[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]] counts distinct numerators
without an arithmetic restriction. Here the same integer
is tested at many multipliers with all representations
counted together.

## How to verify

Check the sign of the rational start and both odd endpoints.
Check the probability of a competing prefix under uniform
distinct numerators. The error in (2) must cover all competing
tests together even as their number grows.

## Roadmap

- [x] Evaluate the separate sizes, overlap and union.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether the overlap has the full asymptotic size.
