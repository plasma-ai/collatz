---
name: theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates
desc: |
  Bounded doubling of the odd counts at even run starts forces a
  linear number of runs on those prefixes at a fixed start. Even
  dates, or centers covering them, have a subset of squared
  logarithmic size giving nearly distinct sums with any prescribed
  small set. The growing doubling bounds count even departures.
tags: []
sources: []
id: L14385
statement: |
  Use binary logs and T(2v)=v, T(2v+1)=3v+2 on positive integers.
  For x,N>=1 integral let H=ceil(log(x+1)), F the set of dates
  0<=p<N with T^p x even, e=|F|, and B the number of maximal runs
  in F. Let C consist of zero and p-|F intersect [0,p)| for each
  start p of such a run. Repeated states are allowed.
  (1) Put m=|C|, K=|C+C|/m, h=max_u |C intersect [u,u+H)|.
  Then N/H <= (m/h)(2K)^(46K^4). For fixed x along any sequence
  N tending to infinity, K is bounded iff liminf B/N>0.
  (2) Let A be a finite integer set covering F within integer
  radius b>=0 and L=log(N/max(H,b)). Uniformly for L sufficiently
  large and every nonempty finite integer set U, D=|U+A|/|U|
  satisfies L << sqrt(D)(1+log|U|/log(2D)) with absolute constant.
  For fixed a>0, 0<epsilon<1, for L sufficiently large in terms
  of a,epsilon, if |U|<=L^a there is a subset V of A with
  |V| >>_(a,epsilon) L^2 and |U+V| >= (1-epsilon)|U||V|.
  (3) Put L_0=log(N/H) and let A be either F or C. As L_0 tends
  to infinity, for fixed c>0 and 0<eta<1, |A+A|<=c|A|^(1+eta)
  implies e >>_(c,eta) L_0^(2/eta). If |A+A|<=L_0|A| then
  log(e+1) >> sqrt(L_0) log L_0. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:39:44Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_proof|_proof]]: Pack translates of a dense cluster to bound a Fourier integral.
Then use two rounded grids to separate pair sums in many bands
and nested intervals to choose a level with few collisions.

***

**A bound on the number of sums of two run starts constrains the
same prefix. No shorter prefix needs to satisfy the bound.**

## Statement

Use binary logarithms and $T(2v)=v$, $T(2v+1)=3v+2$. For positive
integers $x,N$ put
$$
 H=\lceil\log(x+1)\rceil,\qquad
 F=\{0\le p<N\mid T^p x\text{ is even}\},\qquad e=|F|.
$$
Count the $B$ maximal nonempty runs of consecutive dates in $F$,
including one cut short at $N$. Keep the number of preceding odd
departures at each run start, together with zero, in the set
$$
 C=\{0\}\cup\{p-|F\cap[0,p)|\mid p\text{ starts a run}\}.
$$
An initial even run contributes zero again. Thus $B\le |C|\le B+1$.
All sums of sets allow repetitions. States may repeat.

**(1) Runs.** Put $m=|C|$, $K=|C+C|/m$ and
$h=\max_{u\in\mathbb R}|C\cap[u,u+H)|$. Then
$$
                 \frac NH\le\frac mh(2K)^{46K^4}.                \tag{1}
$$
For fixed $x$, along any sequence $N\to\infty$, bounded $K$ is
equivalent to $\liminf B/N>0$ along that sequence.

**(2) Translations.** Let $A$ be any finite set of integers such
that every date in $F$ is within distance $b$ of a member of $A$,
where $b\ge0$ is an integer. Write $L=\log(N/\max(H,b))$.
Uniformly for sufficiently large $L$, for every nonempty finite
$U\subset\mathbb Z$, put $D=|U+A|/|U|$. With an absolute constant,
$$
 L\ll\sqrt D\left(1+\frac{\log|U|}{\log(2D)}\right).               \tag{2}
$$
Fix $a>0$ and $0<\epsilon<1$. For $L$ sufficiently large in
terms of $a,\epsilon$, if $|U|\le L^a$, some $V\subseteq A$ satisfies
$$
 |V|\gg_{a,\epsilon}L^2,\qquad
 |U+V|\ge(1-\epsilon)|U||V|.                                     \tag{3}
$$
In particular $|U+A|\gg_a L^2|U|$ in this size range.
The choice of $V$ may depend on $U$.

**(3) Even departures.** Put $L_0=\log(N/H)$ and take $A=F$ or
$A=C$. As $L_0\to\infty$, for fixed $c>0$ and $0<\eta<1$,
$$
 |A+A|\le c|A|^{1+\eta}\quad\Longrightarrow\quad
 e\gg_{c,\eta}L_0^{2/\eta}.                                      \tag{4}
$$
Also
$$
 |A+A|\le L_0|A|\quad\Longrightarrow\quad
 \log(e+1)\gg\sqrt{L_0}\log L_0.                                  \tag{5}
$$

## What it says

A small doubling ratio for $C$ limits the growth of repeated sums.
Each scale in the odd clock must nevertheless contain a run start.
Their phases give (1). For larger doubling ratios it helps to work
in the original clock. In each of many intervals the proof finds
centers with separated pair sums. Selecting the intervals according
to the distribution of $U$ keeps almost all sums in (3) distinct.
Taking $\eta=1/2$ in (4) gives a fourth power of $L_0$.

## What it does not give

There is no upper bound here on $K$ independent of the prefix.
One long run can contribute many even dates, so (4) and (5) give
no corresponding bound on $B$ in general. The example at the end
of the proof shows that the separation property can hold with
just $O((\log N)^2)$ dates.

## What was on file and what is new

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721(d)(i)]]
uses eventual $K=O(B^\eta)$ and a shorter prefix to obtain a run
count of order at least $(\ln N\ln\ln N)^{1/\eta}$ at a fixed
start under its stated input. Here (1) gives a linear run count
in the bounded case. The stronger powers in (4) concern $e$.
[[theory/g2_divergence/L14004_terminal_even_step_floor/_index|L14004]]
instead requires a terminal approximation.

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]]
gives a squared logarithm covering bound for fixed starts.
The [[theory/g1_tower/L13880_differential_independence_of_dilations/_proof|positive orbit application in L13880]]
separates individual even dates at scale $\sqrt S$ on $[S,101S)$.
Here the separately rounded grids of
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_proof|L13809, Sections 3 to 5]]
are used to separate **pair sums**. This permits unrelated translates
in (2) and (3) without a diameter restriction.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for compressed runs,
run-start sets, polynomial doubling and even dates. The comparison
is with the results above. No outside literature search was made.

## Standing

Recorded at tier 0. The statement and arguments come from working
notes on doubling and the sums of even dates. Two Astra readers,
separate from the writers and this card's author, independently
reconstructed and challenged the arguments. The card's author
derived all parts, including the constants in (1), the grid
estimate and the translation count. No step relies on a report
alone. No independent verification record is filed.

**Dependency roles.** The proof gives the full argument. The
earlier results above are comparisons and sources of methods.

## How to verify

In the [[theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_proof|proof]],
check the lower integral estimate with arbitrary multiplicities
of sums. Check the separate roundings in each transition and the
last digit after clearing powers of two. In the nested partitions
use the original population at each level and average both losses
before selecting a level. No numerical search is required.

## Roadmap

To improve the unrestricted order for $e$, one would need an
additional restriction that rules out large sumsets on sparse
prefixes. The separated pairs used here do not do so.
