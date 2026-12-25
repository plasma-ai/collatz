---
name: theory/g2_divergence/L14530_sharp_endpoint_moduli
desc: |
  For binary digits and total coefficient mass at most sixteen,
  a forward and a backward integer bound decide exactly which
  powers of eight and nine force zero digit differences. At mass
  seventeen even both full powers can fail.
tags: []
sources: []
id: L14530
statement: |
  Let n >= 1, 1 <= m <= 16 and 0 <= p,q <= n be integers.
  Use M_(i+1) = M_i + floor(M_i/8), e_i = M_i mod 8, for integer
  M_0 >= 2. Take a nonempty finite set of distinct nonnegative
  integer shifts j with nonzero integer weights b_j, sum_j |b_j| <= m,
  and e_0,...,e_(n+max j-1) in {0,1}. For integer c between the sum
  of the negative weights and the sum of the positive weights,
  inclusive, set B_t = sum_j b_j M_(j+t) - c and
  d_i = sum_j b_j e_(j+i) - c. Define F_0 = 0 and
  F_(i+1) = floor((9 F_i + m)/8). The implication from 8^p dividing
  B_0 and 9^q dividing B_n to d_i = 0 for every 0 <= i < n holds
  for all such choices if and only if p+q >= n and
  9^(p+q-n) > F_p + min(n-p,max(0,m-8)).
  At m=16, q=n, n>=2, the entrance modulus 16 suffices and 8
  suffices exactly for n<=7. At m=17 the implication fails even
  for p=q=n=2. [map: M -> M + floor(M/8) on integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T03:28:52Z
updated: 2026-12-24T03:30:36Z
---

# theory/g2_divergence/L14530_sharp_endpoint_moduli

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14530_sharp_endpoint_moduli/_proof|_proof]]: Split the weighted sum at the entrance exponent. Two intervals
of reachable integers give both directions. A positive shortcut
orbit witnesses failure at mass seventeen.

[[theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence/_index|evidence/]]: Check all 2224 choices of width, cap and exponents through
width six by counting weighted sums. Read the parity blocks
of the mass seventeen witness directly.

***

**The total mass of the coefficients controls how much
divisibility at the two ends forces every digit difference
to vanish.** The criterion is sharp over finite binary words
with unrestricted starting height.

## Statement

Fix integers $n\ge1$, $1\le m\le16$ and $0\le p,q\le n$.
From an integer $M_0\ge2$ take
$M_{i+1}=M_i+\lfloor M_i/8\rfloor$, $e_i=M_i\bmod8$.
Take a nonempty finite set of nonnegative shifts with nonzero
integer coefficients $b_j$ and $\sum_j|b_j|\le m$. Require binary
digits through index $n+\max j-1$. For any integer $c$ with
$\sum_{b_j<0} b_j\le c\le\sum_{b_j>0} b_j$ put
$$
 B_t=\sum_j b_j M_{j+t}-c,\qquad
 d_i=\sum_j b_j e_{j+i}-c.
$$
Define $F_0=0$, $F_{i+1}=\lfloor(9F_i+m)/8\rfloor$.
The implication
$$
 8^p\mid B_0,\quad 9^q\mid B_n
 \quad\Longrightarrow\quad d_0=\cdots=d_{n-1}=0
$$
holds for every such choice exactly when
$$
 p+q\ge n,\qquad 9^{p+q-n}>F_p+\min(n-p,\max(0,m-8)).
$$
At $m=17$ even $p=q=n=2$ can fail.

## What it says

Take $m=16$, $q=n$ and $n\ge2$. The entrance modulus $8$
suffices exactly for $2\le n\le7$. The modulus $8^2$ works
throughout, and even $16\mid B_0$ suffices. The latter is sharp
among powers of two uniformly over these widths.

## What it does not give

The examples proving necessity allow the starting integer to
vary with the width. The criterion does not produce a pair of
congruences at one fixed start.

## Comparison with earlier results

[[theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof|Section 1 of L14381 gives the spread cutoff of seventeen for an integer cyclic carry]].
The proof here includes the zero-endpoint argument for arbitrary
lists and also determines when partial divisibility forces that
case. [[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 tests a collision modulo the difference of two powers]].
Here the two prime powers divide different state sums.

The comparison uses a search on 2026-12-24 of the ledger, theory,
research and library pages for L9960, $9^k-8^k$, $8^p$ with $9^q$,
shifted sums and endpoint moduli. It makes no priority claim.

## Standing

Proved at tier 0. Working notes supplied the split criterion
and the example at mass seventeen. A second GPT-6 reader
checked the divisibilities, reachable intervals and realization.
The reader was separate from the card author and contributed
the example. The card author derived both directions and the
bound for an entrance modulus of sixteen. The reading was
collaborative. No independent verification record is filed.

**Dependency roles.** The proof derives the carry bound directly
by the extremum argument of L14381. It uses no hypothesis about
the coefficient box or edited words there.

## How to verify

Check integrality in both directions of the [proof](_proof.md),
especially when one part is empty. The [finite checks](evidence/_index.md)
count digit lists by their weighted sums and reproduce the
example at mass seventeen.

## Roadmap

[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_index|L14529 shows why a bound on each coefficient allows nonzero differences]].
At small total mass,
[[theory/g2_divergence/L14531_sparse_terminal_divisibility/_index|L14531 restricts where terminal divisibility can occur]].
A deduction of [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-block exclusion in L9960]]
would still need a reason for suitable congruences at one start.
