---
name: theory/g2_divergence/L14544_maximal_matches_of_two_block_words
desc: |
  Two different maximal intervals cost both match lengths even
  when they overlap. For the blocks 101 and 110, all early equal
  or complementary pairs come from one signed period. Separate
  endpoint tests alone cannot force such a pair.
tags: []
sources: []
id: L14544
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Fix P=3^w>Q=2^k with positive integer w,k, lambda=P/Q,
  beta=log_lambda Q and rho=1+beta.
  (1) Fix A,H>=1 and epsilon>0. For i=1,2 take positive integer widths
  n_i with N=n_1+n_2 tending to infinity, X_i=sum_t b_it lambda^t
  with integer coefficients of total absolute mass <=H supported
  on integers n_i<=t<=AN. Suppose nonzero integers K_i divisible
  by P^n_i satisfy |K_i-C X_i|<=H with the same real C>=1.
  If max_i |K_i|<=P^((1-epsilon)N), eventually K_2 X_1=K_1 X_2.
  (2) Use T(2u)=u,T(2u+1)=3u+2 on positive integers. Read L
  blocks of shortcut parities from x, from a fixed alphabet of
  at least two length-k words with w ones each. Alternatively
  read L digits M_t mod 8 with M_0=x>=8, M_(t+1)=M_t+floor(M_t/8),
  P=9,Q=8, over all eight symbols or restricted to 0 and 1.
  Match length n>=1 at 0<=a<b with E=b+n<=L means equality
  of the two words, also allowing whole-word interchange of
  the two symbols for a binary alphabet. The sign is +1 for
  equality, -1 for interchange. Maximal means unextendible in
  either direction within the word at this lag and sign.
  For two maximal matches on one word, possibly varying with N,
  with different outer intervals [a_i,E_i) and N=n_1+n_2
  tending to infinity, log_lambda x+max E_i>=rho N-o(N).
  For a fixed infinite word from one start, b_i<=B n_i with
  fixed B>beta and n_2>=n_1 tending to infinity, different
  maximal intervals give liminf n_2/n_1>=rho/(B-beta).
  (3) For 0<gamma<2rho-1 and log x=o(n), eventually among
  length-n words at starts 0 through min(floor(gamma n),L-n),
  either no pair matches or some integers a,E,q with
  0<=a<E<=L,q>=1 and allowed sign tau describe all pairs.
  Starts i<j match iff i>=a,j+n<=E and q divides j-i, with
  sign tau^((j-i)/q). This includes fixed infinite paths.
  (4) Without the Subspace Theorem there exists a strictly
  increasing positive integer sequence M from 512 with binary
  e_i=M_i mod 8 and M_i=512(9/8)^i+O((i+2)^c) for some c.
  The defects 8M_(i+1)-9M_i+e_i vanish off a density zero set
  and eventually vanish modulo each fixed modulus. For all a<b,
  n>=1 and f(y)=y or 1-y, matching by f is equivalent both
  to 8^n dividing M_b-f(M_a) and separately to 9^n dividing
  M_(b+n)-f(M_(a+n)). Every such n is O(log(a+2)).
  The recurrence fails infinitely often.
  [map: shortcut T in blocks and M -> M + floor(M/8)]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T05:47:15Z
updated: 2026-12-24T07:24:58Z
---

# theory/g2_divergence/L14544_maximal_matches_of_two_block_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14544_maximal_matches_of_two_block_words/_proof|_proof]]: Multiply a determinant by a box of monomials. The same
exponent dominates in two absolute values on exceptional
subspaces. Subtract the common geometric term to recover
periodic paths. Sparse changes preserve the pair tests.

***

**For the blocks 101 and 110, look at length-$n$ words at
starts $0$ through $36n$ on one infinite path. Eventually all
equal and complementary pairs come from a single interval with
one common period up to interchange, if there are any pairs.**

## Statement

Fix positive integers $w,k$ with $P=3^w>Q=2^k$. Write
$\lambda=P/Q$, $\beta=\log_\lambda Q$ and $\rho=\log_\lambda P$.
Thus $\rho=1+\beta$. Use the finite-place rational Subspace
Theorem in (1) to (3).

**(1) Two terminal congruences.** Fix $A,H\ge1$ and
$\varepsilon>0$. Take positive integer widths $n_1,n_2\ge1$ with $N=n_1+n_2$
tending to infinity. For $i=1,2$ put
$$
 X_i=\sum_{t\in\mathbb Z,\ n_i\le t\le AN} b_{it}\lambda^t,\qquad
 b_{it}\in\mathbb Z,\qquad \sum_t |b_{it}|\le H .
$$
Take nonzero integers $K_i$ divisible by $P^{n_i}$ with
$|K_i-CX_i|\le H$ for one real $C\ge1$. All data except the
fixed parameters may vary. Eventually
$$
 \max_i |K_i|\le P^{(1-\varepsilon)N}
       \quad\Longrightarrow\quad K_2X_1=K_1X_2 .             \tag{1}
$$

