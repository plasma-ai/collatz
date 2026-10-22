---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/unit_term_reach
title: The reach of term-count unit-equation theorems
desc: |
  Which tails a growing-dimension theorem for the merged window equations
  could exclude when it ignores the parity word behind the carry terms.
  Double-base sums give such equations at every height with o(P) terms,
  so direct finiteness with E <= g(P) misses tails satisfying a uniform
  positive even-density condition on long factors. Word-structured
  equations are exactly orbit segments.
tags: []
sources: []
created: 2026-10-21T04:38:00Z
updated: 2026-10-21T04:38:00Z
---

# The reach of term-count unit-equation theorems

***

The merged-chain attempt of
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|the
threading sketch]] stops at gap G_H for want of a finiteness theorem for
[[theory/g1_tower/L914_windowed_chain_finiteness/_index|L914(a)'s window
equations]] whose number of unit terms grows with the source index. This page
tests that missing theorem before anyone builds on it. Its question is which
tails such a theorem could exclude at all, if it uses only the term count,
primitivity, nondegeneracy and the margin of the equations, and not the parity
word that produced their carry terms. The answer is decisive for one face:
tails whose long factors keep a positive density of even steps eventually
lie outside the range `E <= g(P)` of every term-count finiteness statement
defined below. An explicit positive-entropy family of TENDING block words
has this property under any hypothetical positive realization.
On gap-one tails only spans of large mean depth remain in reach.

All arguments here are author-recorded and tier 0, by Plasma AI. Lemma S(a),
Proposition D(a), the qualitative part of Corollary T, Proposition W and
Lemma O are elementary. Lemma S(b), Proposition D(b) and the quantitative
parts of Corollary T consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1), the
effective irrationality measure of log2(3), for their explicit constant]]. No
statement uses H1 or divergence except where a corollary says so. The finite
checks are leg 11 of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/_index|route
evidence]].

## The class of statements tested

Fix `0 < eta < 1`. An **unlinked margin solution** with `E` unit terms is a
tuple `(P, R, m, m', (a_i, b_i)_(i<E))` of integers with `P, R >= 1`, odd
`m, m' >= 1` and `a_i, b_i >= 0`, such that

    2^P m' = 3^R m + sum_(i<E) 2^(a_i) 3^(b_i),                        (U)

the `E + 2` integers `2^P m'`, `-3^R m` and `-2^(a_i) 3^(b_i)` have gcd 1 and
no vanishing proper nonempty subsum, and

    m m'^eta <= 2^((1-eta)P).                                          (M)

Every merged passage of L914(a) satisfying (M) is an unlinked margin
solution: its unit terms are `2^u 3^o(u)` over the even positions `u` of the
window word, and `E` is the window's even count. The converse fails, since in
L914(a) the exponent pairs come from one word. Lemma O below shows what that
extra structure means.

A **term-count statement** at margin `eta` is a statement of the form: for some
nonnegative function `g`, only finitely many unlinked margin solutions at `eta` have
`E <= g(P)`. An effective bound "`P <= f(E)` for every solution" is a statement
of this kind. Evertse's corollary, as used by L914(b), supplies finiteness at
each fixed `E`; the open supplier of the merged-chain attempt is a statement of
this kind with `g` unbounded.

This class permits repeated exponent pairs and imposes no staircase order
on them. Its ceiling is not a theorem about every possible use of unit
equations: an additional arithmetic restriction on the carries, or a separate
argument forcing different passages, is outside the tested direct application.

## Double-base sums at every height

Put `theta = log2(3)`.

**Lemma S (3-smooth numbers on the logarithmic scale).**

- (a) For every `epsilon > 0` there is `x_0(epsilon)` such that every real
  `x >= x_0(epsilon)` has integers `a, b >= 0` with
  `x - epsilon < a + b theta <= x`.
- (b) For every real `x >= 361 theta` one may take `epsilon = 1/Q` with
  `Q = floor((x/(361 theta))^(10/143))`.

