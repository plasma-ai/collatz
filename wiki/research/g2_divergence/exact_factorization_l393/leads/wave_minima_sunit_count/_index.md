---
name: research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count
desc: |
  Tier-0 lead: bounded-depth present-dominated checkpoints admit a
  conditional ESS finite-prime exclusion when infinitely many
  consecutive checkpoint intervals have bounded maximal-odd-run
  count. The exact affine mechanism and first full-orbit probe are
  recorded; bounded depth does not supply the run-count bridge,
  and the desired dyadic-block count additionally lacks an
  aggregation injection. Weaker-but-informative for L528 and the
  count-shape programs; no longer a FLOOR route after L683.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T12:11:54Z
updated: 2026-10-07T20:49:06Z
---

# research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count

[[research/g2_divergence/exact_factorization_l393/leads/_index|..]]

[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence/_index|evidence/]]: Exact integer evidence for the bounded-depth pd-checkpoint S-unit
lead: true D3 on full eventually-periodic orbits, dyadic counts,
affine carry identities and monomials, maximal-run compression,
explicit L582 completions, the classical-anchor four-term
equation and its nondegeneracy subsums, and signed twin controls. Standard
library only; quick and full modes; outputs go to the argv-given
directory, defaulting to a fresh temp directory outside the tree.

***

**Status: open lead, tier 0.**  The mechanism closes conditionally; its
unconditional bridge and its quantitative aggregation do not.  No claim row,
door, wall, or tier move is made here.

## Provenance quarantine

The intake arrived as a claimed journal article, but its venue failed the
integrity check.  The authentic *Uniform Distribution Theory* is published by
the Mathematical Institute of the Slovak Academy of Sciences, carries ISSN
1336-913X / eISSN 2309-5377 and DOI prefix `10.2478/udt`, and listed volume
20 (2025) as its latest volume when the intake was checked.  The intake identifier instead resolved to an unrelated engineering
publisher whose surface exposed no ISSN or editorial board; its issue chronology
and pagination were internally inconsistent and included an off-scope article.
The manuscript itself was not retrievable.  The intake venue and identifier are
therefore quarantined: they are not sources, are not reproduced here, and must
never be cited by a consumer.  Every mathematical statement below is derived
on this page from corpus rows or exact arithmetic.

The nearest legitimate inputs are
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (live ledger:
tier 1), the coefficient-uniform Evertse--Schlickewei--Schmidt count, and the
shelved Bennett 2001 Pillai theorem.  Bennett fixes the parameters of one
two-base equation; it supplies no theorem for a correlated chain with a
changing affine carry.

## Object and direction

The corpus defines no separate “wave minimum.”  Here that phrase means exactly
an L527 **present-dominated checkpoint**.  For `x_t=T^t(n)`, put

\[
d_t=v_2(x_t+1),\qquad
t\text{ pd}\iff 3d_t-2t=\sup_{s\ge t}(3d_s-2s).
\]

If a classical local orbit valley was intended instead, a bridge from L528's
pd subsequence to those valleys is absent and must be proved before this lead
can be read that way.

