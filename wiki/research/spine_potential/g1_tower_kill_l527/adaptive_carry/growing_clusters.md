---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters
desc: |
  Whole-H1 sketch using fixed-term concentration and growing carry images.
  The index supplier is proved; the arithmetic norm or admissible-root
  supplier remains open. Exact failures and concrete replacement tests.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-25T01:19:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters

***

The target is the whole
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 tending-depth exclusion]]:
no divergent positive-integer shortcut-T orbit has its checkpoint depths
`v2(x_t+1)` tending to infinity along **present-dominated** times. Write
`B_t=3v2(x_t+1)-2t`; pd means that B_t attains the future maximum. H1 is the
eventual-always tending condition, not mere unboundedness. The
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 integer-slice reduction]]
also makes H1 alone imply divergence. This page gives an argument with its
remaining gap exposed, not a proof of L527. All new claims below are tier 0.
For that integer-slice implication, a nondivergent positive-integer orbit
visits a finite set infinitely often, hence repeats a state and is eventually
periodic. Its depths are then bounded, contrary to H1 and pd recurrence.

## The fixed integer and the exact rows

At an anchor c, a maximal odd run starts with
`x_c+1=2^d m`, where m is a positive odd integer. Its even exit is e=c+d.
For consecutive anchors,

```
2^(g+d')m'=3^d m+2^g-1.
```

For a selected stretch u from an exit to a later anchor, with length G,
o odd letters and ordinary affine carry C_u, the row is

```
2^(G+d')m'=3^(d+o)m+A_u,  A_u=2^G-3^o+C_u > 0 odd.
```

Composition retains every additive term:

```
2^K m_k=3^D m_0+sum_(l<k)3^alpha_l 2^beta_l A_l,
beta_0=0<...<beta_(k-1)<K.
```

Every bank is an affine function of the same initial bank M. A positive
integer realizing the whole tape supplies this single M. Arbitrarily long
finite tapes, rational realizers and compatible 2-adic lifts do not supply
the positive-integer hypothesis. Where an argument also excludes a rational
realizer after clearing one fixed denominator, that stronger scope does not
make the fixed-integer step disappear.

## End-to-end sketch and standings

| Link | Standing | Exact contribution or gap |
| --- | --- | --- |
| 1. H1 yields recurrent pd anchors and tending exit clearance. | Inherited, at L577/L601's recorded standing. | L577 gives attained maxima and exact anchor-clearance quantifiers. |
| 2. Deep pd runs occupy more than two fifths of elapsed time at successive pd exits. | Proved, L1453. | This endpoint restriction is necessary. |
| 3. Every fixed number of selected runs occupies at most `(log_3(3/2)+o(1))t` of elapsed time. | Proved on a published fixed-term input, L1452. | All coefficient tolls are charged. Geometrically concentrated H1 shapes are excluded. |
| 4. All-prefix pairwise carry annihilators have bounded index in the corresponding congruence lattice once rank two is reached. | Proved, L1455. | Rank one cannot support an actual integer H1 orbit. No all-run depth hypothesis is used. |
| 5. On every residual H1 tape, the actual image supplies cofinal valid certificate bounds tending to infinity. | **Open: arithmetic norm or admissible-root input unknown.** | Rank and index do not control a second short direction or remove an integer zero. |
| 6. Such bounds contradict the same fixed positive integer M. | Proved conditionally, L1451. | A nonzero integer multiple of the certificate modulus cannot be arbitrarily small. |

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies Link 1's
anchor-clearance theorem]].
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451 supplies Link 6's
finite certificate interface and its root condition]]. The independent new
input to Link 4 is the bounded-index construction, not a restatement of the
full congruence lattice.

The **complete** pair-or-root-checked version of Link 5 is equivalent to
L527 after the rank-one reduction. Its tool is reduction of the explicitly
generated affine carry image with an admissible-root check. It is not known
to be strictly weaker, and no such weakening has independent confirmation.
The pair-only version is exactly irrationality of the 2-adic bank seed for
this image; it may be stronger than positive-integer exclusion. A sufficient
alternative is the actual-chain linear-loss estimate U below. Its converse
from L527 is unresolved; neither equivalence nor a strictly weaker keystone
has been confirmed.

## Concentrated runs and diffuse residuals

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 proves the
fixed-term budget and concentration theorem]] using Evertse's published
Theorem 2, with `S={infinity,2,3}` and `T={2}`. Its exact inequality is

```
K <= log2 m_0+sum_l log2 A_l
     +epsilon log2(2^K m_k)+c(k,epsilon).
```

Both the bank and every toll A_l may contain primes outside {2,3}. Dropping
the toll factors is invalid. The source supplies a constant for fixed k;
it supplies no linear bound as k grows.