*Proof.* Let `Q >= 1` be an integer. By Dirichlet's theorem there are integers
`1 <= q <= Q` and `p` with `|q theta - p| < 1/Q`, and the difference is nonzero
because `2^p != 3^q`. Write `q theta = p + sigma epsilon'` with `sigma = +1` or
`-1` and `0 < epsilon' < 1/Q`. For `j >= 0`, `x - j q theta` and
`x - sigma j epsilon'` differ by the integer `j p`. As `j` increases, the
fractional part of `x - sigma j epsilon'` moves by `epsilon'` in one direction
around the circle, so some `j <= 1/epsilon' + 1` makes it lie in
`[0, epsilon')`. Put `b = j q` and `a = floor(x - b theta)`. Then
`a + b theta` lies in `(x - epsilon', x]`, and `a >= 0` once `b theta <= x`.
For (a), take `Q = ceil(1/epsilon)`: then `q` and `epsilon'` depend only on
`epsilon`, `b <= q(1/epsilon' + 1)` is bounded, and a large `x` suffices. For
(b), L328 gives `|theta - p/q| > 1/(360 q^14.3)`, so
`epsilon' > 1/(360 q^13.3)` and `b <= q(360 q^13.3 + 1) <= 361 q^14.3`. Since
`q <= Q`, the choice of `Q` gives `b theta <= 361 theta Q^14.3 <= x`. ∎

**Proposition D (double-base unit equations).** For an integer `P >= 2` let `R`
be the largest integer with `3^R < 2^P`, put `N_P = 2^P - 3^R`, and let
`E_min(P)` be the least number of terms `2^a 3^b` with sum `N_P`. Then

- (a) `E_min(P)/P -> 0`;
- (b) `E_min(P) <= (143/10 + o(1)) P / log2(P)`;
- (c) every representation of `N_P` by `E` terms is an unlinked margin
  solution of (U) with `m = m' = 1`, at every `0 < eta < 1`; and splitting one
  term produces such solutions with every term count from `E_min(P)` to `N_P`.

*Proof.* (c) The only positive coordinate is `2^P`. A vanishing proper subsum
must contain it, since a nonempty set of negative numbers cannot sum to zero,
and then its complement is a nonempty set of negative coordinates with zero
sum, which is impossible. The gcd is 1 because `gcd(2^P, 3^R) = 1`, and (M)
reads `1 <= 2^((1-eta)P)`. A term `2^a 3^b` with `a >= 1` splits as two copies
of `2^(a-1) 3^b`, and one with `a = 0 < b` as `2 * 3^(b-1) + 3^(b-1)`; each
split adds one term and keeps (U), positivity and the gcd. Repeating until
every term is 1 reaches `N_P` terms.

(a) Run the greedy algorithm: subtract from `N` the largest `t = 2^a 3^b <= N`.
Lemma S(a) gives `log2(t) > log2(N) - epsilon` once `log2(N) >= x_0(epsilon)`,
so the remainder is below `N(1 - 2^(-epsilon)) < epsilon N`, and `log2(N)`
drops by more than `log2(1/epsilon)`. Below `2^x_0(epsilon)` every step at
least halves the remainder, because `t` is at least the largest power of 2 not
exceeding `N`. Hence `E_min(P) <= P/log2(1/epsilon) + x_0(epsilon) + 2`, and
`epsilon` is arbitrary.

(b) While `x = log2(N) >= 361 theta`, Lemma S(b) makes the remainder at most
`N(1 - 2^(-1/Q)) <= N ln(2)/Q`, so `x` drops by more than `log2(Q)`. Put
`y = P/(log2 P)^2`. While `x >= y`, `log2(Q)` is at least
`(10/143) log2(P) - O(log log P)`, so this phase has at most
`(143/10 + o(1)) P/log2(P)` steps. The remaining phase has at most `y + 1`
steps, since each step at least halves the remainder. ∎

The leg 11 evidence runs the greedy algorithm exactly. It finds 19, 34, 58, 108
and 197 terms at `P = 128, 256, 512, 1024, 2048`, against 62, 128, 241, 512 and
1029 nonzero binary digits; these counts are about `1.05 P/log2(P)`, far below the
constant `143/10` that (b) proves. The arguments below use only (a), or (b)
where a rate is stated.

**Corollary T (the term-count ceiling).** Let a term-count statement at margin
`eta` hold with function `g`. Then `g(P) < E_min(P)` for every sufficiently
large `P`. In particular `g(P) = o(P)`, and `g(P) <= (143/10 + o(1)) P/log2(P)`.
Likewise, an effective bound `P <= f(E)` valid for every unlinked margin
solution forces `f(E) >= (10/143 - o(1)) E log2(E)`.