**(2) Maximal intervals.** Use $T(2u)=u$, $T(2u+1)=3u+2$
on positive integers. Read $L$ consecutive blocks from the
parities starting at $x$, with a fixed alphabet of at least
two distinct length-$k$ words having $w$ ones each. Time now
counts blocks. Alternatively use $P=9,Q=8$, $M_0=x\ge8$,
$M_{t+1}=M_t+\lfloor M_t/8\rfloor$, and read $M_t\bmod8$
for $0\le t<L$ with the full alphabet or restricted to
$\{0,1\}$. In this model $M_L$ too is an integer.

A match of width $n\ge1$ at $0\le a<b$ compares the words
of length $n$ at $a,b$. Allow equality with sign $+1$ and,
only for an alphabet of size two, interchange of the two
symbols throughout with sign $-1$. Write $p=b-a$ for the
lag, $E=b+n\le L$ for the end and $[a,E)$ for the outer
interval, including any gap. The match is maximal if neither
end can extend by one symbol at this lag and sign inside
the given word. Allow $L=\infty$.

Take two maximal matches with different outer intervals
on the same word. The path and start can vary. As
$N=n_1+n_2\to\infty$,
$$
        \log_\lambda x+\max(E_1,E_2)\ge \rho N-o(N).          \tag{2}
$$
For a fixed infinite path with $b_i\le B n_i$ for a fixed
$B>\beta$ and $n_2\ge n_1\to\infty$, this gives
$\liminf n_2/n_1\ge\rho/(B-\beta)$.

**(3) One period.** Fix $0<\gamma<2\rho-1$ and suppose
$\log x=o(n)$ as $n\to\infty$. Consider starts from zero
through $\min(\lfloor\gamma n\rfloor,L-n)$. Eventually either
no length-$n$ pair matches or there exist $0\le a<E\le L$,
an integer $q\ge1$ and an allowed sign $\tau$ such that
for every two such starts $i<j$,
$$
 \begin{aligned}
 i,j\text{ match}
    &\iff a\le i,\quad j+n\le E,\quad q\mid(j-i),\\
 \text{sign of a match}&=\tau^{(j-i)/q}.
 \end{aligned}                                               \tag{3}
$$
The later starts of matches therefore form one consecutive
run or the empty set.

**(4) Limitation of the pair tests.** There is a strictly
increasing integer sequence from $M_0=512$, with binary
$e_i=M_i\bmod8$ and $M_i=512(9/8)^i+O((i+2)^c)$ for some
constant $c$. The defects $D_i=8M_{i+1}-9M_i+e_i$ are nonzero
infinitely often but on a set of natural density zero.
For every fixed modulus $m$, eventually $m\mid D_i$ at every
date. For $0\le a<b$, $n\ge1$ and $f(y)=y$ or $1-y$,
$$
 \begin{aligned}
 e_{b+t}=f(e_{a+t})\quad(0\le t<n)
 &\iff 8^n\mid M_b-f(M_a)\\
 &\iff 9^n\mid M_{b+n}-f(M_{a+n}).
 \end{aligned}                                               \tag{4}
$$
Every such match has $n=O(\log(a+2))$ uniformly in $b$.
This elementary example concerns individual pairs. It
preserves neither the exact recurrence nor the full
transport identity for matches.

## What it says

For [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the blocks in L9960]]
one can take $\gamma=36$. At $B=18$ the longer match in
(2) eventually exceeds 54 times the shorter on a fixed
infinite path as the shorter width grows. For
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|the seven-step blocks in L9400]]
one can take $\gamma=16$ and the analogous factor at $B=8$
is greater than 19. The leading coefficient of $N$ in (2)
is sharp for varying starts in the binary digit model.

## What it does not give

There is no effective threshold here and no proof that any
pair must occur in (3). The sequence in (4) is not a shortcut
orbit construction. No assertion for weighted sums of many
shifts follows from its pair tests.

## Comparison with earlier results

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623 (a)]]
charges a single repetition for a broader class of block
slopes by an elementary argument.
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
bounds ordinary factor counts at one proportional length and
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
relates low complexity to initial height. Here (2) counts
both widths even with overlap. The box of monomials comes
from u/lyapunov_weaver, rStation paper 173, version 1, §§3–8.
The paper's “Repeated summands, T3” uses a similar enlargement.
The small individual corrections required there are unavailable
when $K_2X_1$ and $K_1X_2$ are comparable.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) derives
the determinant estimate, the common period and the pair
control. The control received a separate paper reading.
No independent verification record or Lean proof is claimed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
supplies finitely many proper rational subspaces in (1).
The library records the statement. Its proof is external.

## How to verify

Check the triangular minor after combining exponent classes,
then the two absolute values used to exclude a rational
relation. Check the terminal state on a finite block path
and the recovery of the left endpoint when the mismatch
is divisible by three. For (4) check both directions of
each residue test across a reset.

## Roadmap

To use (2) for exclusion one would need to force two
different maximal intervals below its height bound on
a single integer path. The pair tests in (4) leave that
step open.