The implication direction is **weaker-but-informative**.  A closed coupling
would show that the values on a bounded-depth pd subsequence of a divergent
orbit have infinitely many prime divisors.  That does not kill L528's horn.
The old FLOOR payoff is superseded: [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
(tier 0) already proves FLOOR.  Live value remains arithmetic information of
the L528 shape and a possible input to the dyadic count-shape consumers.

## Candidate classical-wave theorem, with the object bridge stated

A fixed-arity theorem does hold for the classical wave-valley object.  Call an
**anchor** a maximal-odd-run start.  Write `x+1=2^d m`, `d>=1`, at one
anchor and let `g>=1` be the even-halving gap to the next anchor `x'`.
Substitution in L379's THEOREM U, or direct iteration, gives

\[
 2^{d+g}x'=3^d x+3^d-2^d. \tag{A}
\]

**Classical anchor-value smooth-hop exclusion (candidate proof).**  For every
fixed finite prime set `S`, a divergent positive shortcut orbit has only
finitely many consecutive maximal-odd-run anchor hops whose two endpoint
anchor values are `S`-smooth.  Consequently every divergent orbit has
infinitely many prime divisors across all of its anchor values.

On a hop with `S`-smooth endpoints put
`A=2^{d+g}x'`, `Q=2^d`, `B=3^d x`, and `P=3^d`.  Equation (A) becomes

\[
 {A\over P}+{Q\over P}-{B\over P}=1. \tag{A1}
\]

These triples lie in a fixed finite-rank group.  They are nondegenerate:
positive-only subsums do not vanish; `A=B` would force `Q=P`; and `Q=B`
would equate an even integer to the odd integer `3^d x`.  L611 leaves finitely
many triples, but the third coordinate `B/P=x` is the source anchor itself.
L29(i)'s divergence dichotomy makes source-anchor occurrences inject into
tuples, so only finitely many such hops occur.  If all anchor values used `S`,
every hop would be counted, contradicting the infinitely many anchors of a
divergent orbit.

More explicitly, if `s=|S|`, the triples are generated by
`(2/3,2/3,1)`, `(2,1,1)`, and `(p,1,1),(1,1,p)` for `p in S`, so their
rank is at most `2s+2`.  For `N` consecutive anchor hops, L611 yields

\[
 N\le\exp(18^9(2s+3)),\qquad
 s\ge(\log N/18^9-3)/2. \tag{A2}
\]

The coordinate `x` makes the occurrence-to-tuple map injective on a divergent
orbit.

There is a fixed-hop extension.  For `W>=1` consecutive anchor hops put
`alpha_0=0`, `alpha_{i+1}=alpha_i+d_i+g_i`, and
`D_i=sum_{j=i}^{W-1}d_j`.  Iterating (A) gives

\[
 2^{\alpha_W}x_W=3^{D_0}x_0+
 \sum_{i<W}\left(2^{\alpha_i}3^{D_i}
 -2^{\alpha_i+d_i}3^{D_{i+1}}\right). \tag{A3}
\]

This `(2W+2)`-term vanishing sum is nondegenerate.  Its initial endpoint
term and the `i=0` positive carry term are the only odd terms; all remaining
terms have pairwise distinct 2-adic valuations in the strict order
`alpha_i+d_i < alpha_{i+1} < alpha_{i+1}+d_{i+1}`.  A zero proper subsum
with one odd term fails by parity; one with neither has a unique least
valuation; one with both would leave a nonempty zero complement with neither.

Move the `i=0` positive carry term `3^{D_0}` to the right and divide by it.
The result is a nondegenerate `(2W+1)`-variable unit equation.  With
`S`-smooth endpoint values its tuple group has rank at most `2W+2s`, so L611
gives at most

\[
 C_W(S)=\exp((6(2W+1))^{3(2W+1)}(2W+2s+1)) \tag{A4}
\]

tuples.  One coordinate is `x_0`; divergence injects occurrences.  Thus, for
every fixed `K`, only finitely many `S`-smooth anchor pairs occur at hop
distance at most `K`.  If `S`-smooth anchors recur infinitely, their
successive anchor-index gaps tend to infinity.  This is still a candidate
proof awaiting non-author audit.  The evidence checks (A3), its valuation
order, and all proper subsums on 984 windows of widths `1,...,4`.

The twin identity is `2^{d+g}x'=3^d x-3^d+2^d`; after normalization,
`B/P+Q/P-A/P=1`.  The signs of the two carry families in (A3) exchange, but
the valuation proof does not, so the one-hop theorem and fixed-hop extension
hold for divergent twin orbits as well.

This theorem closes the interpretation “prime support over **all** classical
wave minima,” without a depth hypothesis.  It does not close the pose's literal
L528 interpretation.  An arbitrary bounded-depth pd subsequence need not
consist of anchors.  Even for anchors, the fixed-hop theorem only forces a
hypothetical finite-support subsequence to have anchor-index gaps tending to
infinity; L528 does not exclude that sparse pattern.  Prime support at selected
checkpoints does not transfer to intervening anchors.  That object/sparse-return
bridge is not a terminological detail but the load-bearing gap.

This is not L580's smooth-support exclusion under a renamed coordinate.  L580
and its `smooth_support_exclusion` lead control prime support of the odd
mantissas `m=(x+1)/2^d`; (A1) controls prime support of the anchor values `x`,
and neither support condition implies the other.  L610 carries the two-run
anchor identity machinery but no anchor-value prime-support consequence was
found in the pre-derivation object-and-technique sweep.

## Exact transfer and the conditional theorem

Let `a<b=a+E` be consecutive selected checkpoints.  If the odd-step positions
relative to `a` are `0 <= s_1 < ... < s_k < E`, direct induction gives

\[
 2^E x_b=3^k x_a+c,\qquad
 c=\sum_{q=1}^k2^{s_q}3^{k-q}. \tag{1}
\]

The `+1` enters at the displayed sign site: every monomial in `c` is one
odd-step deposit of the charter map's additive constant.  For the `3n-1` twin,
with clock `v_2(x-1)`, the same identity has `-c`.

**Conditional ESS return lemma (candidate proof).**  Suppose a divergent
positive orbit has a cofinal selected checkpoint sequence whose values have
prime divisors in one fixed finite set `S`.  If some fixed `M` bounds `k` on
infinitely many consecutive selected intervals with `k>=1`, this is impossible.

Indeed, for one `k<=M` occurring infinitely often write (1) as
`A=B+U_1+...+U_k`, where `A=2^E x_b`, `B=3^k x_a`, and
`U_q=2^{s_q}3^{k-q}`.  Divide by `U_k=2^{s_k}`:

\[
 {A\over U_k}-{B\over U_k}-\sum_{q<k}{U_q\over U_k}=1. \tag{2}
\]

With `H=<S union {2,3}> <= Q^*`, the tuple lies in `H^{k+1}`, of rank at
most `(k+1)(|S|+2)`, and is nondegenerate: a negative-only subsum cannot
vanish, while any zero subsum containing `A/U_k` would equate `A` to a proper
sub-sum of the strictly positive
sum `B+U_1+...+U_k`.  L611 leaves only finitely many tuples.  But
`A/U_k=2^{E-s_k}x_b` is a positive integer at least `x_b`, so the corresponding
endpoint values are bounded, contradicting divergence.  The rank bookkeeping
and the application of L611 remain author-side and warrant adversarial audit.

The proof is twin-stable: on the minus side `B=A+U_1+...+U_k`, and the same
nondegenerate count retains the coordinate `2^{E-s_k}x_b`.  Consequently the
ESS step itself consumes no plus-only force.  Any charter-specific force must
enter the missing bridge below.

The canonical monomials admit a stronger fixed-**run** theorem.  Decompose an
interval's odd steps into `R>=1` maximal runs, starting at `a_i`, of lengths
`r_i`, and put `K_i=sum_{j>i}r_j`.  Grouping each geometric run gives

\[
 2^E x_b-3^k x_a-\sum_{i<R}P_i+\sum_{i<R}N_i=0,\quad
 P_i=2^{a_i}3^{K_i+r_i},\quad N_i=2^{a_i+r_i}3^{K_i}. \tag{3}
\]

This sum is nondegenerate.  If `q=v_2(x_a)`, then `a_0=q`; the source term
and `P_0` are the only valuation-`q` terms and have the same negative sign.
Interior valuations strictly interlace because `a_i+r_i<a_{i+1}`.  The final
term has valuation above `N_{R-1}`, except for a possible tie when the interval
ends inside an odd run; that tie has the same positive sign.  A zero proper
subsum with one initial term fails by parity, one with neither has a unique
least valuation (or only the final same-sign tie), and one with both would
leave a nonempty zero complement with neither.

Normalize (3) by `P_0=2^q3^k`.  There are `2R+1` variables, one coordinate is
the source odd part `x_a/2^{v_2(x_a)}`, and with `S`-smooth endpoints the tuple
group has rank at most `2R+2|S|`.  L611 and divergence therefore give:

**Bounded-run ESS return lemma (candidate proof).**  A cofinal
fixed-prime-support checkpoint sequence can first be thinned so every interval contains an
odd step.  On that thinning it cannot have a fixed bound on the positive
number of maximal odd runs on infinitely many consecutive selected intervals.
The source odd part determines one finite halving descent, so the
normalized tuples inject up to finite occurrence multiplicity.  Thus a
hypothetical finite-support subsequence has a further cofinal thinning whose
between-return run count tends to infinity.  The twin has the same conclusion:
its reversed boundary signs can cancel only at odd part or endpoint `1`, which
a divergent twin orbit never visits.

## Bridge obstruction

The grouped theorem lowers the exact recurrence bridge to

\[
 \exists R_0\quad\text{infinitely many consecutive selected intervals have}
 \quad1\le\text{ odd-run count}\le R_0. \tag{BRR}
\]

The raw odd-step count is not the right invariant.  For
`r>=1`, set `L=ceil(3r/2)` and take the finite parity word
`0^L 1^r 00`.  Its initial zero and first trailing zero are consecutive among
depth-zero pd positions: at an offset `L+s` in the one-run,
`3(r-s)-2(L+s)<=3r-2L<=0`, whereas every intervening leading zero at position
`j>=1` is defeated by `3r-2(L-j)>0`.  The interval has exactly `r` odd steps.

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]]
(tier 0) completes every such word to a convergent positive-integer orbit while
preserving the displayed pd certificates.  Explicitly, its carry is
`c_r=2^L(3^r-2^r)`, and the primitive-root congruence in L582 gives a completion
exponent
`E == L+r+3^{r-1} (mod 2*3^{r-1})`.  The evidence verifies the full eventual
orbit for `1<=r<=10`, not merely the word.  Concatenating the blocks with
`r` tending to infinity gives a 2-adic word whose consecutive depth-zero
word-pd intervals have `k` tending to infinity.  No positive divergent integer
realizer of that infinite word is asserted.