*Proof.* If `g(P) >= E_min(P)` for infinitely many `P`, the minimal
representations of those `N_P` are infinitely many distinct solutions with
`E <= g(P)`. For the effective form, Proposition D(c) gives solutions of
height `P` with every `E_min(P) <= E <= N_P`. Fix `0 < c < 10/143` and
take `P=floor(c E log2 E)`. Proposition D(b) gives `E_min(P)<E` for all
large `E`. The other inequality must also be checked. Put
`delta=P-R theta`, so `0<delta<theta`. L328 and the concavity of
`1-2^(-delta)` on `[0,theta]` give

    N_P=2^P(1-2^(-delta)) > 2^P/(1080 P^(133/10)).

Here `delta>1/(360 R^(133/10))`, `R<P`, and
`1-2^(-delta)>=2delta/(3theta)>delta/3`. Thus `N_P>E` at the chosen
`P`. Splitting now gives exactly `E` terms and `f(E)>=P`. Letting
`c` approach `10/143` proves the stated asymptotic lower bound. ∎

The same holds with any fixed odd banks `m, m'` such that 3 does not divide
`m'`, taking `R=1` and all sufficiently large `P`. The numbers `2^P m' - 3m`
admit the same greedy representations, every common prime factor of the
coordinates would have to be 2 or 3 and neither is possible, and (M) holds for
all large `P`. Restricting to any such fixed pair of banks does not
remove the term-count ceiling.

## Margin certificates and even density

Margin passages are long relative to their source. If `r < r'` are canonical
anchors with exit `e`, (U) at the passage gives `2^P m' > 3^d m = x_e + 1`,
while (M) and `m >= 1` give `m' <= 2^((1-eta)P/eta)`. Hence

    P > eta log2(x_e + 1).                                            (L)

**Proposition W (positive even density is out of reach).** Let a positive
orbit with pairwise distinct values have constants `rho > 0` and `t_0` such
that every factor of its parity word starting at a time `t >= t_0`, of length
`L >= eta log2(x_t + 1)`, contains at least `rho L` even steps. Then every margin
passage at `eta` whose source exit is at least `t_0` has `E >= rho P`. For every
function `g` with `g(P) = o(P)`, in particular for every term-count statement
at `eta`, only finitely many of the orbit's margin passages have `E <= g(P)`.

*Proof.* The factor of length `P` starting at the exit consists of the window
and the `d'` odd steps of the target's run, so its even steps are exactly the
window's `E`. By (L) its length is at least `eta log2(x_e + 1)`, so
`E >= rho P`. Take `P_1` with `g(P) < rho P` for `P >= P_1`. A passage with
source exit at least `t_0` and `E <= g(P)` then has `P < P_1`, hence
`x_e < 2^(P_1/eta)` by (L); on an orbit with distinct values only finitely many
times have such a value, and each source has only finitely many passages with
`P < P_1`. Finitely many sources have exit before `t_0`. For such a source, the
part of the factor from time `t_0` on has length `P - (t_0 - e)`, which is at
least `eta log2(x_(t_0) + 1)` once `P` is large, so
`E >= rho (P - t_0) > g(P)` for all large `P`. Corollary T supplies
`g(P) = o(P)` for every term-count statement. ∎

Thus the direct strategy of producing infinitely many covered margin
passages fails under this hypothesis, although
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|the
long-window margin lemma]] supplies margin passages from every source. The
hypothesis concerns long factors only; the deep runs that TENDING forces are
allowed, provided no single run is comparable to the orbit's bit length.

Here is a literal family realizing the word-side hypotheses, with no
unspecified growth condition. For `s=1,2,...` set

    K_s=15s,  a_s=ceil(sqrt(s)),  d_s=10s+a_s,
    block_s=1^d_s w_s.

The window `w_s` is a concatenation of `3s` five-letter words. Its first
word is `01010`; each remaining word is independently either `01010` or
`10010`. Thus it begins and ends with zero, has `6s` ones and `9s` zeros,
and has no adjacent ones. The block anchors are exactly the pd anchors.
Indeed their score difference is
`3(d_(s+1)-d_s)-2(d_s+K_s)<0`, since `d_(s+1)-d_s<=11`.
Every window anchor has depth one, and its score relative to the exit is
at most 1, below the next block anchor's score. Consequently

    Q_s=3d_(s+1)-2K_s=30+3a_(s+1) -> infinity.