If selected depths grow at least geometrically with factor r>1, and the
stretch before the next selected depth d' has length at most gamma*d', with
`gamma<1/log2(3/2)`, L1452 excludes one positive integer realizing the word.
It allows arbitrary irregular or shallow fill between the selected anchors.
In particular, H1 with eventual geometric growth of successive pd-anchor
depths is excluded, since their clearances give gamma=3/2 and
`(3/2)log2(3/2)<1`.

This criterion calibrates the relevant designed schedules without claiming
that all H1 tapes resemble them. The w_R family has depth ratio 6/5 and
stretch length `ceil(3d/10)`, so gamma=1/2 works eventually. For the
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|literal w* cascade
geometry]], the designated depths are `L_i=2^(i+4)` and the preceding stretch
has length `(3L_i-U_i)/2+1<=3L_i/2`, with terminal headroom U_i>=2. Thus
r=2 and gamma=3/2 apply. The geometric criterion uses this elementary
geometry and does not import that card's separate irrationality mechanism.
Mixtures of shallow blocks of bounded length also qualify whenever their
total stretch remains under the stated threshold. These are specified-family
exclusions, not an all-H1 coverage theorem.

[[theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_index|L1454
identifies a diffuse residual class]]: all words `1^d_0 0 1^d_1 0 ...` with
nondecreasing unbounded depths and bounded increments. They are positional
H1 with multiplier tending to infinity, yet every fixed-size moving score
Phi stays bounded even with arbitrary skips. The initial bank's formal height
eventually dominates every fixed-size score. These words are not exhibited
integer orbits. In particular, qualitative finiteness of the fixed-k scores
does not prove they satisfy the particular constants valid on an integer
orbit. The missing arithmetic is exactly where a successful repair must act.

## A surviving variable-term implication

[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 proves that a linear
actual-chain error would close the whole target]]. If, only on actual
positive-integer stretch chains,

```
c(k,epsilon)<=A(epsilon)k+B(epsilon),
```

then select all runs deeper than a fixed large threshold and end at pd exits.
The depth mass exceeds two fifths of elapsed time, while the number of
selected runs is at most elapsed time divided by the threshold. The strict
gap `2/5>log_3(3/2)` absorbs the per-run error and gives a contradiction for
one fixed initial bank. This is a proved implication with an unproved premise. The converse would
need to extract one fixed positive-integer H1 orbit from unbounded normalized
losses on finite actual chains at a fixed epsilon; that extraction is unknown.

The premise cannot be obtained merely from positivity and absence of vanishing
subsums. [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457
constructs positive smooth sums]] totaling 2^N with only o(N) summands. They
force a superlinear error relative to their term count in the unrestricted
domain. They need not satisfy the actual clock identity
`K_l-D_l=d_(l+1)-d_l+G_l-o_l`, the positive word-derived toll, or on the g=1
face `D_(l+1)=K_l-1`. Those joint identities remain a possible source of a
restricted estimate.

## What saturation now supplies

[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 proves bounded
index for the growing image]] generated by the simple pairwise annihilators
`A_0*3^(d_j-1)m_j-A_j*3^(d_0-1)M`. Their exact dyadic denominators grow
strictly; the odd gcd of their slope numerators and their vertical gcd each
descend by divisibility. Once rank two is reached, the resulting index is
bounded by a fixed finite-prefix constant. On a constant-gap linear ramp
the exact index is `(2^g-1)3^h(3^h-2^h)` after the stronger ramp normalization.

This settles an image-index supplier for growing sets of rows, not an
independent second-minimum estimate. With all prefix rows available, optimal
pair bounds grow iff the tape's 2-adic bank seed is irrational. A rational
seed that is not a positive integer can instead be excluded by the valid
single direction whose root is that rational. A positive-integer seed keeps
every valid bound below itself. The construction thus exposes the arithmetic
issue precisely without resolving it through index algebra.

Two exact controls prevent stronger inferences. The actual orbit through x=7
has initial bank 1, rank two, index 9 and a covolume tending to zero; its
optimal pair bound remains 1 because a direction vanishes at bank 1. Also
the index-nine sublattice `3L_s` for seed 1/3 has positive-cone bounds at most
1/3 with the old modulus, even while the full lattice's cone attains an
integer residue tending to infinity. Bounded index alone does not preserve
that cone bound. These controls do not satisfy the desired integer H1 premise.

For a cone form with U>0 and V the least nonnegative residue of -UR modulo q,
the exact formula is `(q-V)/U=(1+((UR-1) mod q))/U<=R`, using the least
positive residue. The ordinary residue is incorrect when q divides UR;
`q=2,R=1,U=2,V=0` gives bound 1, not 0. This correction changes no
root-aware finite-certificate theorem.

