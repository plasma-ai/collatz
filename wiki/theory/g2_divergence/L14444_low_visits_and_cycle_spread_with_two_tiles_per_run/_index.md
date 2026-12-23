---
name: theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run
desc: |
  Bound low visits on distinct shortcut departures partitioned
  into runs of two tiles of lengths three and five, or single
  bits. The exceptional set works at every height. A least
  integer lap of moderate odd spread needs linearly many runs.
tags: []
sources: []
id: L14444
statement: |
  On positive integers put T(2v)=v and T(2v+1)=3v+2.
  Assume the finite-place rational Subspace Theorem as used
  in L13712, proof Lemma 2. There is an absolute ineffective
  constant C with the following property. Let N>=1 and
  x_i=T^i x_0 be distinct for 0<=i<N. Partition the N
  departure parities into K nonempty consecutive runs.
  Each run is a single arbitrary bit or a concatenation in
  any order of copies of two fixed binary words of lengths
  three and five, respectively of weights two and either
  two or three. The pair can vary between runs. There is a
  set E of at most C(K-1) dates i in [0,N) such that for
  every real Y>=1 at most C Y^0.179825 dates i outside E
  in [0,N) have x_i<=Y. No condition on x_N is required.
  For cycles assume also Wu and Wang (2014), Theorem 1. On any
  least lap of a positive integer cycle with q odd sites let S be
  the largest odd site divided by the smallest, s=0.179825,
  nu=4.11631. For every partition above either K >> q or
  S(K+q^(nu s/(1-s))) >> q^(1/s-nu), with absolute constants.
  In particular S=O(q^0.44465) forces K >> q, S=O(sqrt q)
  forces K >> q^0.94465 and K=O(q^0.90250) forces S >> q^0.54214.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13712]
created: 2026-12-23T03:08:44Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/_proof|_proof]]: Bound weighted difference counts at fixed bit length.
Stop using a maximum over suffixes, separate the phases
of one color at a time, then charge all exceptional starts
to disjoint intervals with many cuts. Apply the resulting
estimate to the correction product around an integer lap.

[[theory/g2_divergence/L14444_low_visits_and_cycle_spread_with_two_tiles_per_run/evidence/_index|evidence/]]: Check the residue restrictions, upper masses, three truncated
renewal sums and geometric tails by integer arithmetic.

***

**One set of exceptional dates works for every height threshold.**
Its size is bounded by a constant times the number of cuts
between runs.

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and assume
the finite-place rational Subspace Theorem. Let $N\ge1$ and
$x_i=T^i x_0$, with $x_0,\ldots,x_{N-1}$ distinct. Form the
word of bits $x_i\bmod 2$ for $0\le i<N$.

Partition the word into $K$ nonempty consecutive runs. A run
is a single arbitrary bit or any concatenation of copies of
two fixed tiles. A tile is a binary word, and the two lengths
are three and five. The short tile has two ones and the long
tile has either two or three ones. Either tile may be unused.
The pair may change at each cut between runs.

There is an absolute ineffective constant $C$ such that for
every such segment and partition there is a set
$E\subseteq\{0,\ldots,N-1\}$ with
$$
 |E|\le C(K-1),\qquad
 \#\{0\le i<N:i\notin E,\ x_i\le Y\}\le C Y^{0.179825}
                   \quad\text{for all real }Y\ge1.              \tag{1}
$$
The state $x_N$ may repeat an earlier state.

**Cycle consequence.** Assume in addition Wu and Wang (2014),
Theorem 1. Take one least lap of a positive integer cycle.
Write $q$ for its number of odd sites and $S$ for the ratio
of the largest to the smallest odd site. With $s=0.179825$,
$\nu=4.11631$, any such partition of the lap satisfies
$$
 K\gg q
 \quad\text{or}\quad
 S\big(K+q^{\nu s/(1-s)}\big)\gg q^{1/s-\nu}.                \tag{10}