The block scores tend to minus infinity, so all future maxima are attained;
the interior-run pd criterion is still `5a>=Q_s`. These words have H1,
not just a subsequence of large clearances.

Each block multiplies the homogeneous clock by
`3^(16s+a_s)/2^(25s+a_s)>2^(s/3)`, using `3^12>2^19`.
Within a block it can fall by at most `2^(26s)`. Therefore the clock
tends to infinity even between block endpoints, and at positions in block
`s` its logarithm is bounded below by `s^2/6-O(s)`. For any positive real
starting value evolved by these prescribed affine branches,
`log2(x_t+1)=Theta(s^2)`: the lower bound follows from positivity, and
the upper bound from `T_branch(x)+1 <= (3/2)(x+1)`.

Every complete block has even density at least `1/3`, since its length
is at most `26s` and it contains `9s` even steps. A factor of length `L`
beginning in block `s` and ending in block `u` loses at most
`26(s+u)` positions to its two partial boundary blocks. The elapsed
length of the complete blocks implies `u=O(s+sqrt(L)+1)`. For fixed
`eta>0`, the condition `L>=eta log2(x_t+1)` thus makes the lost fraction
tend to zero uniformly as `s` tends to infinity. In particular the
hypothesis of Proposition W holds eventually with `rho=1/4`, for every
hypothetical positive integer realizer.

The family has at least `2^(sum_(s<=N)(3s-1))` different prefixes through
`N` blocks, whose common length is `sum_(s<=N)(25s+a_s)`. Its entropy
along these endpoints is at least `3/25>0`. Its members are also on the
free face under any hypothetical positive realization: the source bank
has logarithm `Theta(s^2)`, while the next interval's demand
`P_s=K_s+d_(s+1)` is `O(s)`. These are structural controls, not asserted
positive divergent orbits.

Positive entropy here first describes the family's prefix count. It
can also be obtained for an individual member's factor language:
choose successive sufficiently long windows to contain every finite
word over the two five-letter choices. Distinct words of `k` choices
give distinct length-`5k` factors, so that member has
`p_w(5k)>=2^k`. A deterministic enumeration suffices; no random
integer-realizer assumption is involved.

These words lie in the door's explicit residual cell, not merely in
`DIV* and H1`. Use `p_w(K)` for the number of distinct factors of length
`K`, and `H*_w` for the positional-height envelope, in the
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|fence's
definitions]]. Every marked run `0 1^d_s 0` occurs exactly once:
the depths `d_s` strictly increase, and window runs have length one.
Write `T_s` for the start of block `s`. Any factor of length
`37s+12` starting in block `s` contains the complete marked run of
block `s+1`. A factor containing one such marked run has a unique
occurrence, since matching it fixes its absolute position.

For `K>=240` take `s=floor(K/40)-2`. Every length-`K` factor starting
before `T_s` contains a marked run and is unique. Since
`s>=K/80` and `T_s>=25s(s-1)/2`,

    p_w(K)>=T_s>=K^2/1024.

At a block start, the multiplier bound gives
`log2 H_w(T_s)>=s(s-1)/6`. For `N` in block `s>=3`,
`N<T_(s+1)<=13s(s+1)`, so `log2 H*_w(N)>=N/156`.
Consequently, for all sufficiently large `K`,

    H*_w(p_w(K))/2^K >= 2^(K^2/159744-K) -> infinity.

Thus every member lies in `C_res`. This uses the fence's definitions
only, not its candidate exclusion theorem. Leg 12 replays finite
prefixes and the marked-run factor test; the infinite claims above
rest on the displayed proofs.

**Proposition G (gap-one spans).** On a run of consecutive gap-one hops, the
passage from `r_j` to `r_(j+h)` has `E = h` and `P = h + sum_(j<i<=j+h) d_i`.
A term-count statement can therefore apply to it only if
`h <= g(P) < E_min(P)`, that is, only if the mean depth over the span exceeds
`(10/143 - o(1)) log2(P) - 1`.

