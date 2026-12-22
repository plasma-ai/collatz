---
name: theory/g2_divergence/L14020_middle_minimum
desc: |
  The first minimum at the middle of a finite path recovers
  the ordinary minimum law after a periodic subtraction.
  The error tends to zero in total absolute mass.
tags: []
sources: []
id: L14020
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. For
  N>=1 let A_N(y) sum 1/x over starts whose first minimum
  through date 2N occurs at N and equals y. Write nu for
  the law of the all-time minimum in natural density and
  c=ln(4/3)/2. For fair independent bits let S_j be the
  number of ones through j times log2(3), minus j. Let p_N
  be the product of the two probabilities that S_j stays
  strictly positive, respectively strictly negative, for
  1<=j<=N. There are explicit coefficients a_N(y) in
  [0,2^N] of period 6^N and mean p_N such that
  sum_y |A_N(y)-[y>=2^(6N)]a_N(y)/y-c nu(y)| tends to 0.
  Uniformly in integer V>=1 the sum of A_N(y) on 1<y<=V
  is c nu((1,V])+p_N ln V+o(1). For V_N tending to
  infinity, A_N restricted to y<=V_N tends to c nu in
  sum of absolute differences iff ln V_N is
  o(N^(3/2) 2^((1-H_2(log_3 2))N)). The maximum of
  A_N(y) on y>1 tends to c times the largest mass of nu
  there, zero iff every start reaches one.
  Define L_N(y) by minimizing the multiplier 3^k/2^i
  instead, where k counts odd steps before i, retaining
  the same middle site y and weight 1/x. For y>=2^(6N)
  the two tests coincide. For any V_N tending to infinity,
  summing A_N-L_N on 1<y<=V_N gives in the limit c times
  the density entering other cycles. Summing L_N there
  and subtracting p_N ln V_N gives in the limit c times
  the density escaping. The sum of a_N(y)/y on 1<=y<=6^N
  has lower limit zero iff no start escapes.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006]
created: 2026-12-16T17:10:09Z
updated: 2026-12-16T17:24:22Z
---

# theory/g2_divergence/L14020_middle_minimum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14020_middle_minimum/_proof|_proof]]: Cut the path at its first tilted minimum. At large
sites compare the two halves by their parity words.

[[theory/g2_divergence/L14020_middle_minimum/evidence/_index|evidence/]]: Check the finite cut, word counts and the periodic
coefficients by exact arithmetic.

***

**Finite paths can have a temporary minimum at the middle
date. At high sites the reciprocal weight of these paths has
an explicit periodic coefficient.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
For $N\ge1$ let $A_N(y)$ sum $1/x$ over the starts with
$$
 T^N x=y,\qquad
 T^i x>y\quad(0\le i<N),\qquad
 T^i x\ge y\quad(N<i\le 2N).
$$
For fixed $y$ this requires only $x\le 2^Ny$. Write
$f(x)=\min_{i\ge0}T^i x$. The laws of $f$ on uniform
initial intervals tend in total variation to a probability
$\nu$. Put $c=\ln(4/3)/2$, $\theta=\log_2 3$ and
$I=1-H_2(1/\theta)$ with binary entropy $H_2$.

For independent fair bits put $S_j=\theta J_j-j$ with
$J_j$ the number of ones in the first $j$ bits. Write
$$
 p_N=\Pr(S_j<0\text{ for }1\le j\le N)
      \Pr(S_j>0\text{ for }1\le j\le N).
$$
Both probabilities refer to all the displayed dates.
There are [explicit coefficients](_proof.md) $0\le a_N(y)\le2^N$
of period $6^N$ and mean $p_N$ such that
$$
 \sum_{y\ge1}\left|A_N(y)-
 {\bf1}_{y\ge2^{6N}}\frac{a_N(y)}{y}-c\nu(y)\right|
      \longrightarrow0 .                                        \tag{1}
$$
At each fixed $N$ the uncorrected total mass is infinite.
Uniformly for integers $V\ge1$,
$$
 \sum_{1<y\le V} A_N(y)=c\nu((1,V])+p_N\ln V+o(1).              \tag{2}
$$
For $V_N\to\infty$,
$$
 \sum_{y\ge1}|{\bf1}_{y\le V_N} A_N(y)-c\nu(y)|\to0
 \quad\Longleftrightarrow\quad
 \ln V_N=o(N^{3/2}2^{IN}).                                      \tag{3}
$$
The maximum of $A_N(y)$ over $y>1$ tends to $c$ times
the largest mass of $\nu$ there, zero if all those masses
vanish. This limit is zero if and only if every start reaches
one. Equivalently one can test whether the sum in (2) at
$V=N$ has lower limit zero. Its limit is $c$ times the
density of starts missing one, including other cycles.

## Separating cycles from escape

Let $\lambda_i(x)=3^{k_i(x)}/2^i$ where $k_i(x)$ counts
odd departures before date $i$. Let $L_N(y)$ sum $1/x$
over starts with $T^N x=y$ for which $\lambda_i(x)$ is
least at $i=N$ among $0\le i\le2N$. Write $\delta_c$ for
the density entering cycles other than $\{1,2\}$ and
$\delta_e$ for the density escaping to infinity.
For every $V_N\to\infty$,
$$
 \begin{aligned}
  \sum_{1<y\le V_N}(A_N(y)-L_N(y))&\longrightarrow c\delta_c,\\
  \sum_{1<y\le V_N}L_N(y)-p_N\ln V_N&\longrightarrow c\delta_e .
 \end{aligned}
$$
The first sum can also run over all $y>1$. The two tests
agree exactly for $y\ge2^{6N}$, so this sums finitely many
nonzero differences. The separate infinite sums diverge.

There is also a test for escape using just one period of
the coefficients. For an absolute constant $C\ge1$,
$$
 C^{-1}c\delta_e\le
 \liminf_N\sum_{y=1}^{6^N}\frac{a_N(y)}{y}\le
 \limsup_N\sum_{y=1}^{6^N}\frac{a_N(y)}{y}\le c\delta_e.
$$
The lower limit is zero if and only if no orbit escapes.
The mean $p_N$ alone does not give this weighted estimate.

## Scope and standing

The first visit to the set of sites $y$ with $f(y)=y$
already gives the first true minimum. Here the comparison
looks only $N$ steps ahead of the candidate minimum. That
finite test permits later drops. Formula (1) isolates their
high-site contribution. No upper bound ruling out a persistent
minimum above one follows.

Author-recorded at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the limiting law and support of the tilted minimum.
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Sections 1 to 3]]
gives the strict row bound, its limit, the summable
reciprocals of the heads and a uniform bound on the sum
of reciprocals along a segment of distinct states.

For comparison,
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769(a1)]]
bounds the positive factor in $p_N$. The proof here derives
the order of the product directly. The exact $p_N$ in (2)
matters when $\ln V$ is large.
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001]]
already characterizes escape by a suffix with every prefix
multiplier above one. Here both tests use the same finite
dates and the same periodic subtraction.

## How to verify

Check the cut through date $2N$, the comparison of both
halves with their multiplicative gains at large sites, and
the independence of the two residue conditions over a period.
Run the [[theory/g2_divergence/L14020_middle_minimum/evidence/_index|finite checks]].

## Roadmap

- [ ] Bound the maximum over $y>1$ by $o(1)$ on an unbounded
  sequence of middle dates.
