---
name: theory/g2_divergence/L14368_even_counts_and_hankel_rank
desc: |
  For every large positive start of binary height m, the first
  2m rows of the Hankel matrix of 3^(even count) have at least
  floor(4m/15) independent columns. Regular growth gives nearly
  full rank on a square. Convergent starts can have high rank.
tags: []
sources: []
id: L14368
statement: |
  Use binary logs and T(2u)=u, T(2u+1)=3u+2 on integers.
  For integer x put x_i=T^i x, E_i the number
  of even x_j with 0<=j<i, g_i=3^(E_i) and H(h,K)=(g_(r+i))
  for 0<=r<h, 0<=i<K. Take ranks over Q.
  (1) For any integer x, nonnegative integers h,K and real B>=0,
  if 3^K B (|4x+1|+1)<2^h and K 6^K B<|4x+1|, every integer
  vector in the kernel of H(h,K) of sup norm at most B is zero.
  (2) For every sufficiently large positive integer x, with
  m=floor(log x), H(2m,floor(4m/15)) has full column rank.
  So does H(2m,floor(4m/11)) if x_i>=x for 0<=i<=3m.
  (3) Along any family of positive starts with m tending to
  infinity and max_(0<=i<=6m) |log x_i-m-gamma i|=o(m),
  0<=gamma<=log(3/2) allowed to vary with x, for every fixed
  eta>0 eventually H(h,K) has full column rank for all positive
  integers h,K with h+K<=6m, h-m-gamma K>=eta m and
  m+gamma h-K>=eta m. For n=floor(m/(1-gamma)) the square
  H(n,n) has rank n-o(m). [map: shortcut T on integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:35:15Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14368_even_counts_and_hankel_rank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_proof|_proof]]: A divisibility test removes a linear factor from a relation.
Complementary minors bound a shortest relation for arbitrary
starts. Under regular growth, control both ends of the window
and count images of small coefficient vectors.

***

**Every sufficiently large positive starting value rules out short
linear recurrences for the powers of three given by its even counts.
The bound applies even when the orbit descends immediately.**

## Statement

Use binary logarithms and the shortcut map
$T(2u)=u$, $T(2u+1)=3u+2$ on the integers. Starting at $x$, put
$$
 x_i=T^i x,\qquad E_i=\#\{0\le j<i\mid x_j\text{ is even}\},
 \qquad g_i=3^{E_i}.
$$
For nonnegative integers $h,K$ put
$$
 H(h,K)=(g_{r+i})_{0\le r<h,\ 0\le i<K}.
$$
Ranks are over $\mathbb Q$.

**(1) Bounded coefficients.** For any integer $x$ and real $B\ge0$,
suppose
$$
 3^K B(|4x+1|+1)<2^h,\qquad K6^K B<|4x+1|.
$$
Every integer vector in the kernel of $H(h,K)$ of sup norm at most
$B$ is zero. The length $K$ counts all coefficients, including zeros.

**(2) Unrestricted coefficients.** For every sufficiently large
positive $x$, set $m=\lfloor\log x\rfloor$. Then
$H(2m,\lfloor4m/15\rfloor)$ has full column rank.
If $x_i\ge x$ for $0\le i\le3m$, so does
$H(2m,\lfloor4m/11\rfloor)$. Repeated states are allowed.

**(3) Regular growth.** Take any family of positive starts with
$m\to\infty$. Suppose that for some $\gamma$ allowed to vary with
the start,
$$
 0\le\gamma\le\log(3/2),\qquad
 \max_{0\le i\le6m}|\log x_i-m-\gamma i|=o(m).
$$
For every fixed $\eta>0$, eventually $H(h,K)$ has full column
rank simultaneously for all positive integers $h,K$ satisfying
$$
 h+K\le6m,\qquad
 h-m-\gamma K\ge\eta m,\qquad m+\gamma h-K\ge\eta m .
