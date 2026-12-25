---
name: theory/g2_divergence/L14531_sparse_terminal_divisibility
desc: |
  At total mass at most sixteen, divisibility by 9^n at the
  last state requires a shift at least n log_(9/8) 8 minus
  a constant. Assuming Evertse's Theorem 2, only o(log X)
  widths up to X work within a fixed distance of that line.
tags: []
sources: []
id: L14531
statement: |
  Fix an integer M_0 >= 8 and iterate M_(i+1) = M_i + floor(M_i/8).
  Put beta = log(8)/log(9/8). For every nonzero integer polynomial
  P(z) = sum_(0<=j<=J) b_j z^j of degree J with sum_j |b_j| <= 16
  and every integer c with |c| <= 16 set B_n = sum_j b_j M_(n+j) - c.
  For all sufficiently large positive integers n, uniformly over P,c,
  B_n != 0 and 9^n dividing B_n implies J >= beta n - O_(M_0)(1).
  Assume Evertse (1984), Theorem 2 (14) with positive constant over Q,
  S = {infinity,2,3}, T = {infinity}, at each arity from 2 to 32.
  Then for each fixed real D the number of positive integers n <= X
  admitting some such P,c with 9^n dividing B_n and J <= beta n + D
  is o(log X) as X tends to infinity. P,c may vary with n.
  [map: M -> M + floor(M/8) on integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T03:30:08Z
updated: 2026-12-24T03:30:36Z
---

# theory/g2_divergence/L14531_sparse_terminal_divisibility

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14531_sparse_terminal_divisibility/_proof|_proof]]: Bound reversed polynomials at the real and 2-adic places.
Compare two widths, preserve a leading term through cancellation,
then apply a fixed-dimensional estimate of Evertse.

***

**For a fixed growing orbit, terminal divisibility alone
forces the last shift far beyond the width of the window.**
Close to the limiting slope, the eligible widths are sparse
under a fixed-dimensional estimate of Evertse.

## Statement

Fix an integer $M_0\ge8$ and iterate
$M_{i+1}=M_i+\lfloor M_i/8\rfloor$. Let $\lambda=9/8$ and
$\beta=\log 8/\log\lambda$. Take any nonzero integer polynomial
$P(z)=\sum_{j=0}^J b_jz^j$ of degree $J$ with $\sum_j|b_j|\le16$
and any integer $c$ with $|c|\le16$. Set
$$
 B_n=\sum_j b_j M_{n+j}-c.
$$
For all sufficiently large positive integers $n$, uniformly in
$P,c$, we have $B_n\ne0$ and
$$
 9^n\mid B_n\quad\Longrightarrow\quad J\ge\beta n-O_{M_0}(1).
$$
Assume in addition the positive-constant form of Evertse's
Theorem 2 specified below. For each fixed real $D$, the number
of positive integers $n\le X$ for which some such $P,c$ satisfy
$$
 9^n\mid B_n,\qquad J\le\beta n+D
$$
is $o(\log X)$ as $X\to\infty$. Both $P$ and $c$ may vary with $n$.

## What it says

Because $\beta>17$, even the last endpoint rules out a search
confined to the first $n$ shifts at large widths. This includes
a putative infinite binary orbit from $M_0\ge2$, since starts
from two through seven have a nonbinary first digit.

## What it does not give

The frequency estimate gives no effective last exception and
does not imply finiteness. It does not cover an unbounded excess
over the line. The same restriction holds on the unrestricted
orbit from eight, so it cannot by itself exclude binary orbits.

## Comparison with earlier results

[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 studies sums of small fixed mass along finite followers]].
Here the start is fixed, only one congruence is imposed and the
shifts can vary with the width.
[[theory/g2_divergence/L14530_sharp_endpoint_moduli/_index|L14530 determines which pairs of moduli force the digit relation]].
That implication alone does not supply a pair on a given orbit.

The comparison uses a search on 2026-12-24 of the ledger, theory,
research and library pages for L9960, $9/8$, binary followers,
terminal congruence and terminal divisibility. It makes no
priority claim.

## Standing

Proved at tier 0 with the frequency clause conditional as stated.
Working notes supplied the comparison of two widths. A second
GPT-6 reader checked compactness, the leading term, the
specialization of the published bound and the interval count.
The reader was separate from the card author and contributed to
the elementary bounds. The card author derived the two estimates
below and checked (13) and (14) against the print on page 228.
No independent verification record is filed.

**Dependency roles.** Only the frequency estimate assumes
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, display (14), with a positive constant]].
It bounds a sum at the real place over $\mathbb Q$ with
$S=\{\infty,2,3\}$ and $T=\{\infty\}$ for each fixed number
of terms from two to thirty-two. The library has checked the
statement, with the positivity convention made explicit.
The published proof remains external.

## How to verify

In the [proof](_proof.md), first check both absolute values
of the reversed polynomial. In the comparison of two widths,
check that removing vanishing subsums preserves the leading
term. The spacing threshold must be independent of the ratio
of endpoints of the interval being counted.

## Roadmap

For [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-block exclusion in L9960]]
one would need a binary-specific reason to force a hit in
the excluded range or sufficiently many near the boundary.
The estimate gives neither.