This example does not obstruct the bounded-run theorem: it has one run.
Although the canonical
carry above has `r` positive monomials, it also has the two-term signed form
`2^L3^r-2^{L+r}`.  Raw carry length is therefore not minimal signed S-unit
length.  Equation (3) supplies the lawful run compression, nondegeneracy, and
source odd-part coordinate without any minimal-length claim.

What survives is a run-count obstruction.  Finite words
`000 11 0^{g_1} 11 ... 0^{g_{R-1}} 11 00`, `g_i in {1,2}`, have the same
consecutive depth-zero pd endpoint property and arbitrarily many maximal odd
runs.  The first depth-two run ties the initial zero at score `6-2*3=0`;
positions one and two are defeated by that run, and every intervening zero is
within two steps of the next depth-two run and is defeated by score at least
`2`.  Odd positions are not depth zero, while the first trailing zero is pd on
L582's zero tail.  The endpoints are therefore consecutive depth-zero pd
positions and the interval has exactly `R` runs; L582 completes every finite
member.  Hence bounded endpoint depth and pd status do not supply (BRR) by a
local/finite-word argument.  The exact gap is now the divergence-specific
recurrence law (BRR), or a theorem uniform in unbounded run count; the
fixed-run ESS algebra is closed at candidate level.

The recurrence is avoidable for a one-depth-level-inflated variant of the
conclusion:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pd_predecessor_closure/_index|pd_predecessor_closure]]
closes the checkpoint set under the immediate pd predecessor, making the
bounded-odd-step hypothesis free at the cost of one attached point per
checkpoint — unconditionally at depth 0, and through the conditional lemma
above in general.  (BRR) remains exactly the hypothesis the same-threshold
statement needs.