$$
In particular, for $n=\lfloor m/(1-\gamma)\rfloor$ and fixed
$0<\epsilon<1/2$, the first $n-\lceil\epsilon m\rceil$ columns
are eventually independent in the first $n+\lceil\epsilon m\rceil$
rows. The square $H(n,n)$ has rank $n-o(m)$.

## What it says

At each sufficiently late site of any escaping orbit, restart the
even count at zero and use the binary height of that site for $m$.
Part (2) applies since the sites tend to infinity. Part (3) applies
at every late site if $\log x_t/t$ has a positive limit, or if
$\log x_t\sim a\log t$ for some $a>0$. The latter case uses
$\gamma=0$. The same zero rate applies around cycles with growing
minimum $u$ and maximum $u^{1+o(1)}$, if such cycles exist.

## What it does not give

Part (3) does not prove nonsingularity of the square and requires
control of the whole height window. Part (2) gives no rank upper bound on an
escape. For $x=2^m$ with $m\ge1$, the orbit reaches one in $m$
steps but $H(2m,m+1)$ has full column rank. Indeed $g_i=3^i$
through $i=m$ and $g_{m+1}=3^m$. Writing $C_i$ for the columns,
$C_{i+1}-3C_i$ for $0\le i<m$ have their first nonzero entries
in the distinct rows $m-i$. Column $C_0$ starts in row zero.

For the map $T_-$ with odd step $(3x-1)/2$ and the same even
step, $T(-x)=-T_-(x)$. The even counts agree under negation,
so part (1) applies with $|4x-1|$ in place of $|4x+1|$. In that map
$5\cdot2^m$ enters the cycle $5,7,10$ for every $m\ge0$.

## What was on file and what is new

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|L13726]]
studies the series with coefficients $g_i$. If $J_i=i-E_i$ counts
odd departures, then $3^{-J_i}=3^{-i}g_i$. Its Hankel matrices
therefore have the same ranks by row and column scaling.
[[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|L1017]]
bounds the length of a recurrence for this scaled sequence on an
escape exponentially in the order. The finite test in
[[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_index|L14094]]
forces cycle entry from a rule of order $d\ge1$ on terms zero
through $N$ when $N\ge d(d+1)/2$ and $N>\log x+3d$.
Here the excluded order grows linearly in $m$ on $2m$ rows,
including for starts that enter a cycle.

[[theory/models_computation/L10895_finite_binary_recurrence_height/_index|L10895]]
bounds the coefficients of a shortest recurrence for a binary
word by comparing volumes of complementary lattices.
[[theory/models_computation/L10896_paid_low_recurrence_source_bound/_index|L10896]]
uses such a bound in an affine recurrence with binary inputs.
The entries $g_i$ can grow exponentially. The proof here weights
the two sets of columns reciprocally. For (3) it instead uses
both ends of the window and controls successive divisions of a
relation after normalizing its columns.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for Hankel matrices,
linear recurrences, even counts, $3^{E(n)}$, $3^{-J_i}$, shifts
$g_{r+i}$ and the widths $4m/15$ and $4m/11$. The comparison is
with the results above. No outside literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on linear relations along one shortcut orbit. Two Astra
readers separate from the writer and the card's author checked
the argument independently, one reconstructing it and the other
testing the hypotheses, the minor comparison and the division
bounds. The card's author derived all three parts, including the
uniform estimates in (3). No step rests on a report alone.
No independent verification record is filed.

**Dependency roles.** The proof is self-contained. The five
claims above serve only for comparison.

## How to verify

In the [[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_proof|proof]],
check the divisibility and division in Section 1, the direction
of the complementary minor bound in Section 2 and both linear
margins in Section 3. In Sections 4 to 6 check the common terminal
value, the coefficient growth over all divisions and the dimensions
after translating a relation. All numerical inequalities are given
directly.

## Roadmap

To exclude escape by these bounds one would need an independent
reason for dependence among the indicated columns on the same
windows. High rank alone is compatible with convergence.