This is immediate from Corollary T. On polynomial tails
`d_i = c i^beta (1 + o(1))`,
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|formula
(S)]] gives margin spans with `h` of order `j` and mean depth of order
`j^beta`, far above `log2(P)`. The double-base family does not block these
certificates. Gap-one tails whose depths grow only logarithmically sit at the
threshold scale, where the outcome depends on constants.

**Heuristic H (a count, not a proof).** For fixed `P`, `R` and multiset of
`E` exponent pairs, (U) fixes `m` modulo `2^P`, and (M) requires
`m <= 2^((1-eta)P)`; at most one such `m` exists, and a residue taken at random
would qualify with probability below `2^(-eta P)`. There are at most
`(C_eta P)^(2E+1)` choices of `R` and the multiset, for a fixed constant
`C_eta`: (M) and positivity bound every coordinate of (U) by `2^(P/eta)`.
The expected number of margin solutions with `E` terms at height `P` is
then at most `(C_eta P)^(2E+1) 2^(-eta P)`,
which is small when `E <= c P/log2(P)` for any fixed `c<eta/2`. Thus the
scale suggested by this model is `g(P)` of order `P/log2(P)`, matching the
ceiling of Corollary T up to constants. Such a statement would reach run-dominated tails
whose margin spans have mean depth above a constant multiple of `log2(P)`,
including the polynomial gap-one faces, and could never reach the faces of
Proposition W. No term-count statement with unbounded `g` is proved.

## Word structure is orbit structure

A statement that excludes the double-base family must use some property of
the exponent pairs that those sums lack. The natural property is the
staircase shape of L914(a): the pairs `(u, o(u))` come from one parity word.
That shape turns the statement into one about the Collatz map itself.

**Lemma O (word-structured solutions are orbit segments).** Let `w` be a
parity word of length `tau` with `O` odd steps, ending with an even step, let
`kappa_w = sum 2^u 3^o(u)` over its even positions, and let `d, d' >= 1` and odd
`m, m' >= 1` satisfy `2^(tau+d') m' = 3^(d+O) m + kappa_w`. Then `w` begins
with an even step, and the orbit of `x = 2^d m - 1` makes `d` odd steps,
follows `w`, and arrives at the canonical anchor `2^(d') m' - 1` of depth `d'`.

*Proof.* If `w` began with an odd step, every even position would satisfy
`u >= 1`, so `kappa_w` would be even while `3^(d+O) m` is odd, and the
identity would fail. Since `m` is odd, `x` has depth exactly `d`, and the run
law gives `d` odd steps to `x_e = 3^d m - 1`. Write `y = x + 1`. By the parity
vector bijection, the integers that follow `w` for `tau` steps form one residue
class modulo `2^tau`, and composing the steps `y -> 3y/2` and `y -> (y + 1)/2`
shows that each of them satisfies `3^O y + kappa_w = 0 (mod 2^tau)`. This
congruence also defines a single class, because 3 is invertible, so the two
classes coincide. The identity puts `y_e = 3^d m` in it, so `x_e` follows `w`
and arrives at `(3^O y_e + kappa_w)/2^tau - 1 = 2^(d') m' - 1`, whose depth is
`d'` because `m'` is odd. Its predecessor is an even step, so it is a
canonical anchor. ∎

Conversely, L914(a) gives the identity for every pair of canonical anchors.
So a finiteness statement about word-structured solutions of (U) with margin
is a statement about which actual orbit segments have a source bank below
their two-adic demand by a fixed relative margin. It is a statement about the
dynamics itself. Merely recording that structure supplies no new
unit-equation finiteness theorem.