## Quantitative count probe and its aggregation gap

For `B_j=[2^j,2^{j+1})`, the evidence computes exactly

\[
 N_j(V)=\#\{i:x_{t_i}\in B_j,\ d_{t_i}\le V\}
\]

for `V=0,...,4`, comparing it to the `epsilon=1` specialization `2^j/j^3`.
The full run checks 5,188 `(orbit,V)` selected-interval records (physical
intervals occurring at several cutoffs are counted several times) on eight
long/record trajectories and five Terras-lifted all-odd prefixes.  Its largest
canonical carry has 35 monomials and 13 maximal odd runs; the largest sampled
block count is 15.  These are finite exact data, not an asymptotic theorem.

L611 counts solutions at one fixed arity in one fixed finite-rank group.  The
unconditional block problem has neither: grouped interval arity is unbounded
with the run count, and the
endpoint prime group grows.  Applying coefficient-uniformity one interval word
at a time also leaves an uncontrolled sum over words.  The quantitative bridge
is therefore separate and explicit: inject all counted block events with
uniformly bounded multiplicity into one fixed-rank, fixed-arity unit-equation
family, or prove a sufficiently strong per-block bound on admissible interval
types.  Until that bridge exists, no `2^j/j^{2+epsilon}` estimate follows.

## Five-part instrument record

1. **Would deliver.**  A prime-support exclusion on the L528-horn values and,
   after the separate aggregation bridge, an Abel--Dini-scale per-block count.
2. **Reduction.**  Equation (3), L611, and (BRR) or an unbounded-run
   replacement; the block theorem additionally needs a
   fixed-family aggregation injection.
3. **First increment.**  Prove a plus-specific divergence law forcing bounded
   odd-run count infinitely often, or build an unbounded-run count theorem.
   A pd/finite-word lemma cannot suffice by the L582 many-run family.
4. **Kill tests.**  Twin: the ESS step transports and the 5/17 cycles are
   finite-prime repeating controls, not divergent counterexamples.  Ghost: the
   instrument is undefined because L34 has no integer values or prime support.
   Creature: genuine factorization and orbit values are consumed.  Covariance:
   sign reversal changes `+c` to `-c` but does not break the conditional count.
   Novelty: this is an orbit-checkpoint return problem, not the coset-rung
   minimum of
   [[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/_index|ess_sunit_window_kill]]
   or [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]].
5. **Sign story.**  The `+1` is both inside `v_2(x+1)` and deposited term by
   term in `c`.  The current ESS consequence is nevertheless twin-stable; the
   missing bridge must be where a plus-only orientation is actually consumed.

## Scope

This lead does not consume or support any clause of L393.  Its filing home is
the historical far-band ladder, but L683 has discharged that FLOOR motivation.
It asserts no divergent orbit exists, no bounded-depth subsequence exists, no
minimal S-unit-length lower bound, and no asymptotic count.  It records a
conditional mechanism, a reproducible first probe, and the exact obligations
at which the unconditional route stops.
