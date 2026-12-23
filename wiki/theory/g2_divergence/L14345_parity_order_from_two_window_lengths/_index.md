---
name: theory/g2_divergence/L14345_parity_order_from_two_window_lengths
desc: |
  The counts of complete parity windows of two consecutive lengths
  determine the entire word on a long segment of distinct departures
  from a start of sublinear binary height. The proof allows overlapping
  repetitions and requires no lower bound on growth.
tags: []
sources: []
id: L14345
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Assume the
  finite-place rational Subspace Theorem. Put lambda=log_2 3 and
  rho=1-1/lambda. Along any sequence with N tending to infinity,
  x_i=T^i x_0 pairwise distinct for 0<=i<N and log_2(x_0+1)=o(N),
  write W for the N departure parities in order. For integers
  1<=K<N with liminf K/N>rho/2, eventually W is the unique binary
  word of length N with its multiplicities of all complete contiguous
  factors of lengths K and K+1. Also, any two disjoint intervals in
  W each equal to a strictly earlier translate have combined length
  at most rho N+o(N), with arbitrary overlaps involving the sources.
  The terminal state x_N may repeat. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13796]
created: 2026-12-23T00:45:19Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14345_parity_order_from_two_window_lengths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_proof|_proof]]: Two traversals of the same window counts force a forest of
equalities. Bound the resulting number of repeated starts by
pricing distinct arcs at one height and counting crossings below it.

***

**Two consecutive window lengths suffice to recover the order
of the parity bits, even if the competing word can be any binary
word.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Put
$x_i=T^i x_0$, $\lambda=\log_2 3$ and $\rho=1-1/\lambda$.
For a word $W$ of length $N$ write $C_W(v)$ for the number of
occurrences of $v$ wholly inside $W$, including overlapping ones.

Assume the finite-place rational Subspace Theorem. Consider any
sequence of segments with $N\to\infty$, distinct departures
$x_0,\ldots,x_{N-1}$ and $\log_2(x_0+1)=o(N)$. Take
$W=(x_i\bmod 2)_{0\le i<N}$. There is no condition on $x_N$.

1. Let $1\le K<N$ be integral with $\liminf K/N>\rho/2$.
   Eventually every binary word $W'$ of length $N$ satisfying
   $C_{W'}(v)=C_W(v)$ for all $v$ of lengths $K,K+1$ equals $W$.
2. Suppose $[i_j,i_j+L_j)$ for $j=1,2$ are disjoint intervals
   of positions in $W$. Each agrees letter for letter with an
   interval of the same length starting at $s_j$ with $0\le s_j<i_j$.
   Then $L_1+L_2\le \rho N+o(N)$. The lags may differ and the
   sources may overlap each other or either target.

## What it says

The counts omit the positions. An alternative order forces many
repeated starts at every shorter width. The proof counts independent
equalities even when the two target intervals in this argument
overlap. The disjoint interval estimate is a second consequence of
the same bound on repeated starts.

The starting integer may vary. In particular the conclusion applies
to prefixes of every fixed positive escape, including one with
arbitrarily small average logarithmic growth along a subsequence.

## What it does not give

The threshold is sufficient and ineffective. There is no claim of
optimality, of recovery at equality, or of the same total length
bound for three or more targets. Recovery alone implies neither a
smaller visitor nor a descent.

## What was on file and what is new

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
counts distinct factors with continuation. Its proportional bound
as a fraction of the observation length tends to zero as the
relative width decreases.
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
controls initial height under linear factor counts at all lengths
and bounds the length of a segment from a count at one length.
Here ambiguity imposes a specific family of inequalities across
widths. The proof combines that family with a height profile
truncated by the number of remaining departures.

[[theory/g2_divergence/div/L13872_threefold_residence/_index|L13872]]
counts distinct pieces under confinement and quotes a general
bound on their total length from *Repeated blocks in Matthews–Watts
trajectories*. Its comparison does not give the full hypotheses
of that bound. We make no priority claim for the two-copy estimate.
Even a bound for two disjoint targets alone would leave the
overlapping equalities in the recovery problem to be handled.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research and library were searched for factor counts and
multiplicities, window histograms, interleaved repeats, recovery
of a word, two disjoint copies, earlier translates and distinct
pieces. The comparison is internal to the corpus. No literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI under the stated hypothesis.
The statement and argument come from working proofs on parity
reconstruction and the height profile. Two Astra readers independent
of the writers and the card author checked the arguments separately.
The Astra card author derived the forest, the complete factor count,
the estimate on each connected level and the passage through
disconnected levels. The readings confer no verification tier.

**Dependency roles.**
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
supplies the integral sum lemma at tier 0. Its proof was read and
the lemma is used as stated. It selects one term satisfying both
an age bound and a real size bound. Through that lemma the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used for fixed rational forms at infinity, two and three.
The library records the statement as checked. The other claims
serve for comparison only.

## How to verify

In the [[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_proof|proof]]
check the first altered edge, then the first reentry and the
missing edge of the rotation after contraction. At a connected
level check that each removed low edge is counted once, that its
correction is zero on every traversal and that the selected date
precedes the interior interval. Check the two descents through
each lower band, including the one supplied by the remaining time.

## Roadmap

A contradiction on escape would require a reason that a fixed
positive origin forces ambiguity beyond the stated threshold or
too many repeated starts on the same segments.