**Heuristic H' (where TENDING could enter the margin currency).** Repeat the
count of Heuristic H for word-structured solutions. There are about
`2^(P H(E/P))` windows of length at most `P` with `E` even steps, where `H` is
the binary entropy function, and each fixes the source bank modulo `2^P`. The
expected number of margin solutions at height `P` is then about
`2^((H(E/P) - eta) P)`, which is large whenever `H(E/P) > eta`. So a statement
that uses the word structure but not H1 cannot be expected to exclude the
certificates of a tail of even density `rho` with `H(rho) > eta`: such
certificates look like typical orbit segments. Restricting the windows to
words whose pd intervals all have clearance at least `V` replaces `H(E/P)` by
the grammar entropy `h(V)` of Lemma G, which tends to `3/5`. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|long-window
margin lemma]] supplies margin passages from every source at every
`eta < 1/log2(3)`, and `3/5 < 1/log2(3)`. For `eta` in the band between
`h(V)` and `1/log2(3)`, the count predicts only finitely many margin passages
whose windows are `V`-sustained, while on a TENDING orbit every late source has
such passages. This is a possible supplier suggested by the same uniform
model as the sustained-interval count law. It is not equivalent to that
count law. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/sustained_margin_count|conditional
composition]] derives an explicit logarithmic coefficient from global
finiteness and the long-window clock, but its additive constant is
ineffective and the converse implication is not supplied. It is the
precise place where H1 would
enter: through the grammar entropy, at margins within the narrow band
`3/5 < eta < 1/log2(3)`. It is a heuristic about all positive orbits, not a
proved statement.

## What this decides for the threading sketch

The merged-chain route's missing input was a theorem for L914(a)'s equations
at growing dimension. In its unlinked form, which treats the carry as a sum of
arbitrary `{2,3}`-units, its application to an orbit satisfying Proposition W
has only finitely many covered passages. That includes hypothetical
realizers of the block words above. The intended infinite-family
contradiction is therefore unavailable there. It can reach gap-one tails
only through spans of mean depth above a multiple of
`log2(P)`. A supplier for the positive-density face needs information beyond
this term-count class. It could use the word structure, which by Lemma O
makes it a statement about orbit segments, or work on the seed itself, as the
q-Pade programs do on structured words. By
Heuristic H', the displayed random-residue model suggests using H1
through the entropy of sustained words, at margins
between `3/5` and `1/log2(3)`. The
grouped form of
[[theory/g1_tower/L913_fixed_dimension_carry_compression/_index|L913]] trades
terms for prime-to-6 content instead, and its partition calculation already
shows that grouping consecutive carries keeps the failing content exponent.

The term-count ceiling and orbit-segment identity use no H1. The formal
block family shows that the missed domain includes TENDING words in the
explicit residual cell, without asserting a positive integer realizer.
None of these results is a demand law or excludes an orbit, and they do
not show that the word-structured finiteness statement is false.

## Other couplings screened in the same round

**Two-place collision.** The positional fence fires when two times share a
parity factor of length `K`, so that their values agree modulo `2^K`. Requiring
the shared factor to extend `s` steps backward adds the pin modulo `3^(O_s)`,
where `O_s` counts the odd steps among those `s`. The guaranteed collision
still comes from pigeonhole over the distinct factors of length `s + K`, and
the modulus grows at most to `2^(K + theta s)`, a factor of at most `log2(3)`
in the exponent. On a positive-entropy member whose positional height grows
exponentially in position, the pigeonhole horizon has a height envelope
doubly exponential in `s + K`. An earlier useful collision is not ruled
out, but needs a new argument. On the escape word `d_i = i + 2` the number of distinct factors of
length `K` grows quadratically in `K` while the height grows exponentially in
the position, and collisions inside one run return only the depth bound
`x >= 2^a - 1`. The variant does not change the comparison on these faces. Its
effect on the fence's low-height positive-entropy witnesses was not
examined.

**Ordering least realizers by three-adic residues.** The values at time `p` of
the nonnegative realizers of a prefix `w|p` are `P_p(M + S_p)` for `M` in one
residue class modulo `2^p`. They are congruent modulo `3^(O_p)`, and their
least is `P_p(M_min + S_p)`, an increasing affine function of the least
cylinder representative `M_min`. A lower bound transported across windows in
this currency is therefore a lower bound on `M_min`, whose unboundedness is
the target itself by the
[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|descriptive-axis
wall]]. The three-adic reading supplies no comparison beyond the pin.

**The real shadow.** Read in the reals, the cylinder identity gives
`y_k = xi 3^(O_k)/2^k - theta_k`, with `xi` the orbit's Archimedean shadow
(when its defining series converges) and `theta_k > 0` fixed by the future
word. Integrality and the parity of `y_k` are
then exactly the conditions defining a positive realizer, so this reading adds
no constraint. A fixed-multiplier recurrence does not apply directly:
mixed parity instructions use both `3/2` and `1/2`. No additional
Diophantine constraint is proved by this change of coordinates.
