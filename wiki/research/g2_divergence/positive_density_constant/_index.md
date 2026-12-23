---
name: research/g2_divergence/positive_density_constant
desc: |
  Attack on the explicit constant of positive-density convergence to 1
  in logarithmic time. Lau's bound D_A = 2^(2^(2^163)) spends two of
  its three exponential levels on a seed search over 3^d0 residue
  classes. The sketch replaces that search with a short seed for the
  target 1, which follows from an averaged coverage bound ACB for the
  bounded-letter backward tree and would leave a double tower near
  2^(2^352). ACB is open; it is weaker than full coverage, which is
  checked for K <= 4.
tags: []
sources: []
created: 2026-11-03T17:44:56Z
updated: 2026-12-22T20:57:32Z
---

# research/g2_divergence/positive_density_constant

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/positive_density_constant/entropy_route/_index|entropy_route/]]: Author-recorded explicit lower density for starts reaching 1: Delta >
2^(-3^327513) with every deadline above (3/log(4/3)) log n, plus
all-scale count with denominator 2^(71 + (21/10) K) < 2^(2^(2^19)) at
Lau's clocks. An entropy floor on a depth-3561250 cylinder replaces
Fourier mixing; a routing theorem from Vandehey's exponential-sum bound
replaces the single-letter seed. Stated in L13547-L13549, each
fresh-context reviewed and graded tier 1 on imports.

[[research/g2_divergence/positive_density_constant/evidence/_index|evidence/]]: Four programs: entry point verifies the backward tree (letters <= 6)
hits every unit class mod 3^K at minimal depths 1, 7, 8, 11 for K = 1..4
plus target-side growth identity; one probe tabulates offset-law Fourier
decay and pointwise minima to level 15; one checks partner cycle and
compares coverage recursion to independent model and dilated intervals;
one finds minimal depth where the tree from 1 alone meets every unit
class for K <= 14.

[[research/g2_divergence/positive_density_constant/loss_ledger|loss_ledger]]: Loss ledger for the explicit density constants of Lau, Shaik and
Mazur. It traces each exponential level to the estimate or
construction that costs it. Lau's D_A = 2^(2^(2^163)): two levels come
from the seed search and the top number from the mixing and histogram
constants. Shaik's c_* comes out near a six-fold tower (derived), and
Mazur's is seven-fold.

[[research/g2_divergence/positive_density_constant/seed_coverage|seed_coverage]]: The hardest link of the explicit-constant sketch: a short seed. For the
target 1 an averaged coverage bound ACB suffices, through L40's binary
subtree and a density bound for Lau's good residues; for every target
the uniform coverage statement UCC does (both proved here). UCC is
checked for K <= 4. Five attempts carry post-mortems; no bound over all
sets holds, since dilated archimedean intervals nearly close under the
recursion. The live link is the endgame decay that ACB needs.

[[research/g2_divergence/positive_density_constant/variable_inversions|variable_inversions]]: A report on the variable-count argument for visits to one.
The finite timed count and the natural density use different last steps.

***

**Target.** Use the ordinary map C (n/2 for even n, 3n + 1 for odd n), natural
logarithms for log and lg for log_2, and a clock c > 3/log(4/3) ≈ 10.428. Find
an explicit δ > 0 and cutoff X0 such that for every X ≥ X0 at least δX starts
n < X satisfy C^k(n) = 1 for some k ≤ c log n. The cutoff-free form of
[[../library/lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's
Corollary 1.2]] is equally good: for every N, at least ⌊N/D⌋ odd n < N reach 1
within ⌊c log n⌋ steps. The aim is fewer exponential levels in D, or in 1/δ and
X0. The minimum is a double tower 2^(2^k) with a moderate explicit k, and the
ideal is a constant and cutoff small enough to write down. Lowering the top
exponent of a triple tower does not count. The fixed-target form, targets t
with 3 ∤ t, is secondary.

**Current status.** [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|L14009]] (tier 0)
gives density above $2^{-25908}$ for visits to one under the starting
deficits, adaptive transfer, binary likelihood and limiting count
assumptions. With a visit pack
of discrepancy at most $13119$ in place of the limiting input, at least
$\lfloor N/2^{26102}\rfloor$ odd starts $x$ in $(N/3,N)$ reach
one within $10.42818\ln x$ ordinary steps and $3.47606\ln x$
Syracuse steps, for every positive integer $N$. The
[[research/g2_divergence/positive_density_constant/variable_inversions|two-test argument]]
gives exponents 42608 and 42802 under its own assumptions. It uses two
tests at each of six receiver precisions and requires the counting
estimates on every extension of any class passing either test.
For timing it uses discrepancy at most $26119$.