## Failure points and repairs

| Proposed supplier | Exact failure | What remains possible |
| --- | --- | --- |
| Deep pd runs have positive lower time density at every time. | False for the H1 word `d'=d^3`, stretch `0(110)^n`, `G=(3d'-d)/2`; the density at the next deep anchor tends to zero. | L1453 repairs the proof by using pd exits. |
| H1 forces a separating fixed-size cluster after arbitrary skips. | False as a positional assertion, by L1454's whole bounded-increment class. | Arithmetic of one integer or a growing number of terms. |
| All positive S-unit sums have a linear term-count error. | False by L1457's greedy smooth decomposition. | A joint clock-and-toll restricted estimate. |
| Full rank or shrinking determinant forces two small independent forms. | False even on the actual seed-7 orbit. | An H1-specific second-direction or admissible-root theorem. |
| Bounded image index transfers full-cone bounds within a fixed factor. | False for `3L_s` at the positive rational root 1/3. | Keep the root check and the constant term's scaling. |
| Proportional ramp windows admit bank-eliminating relations of o(F) logarithmic height. | False by L1456: the lower ratio is at least `(log2 3-1)/3`. | A different window scale or cancellation in the actual weighted loss. |
| Removing the bank makes complete carry elimination sublinear. | False for ordinary coefficient height by L1456's primitive cofactor bound; raw merging also costs order F. | Account for denominators and S-adic factors instead of summing ordinary heights. |

[[theory/g1_tower/L1456_carry_elimination_height_cost/_index|L1456 proves the
last two coefficient-cost obstructions]]. Neither refutes the actual-chain
uniformity hypothesis: ordinary coefficient height has not been identified
with its actual arithmetic error. No theorem is inferred from the number of
exceptional subspaces alone. Likewise `(9,3,4)` disproves the literal claim
that every ladder relation has only signed unit coefficients; it does not
classify the unavoidable exceptional subspaces of a source theorem.

The bare linear g=1 ramp is not excluded here by attributing it to L823 or
L824. L823's fixed-cluster position ratio is 1 on that ramp; L824's displayed
linear family has near-critical gaps, not g=1. Separate regular-ramp source
results retain their own hypotheses and standing and are not premises here.

## Controls and the next mathematical tests

For `(q,c)=(3,1),(3,-1),(5,1)`, use `y=(q-2)x+c`. The letter maps are
`qy/2` and `(y+c)/2`, and the reset is
`2^(g+d')m'=q^d m+c(2^g-1)`. The 5x+1 filter `2^d m=1 mod 3` must be
kept. The carry-image index algebra works for all three controls and is
therefore not the multiplier-3 exclusion. Positivity of the offset enters
the height envelope and carry lower bounds. Multiplier 3 enters the strict
mass comparison; for multiplier 5 the analogous threshold exceeds 2/5.
Known positive cycles have bounded depths and preserve their admissible zeros.

The remaining hard step is an H1 arithmetic norm or admissible-root supplier.
Repeated generic lattice reduction or another index computation does not
provide it: the growing image already has bounded index. Ordinary elimination
also cannot be charged a sublinear cumulative height on the diffuse ramp.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|primitive-grouping
argument]] gives the weighted and S-adic tests with their exact scopes.
[[theory/g1_tower/L1458_dominant_carry_slopes/_index|L1458]] proves that the
coefficient-dominance repair has growing slopes, even after the elementary
valuation normalizations. This does not rule out cancellation outside that
coefficient regime.

[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459]] proves that
raw grouping costs omit a common outside divisor: the primitive budget is
`B_raw-r log2 out(gcd y_G)`. Actual integer examples reverse the raw merge
cost at every depth and invalidate charging every divisor to the original
bank. [[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_index|L1460]]
also rules out restricting optimal two-group partitions to restart splits.

[[theory/g1_tower/L1461_odd_carry_root_lattice/_index|L1461]] identifies an
exact odd congruence lattice for these common factors. It is distinct from
the dyadic image above, but can exhibit the same integer-zero obstruction.
Even fresh factors from consecutive prefixes of one actual integer can
accumulate by CRT without increasing the resulting seed bound. The remaining
supplier must use the orbit clock and carries beyond index and signs, or
control full primitive budgets for global interleaved groups. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|joint-lattice and early-bank tests]]
retain their exact repaired formulas and counterexamples. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|three-phase nonlinear test]]
closes seed nonvanishing on that family while leaving its primitive-size
supplier and the general H1 extension open.

No proof or counterexample to L527 is recorded. The fixed-term published
source remains statement-checked, not proof-rederived here; none of these
finite corrections supplies its missing dimension-growing estimate.