$$
The constants are absolute and ineffective. The cut of the
lap and the partition can both vary. Thus along growing laps
we have
$$
 \begin{aligned}
 S=O(q^{0.44465}) &\ \Longrightarrow\ K\gg q,\\
 S=O(\sqrt q) &\ \Longrightarrow\ K\gg q^{0.94465},\\
 K=O(q^{0.90250}) &\ \Longrightarrow\ S\gg q^{0.54214}.
 \end{aligned}
$$

## What it says

For $K=1$ the count includes every date. In general the full
count is $O(Y^{0.179825}+K)$. At $Y=N^{5.56}$ this gives
$O(N^{0.999827}+K)$, so sublinear run count forces all but
$o(N)$ departures above that height.

For example, build two words in parallel. Start with the first
pair of blocks below, append the short and long pairs in any
order with any multiplicities, then append the final pair.

| Part | First word | Second word |
| --- | --- | --- |
| Beginning | 1101100 | 0011110 |
| Short tile | 101 | 110 |
| Long tile | 11100 | 10110 |
| End | 0000011 | 0101000 |

If the first word followed by the second is a least integer
lap, it has a partition with $K\le30$. Each interior costs at
most one run and there are 28 other bits. Thus $S\gg q^{0.54214}$
for such laps. A rational periodic word alone does not meet the
integer hypothesis.

## What it does not give

The term involving $K$ can cover the whole segment when $K$
is linear in $N$. A third freely chosen tile within a run is
outside the estimate. Distinctness matters. Starting at one,
the ordinary cycle repeats the two tiles $101$ and $01010$
in alternation. One run then covers arbitrarily many visits
below three. The result alone excludes neither escape nor
another cycle.

## What was on file and what is new

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
counts periodic points with restrictions on spread or odd
gaps. Its proof supplies separation and a way to count two
lists of pieces. Here two weighted recurrences bound equal
differences for tiles of unequal lengths. A cut selected
within each piece controls both the count and the size of
the integer being compared. The resulting estimate needs
no return to the start.

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
and [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
give occupation bounds for general distinct segments. Here
the smaller exponent outside $E$ uses the restrictions on the
parity word.

[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_index|L14358]]
counts long odd gaps and crossings at bounded spread. Here the
restriction concerns runs of tiles and permits growing spread.
[[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_index|L14154]]
requires both block denominators to have the same sign.
For our tiles $2^3-3^2<0$ and $2^5-3^j>0$ for $j=2,3$.

**The search behind "new".** On 2026-12-23 the comparison
covered the claim ledger and related separation, occupation,
block and crossing results for three-bit and five-bit tiles,
two tiles per run, spread and the exponent $0.17982$.
There was no outside literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. Working arguments on
counts for two tiles gave the weighted estimate and its
extension to distinct segments. Two Astra readers independent
of the writers and the card author checked the modular
restrictions, the numerical sums, the stopping rule and the
common exceptional set. Separate Astra readings also checked
(10) and its numerical exponents. The card author derived the
[proof](_proof.md) from the separation input and recomputed
the sums with upward rounding. No formal proof or independent
tier review is filed.

**Dependency roles.** The dyadic version of
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712, proof Lemma 2]]
at tier 0 separates differences supported on a fixed number of
pieces. Its proof uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three, recorded as claims checked. The
separation lemma is used as stated. The finite estimate uses
no lower bound on a cycle's logarithmic deficit. For (10)
and its consequences only,
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang (2014), Theorem 1]]
gives that lower bound with coefficients $(0,N,-q)$ and
$\epsilon=0.0000049$. The read status is claims checked.
The proofs of the two published theorems are taken as inputs.

## How to verify

Run the [integer checks](evidence/_index.md) for the
orientation restrictions, both choices of tile masses and
the tails of the three sums. In the proof, keep the diagonal
term intact when restricting common prefixes. Check that
each projection leaves only one color free and that the
witness intervals are chosen before fixing $Y$. For (10),
sum over odd sites beginning at the odd minimum and bound
each exception separately.

## Roadmap

To rule out a family of cycles with few runs using (10),
one would need an incompatible upper bound for their odd
spread.