At slightly shorter deadlines, [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
(tier 0) gives at least $\lfloor N/2^{2^{32}}\rfloor$ odd starts $x$
in $(N/4,N)$ reaching one in at most $3\log x/\log(4/3)$ ordinary
steps, for every positive integer $N$. It also gives counts for any
odd target prime to three. Its comparison section gives Banthia's
bound and the two ingredients taken from that argument. The averaged
coverage question for the bounded-letter tree below remains open.

Two other claims give constants by the entropy route. Each
is conditional on imported statements and stands at tier 1 for the
implication from them, after a fresh-context review and a separate grade:
[[theory/g2_divergence/L13547_entropy_route_all_scale_count/_index|L13547, an all-scale constant 2^(2^k) with k near 519097 at Lau's clock, against k = 2^163 for Lau's constant]],
and
[[theory/g2_divergence/L13548_entropy_route_density_constant/_index|L13548, a lower density above 2^(−3^327513) at every clock above 3/log(4/3), in the limit]].
Both rest on
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549 (tier 1 for its implication), the modular bridge, which is conditional on Vandehey's exponential-sum bound]].
The [[research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound|all-scale argument]]
uses a total valuation of $240000(2\cdot 3^{327501}+1)$ to reach
$3561250$ ternary digits.
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
(tier 2) keeps Mazur's Section 8 recipe. Lau's Appendix B puts that recipe's
constants below a tower of seven 2s topped by 173. Lau's Corollary 1.2
gives D_A = 2^(2^(2^163)) at the clock 523/50 = 10.46.
Its card records the statement as checked against the print, with the proof not
verified here.
[[../library/shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's
Theorem I.1]] reaches every clock above 3/log(4/3) with one constant c_*, which
the paper never evaluates. Its recipe puts c_* near a tower of six 2s; this is
derived on the [[research/g2_divergence/positive_density_constant/loss_ledger|loss
ledger]], not stated by the paper.
[[research/g2_divergence/positive_density_constant/entropy_route/_index|The
entropy route is the derivation behind L13547 and L13548, author-recorded
and reviewed claim by claim]]. The precision its seed must reach is about 2^22 in place
of d0.

**Where the levels come from.** The
[[research/g2_divergence/positive_density_constant/loss_ledger|loss ledger]]
traces each level to the estimate that costs it, with page references. In Lau's
proof, lg D_A must exceed both 212 + (125/11)·3^d0 and 5 + 2^352 + 5·3^d0, with
d0 = 5·2^160.

- **The outer two levels are the seed search.** The main term is bounded only
  on average over the residues t ≡ 6275 (mod 3^8), so a residue y0 mod 3^d0
  with Z_j0(y0) > 13/15 exists but is never identified. One inverse Syracuse
  step reaches a prescribed class mod 3^d0 only through a letter near
  4·3^d0 (Lemma 7.2), so the seed obeys t1 < 2^(5·3^d0) t.
- **The innermost number d0 ≈ 2^162.3 is not an exponential construction.**
  It is about 465 times the level k_j0 (Lemma 6.4 needs only about 401 times),
  and k_j0 is a power of the mixing and histogram constants.
- **The reachability threshold 2^(2^352) is a separate double tower.** In Lau's
  bound it is dominated by the seed levels, and it becomes the floor of the
  cutoff-free form once they go.

Sharpening the analytic constants moves only the top exponent 163: about
1.1 bits per bit of the mixing coefficient, by the ledger's sensitivity table.
The levels themselves sit in the seed.

## Proof sketch

The sketch keeps Lau's construction and clock and replaces his seed. The main
form of the target needs a seed for the target 1 only. The links and their
standing:

1. **Held from the source (claims checked, proof not verified here).** Lau's
   Proposition 7.1 (p. 22) applies to a target t1 that is odd, at least
   16^16544, not S-periodic, and has Z_j0(t1) > 6/7 + 2^−28. For every
   X ≥ 2^(2^352) t1 it gives more than 2^−207 t1^(−25/11) X sources in
   [X, 32X), within the step bounds of his Section 8, which are proved for Lau's
   seed, one odd step above t (3t1 + 1 = 2^a t).
2. **Held from the source, same standing, with one bound derived here.**
   Proposition 6.7 and Lemma 6.4 (pp. 18–19): Z_j0 depends only on t mod 3^d0,
   and some unit residue y0 mod 3^d0 has Z_j0(y0) > 13/15. With the histogram
   estimate (5.8) they give more (Lemma C of the coverage page): the residues
   with Z_j0 > 6/7 + 2^−28 have density above 2^−131.13 among the unit
   residues mod 3^d0.
3. **Short seed for the target 1: open, the hardest link.** Some odd
   t1 ≥ 2^66176 reaching 1 within O(d0) steps has t1 mod 3^d0 among those
   residues and lg t1 ≤ λ d0, for an explicit λ. Such a t1 is not S-periodic,
   since the only cycle through 1 is {1}. The fixed-target form needs the same
   for every t with 3 ∤ t, with t1 not S-periodic and lg(t1/t) ≤ λ d0.
   [[../library/rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d|An
   rStation web paper claims the every-target form with letters that grow
   with the precision and constants it does not compute]] (claims checked;
   proof not verified). As printed its proof needs a seed far longer than the
   sketch tolerates, and for the constant D the sketch tolerates any length
   up to about d0^2.
4. **Proved here from links 1–3 for the count; the clock is conditional on the
   Section 8 recheck.** Carrying the count back as in Lau's
   Proposition 7.4 gives, for every X ≥ 32·2^(2^352) t1, at least
   2^−212 t1^(−25/11) X odd starts below X reaching t. For t = 1 this is a
   double tower in both forms: δ = 2^−(212 + (25/11) lg t1) and
   X0 = 2^(2^352 + O(d0)), or D = 2^(2^353) in the cutoff-free form. One clause
   stays to recheck against Lau's Section 8: the step count along a seed path of
   length O(d0), which the clock rests on.
5. **Proved here: the seed from coverage.** Link 3 for the target 1 follows
   from the averaged coverage bound ACB(d0, L), with lg t1 < 4.42(L + L')
   where L' is the largest integer with (64/3)^(L') < 3^(d0+L). The proof
   starts the coverage from the binary subtree of
   [[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
   and uses the density bound of link 2. Link 3 for every target follows from
   the stronger uniform statement UCC(d0, L), with lg(t1/t) < 66188 + 5.42 L.
   The [[research/g2_divergence/positive_density_constant/seed_coverage|seed
   and coverage page]] holds both constructions, the statements, their exact
   recursion and the checked cases.

Why the hard link is more tractable than the target: ACB is a finite statement
for each K and L about one explicit affine iterated function system on
1 + 3Z_3. It involves no clocks or analytic constants, and it asks less than
full coverage: the uncovered fraction, averaged over source classes, must fall
to about 3^(−0.773(K+L)), not to 0. Full coverage holds for K ≤ 4 by
exhaustive computation. The growth defect is an exact count of coincidences
under multiplication by 4 and 16, so the question is a correlation bound for a
set recursion that runs over all targets at once. No such bound holds for all
sets: dilated intervals of integers nearly close under the recursion. The sets
the recursion actually produces show little of that structure in the
numerics.
Under ACB with depth L ≈ K log_2 3 + log_2 K, the independent model's depth,
the sketch gives lg(1/δ) ≈ 2^167.0 at Lau's d0.

**What the sketch establishes and owes.** Link 5 and the count in link 4 are
proved from their premises; the clock in link 4 awaits the Section 8 recheck.
The sketch owes link 3 for the target 1 through ACB(d0, L) with depth L linear
in d0 (so lg t1 = O(d0)), and the Section 8 recheck. It also owes the standing
of links 1 and 2, which rest on Lau's paper as read, not on a verified proof;
claiming the result would need that verification. The analytic route alone
cannot meet the target, and the seed route alone stops at a double tower,
because the cutoff 2^(2^352) and d0 both come from the analytic constants. The
ideal goal needs both: a short seed through ACB, plus analytic constants near
their true values. The exploratory probe on the
coverage page puts the true Fourier decay near (1.9/n)^2, against the proved
(2^49/n)^1.7. With both, δ and X0 would be single exponentials in moderate
scales.

**Consequences elsewhere.** Even with a short seed the linear floor begins
near X = 2^(2^352) t. So the
[[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer/_index|literature-transfer
door of L40]], which needs predecessor counts at small scales, gains nothing
until the analytic constants also fall. In the other direction the
predecessor-floor ladder feeds the seed directly: L40's subtree starts the
coverage in link 5, and a sharper rung would relax ACB's threshold from about
3^(−0.773(K+L)) to 3^(−0.359(K+L)), once its count is restricted to odd
predecessors prime to 3 with bounded paths. The fixed-target form follows from
the UCC construction with c(t) = t^(−25/11) times the same double tower.

**Next attacks.** The coverage page lists them with what each would establish.
The live one is the endgame of ACB: the averaged uncovered fraction must fall
by a factor below 3^−0.773 ≈ 0.43 per step. No bound of that kind holds for
all sets, so the attack splits it in two. An inverse step would show that
sets which fail to decorrelate carry dilated-interval structure, a sum-product
statement in Z/3^m. A direct step would show that the recursion's uncovered
sets carry none. The others are larger exhaustive K, to test the linear
depth, and the step counts of the sharper predecessor floors. Four leads on
the same page change what link 3 asks: the claimed route with a growing
alphabet, routes built from two-letter blocks of one common letter sum, an
entropy floor at a far smaller conductor than d0, and coverage from the root
1 alone, which is cheap to enumerate.
