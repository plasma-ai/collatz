---
name: research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation
desc: |
  Author-recorded pair-rigidity saturation and a designed-word kill:
  at (R,beta,c)=(6/5,3/10,3/20), adjacent unsaturated blocks are
  impossible from block 0 for every d_0 >= 24. The carry-corrected
  deficit diverges on saturated indices i >= 11; the word has H1,
  DIV*, and no nonnegative integer realizer. No map entry moves.
tags: []
sources: []
created: 2026-08-01T02:05:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/_index|evidence/]]: Failure-sensitive finite checks for the pair-rigidity proof: exact
ceilings, full residue periods with double failures, all selector
faces, both tie choices, carry and suffix clearances, and directly
realized prefix seed floors. Seven mutations must fail. Optional
design-freedom statistics remain outside the proof contract.

***

**Author-recorded proof, tier 0.** For every integer `d₀ ≥ 24`, the
saturation-first family defined below has no consecutive unsaturated blocks,
starting at block **0**. It satisfies H1 in the eventually-always TENDING
form and DIV*, and no nonnegative integer realizes it. The proof includes the
carry in the deficit and gives the explicit subsequence onset `i ≥ 11`.

This is a restricted designed-word result under
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's tier-0 tape-infinitude formulation of L527]].
Its selector does not cover the fixed-gap word `w_R` or `w*`.
[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|L1450 separately excludes fixed-gap `w_R`]]
by comparing the actual unequal tolls, at author tier 0. L527 and the
universal rate-law gap remain open. The argument here is elementary and
assembled in the toll frame; the recorded novelty caution below remains in
force. No independent verification tier is asserted.

## Statement and proof sketch

Put `α = log₂3`. For any integer `d₀ ≥ 24`, define

    d_{i+1} = ⌈6d_i/5⌉,       G_i = ⌈3d_i/10⌉,
    j_i = ⌈3d_{i+1}/20⌉,     κ_i = G_i + 1 + d_{i+1},
    r_i(g) = [3^{−d_i}(1 − 2^g)]_{2^{g+d_{i+1}}}.

Brackets mean the least nonnegative residue. These residues are odd and
positive. Choose `g_i ∈ {G_i, G_i+1}` with
`r_i(g_i) ≥ 2^{g_i+j_i}` if such a candidate exists; otherwise choose `G_i`.
The resulting block is **saturated** exactly when that inequality holds.
When both candidates succeed, either is allowed; choosing `G_i` first gives
one specified word for each `d₀`. Every conclusion below holds for either
tie choice. Set

    W = 1^{d₀}0^{g₀}1^{d₁}0^{g₁}⋯,
    t_i = Σ_{h<i}(d_h+g_h),       O_i = Σ_{h<i}d_h,
    r_i = r_i(g_i),              ρ_i = ⌊log₂r_i⌋.

For the finite cylinder carry, use `C₀ = 0` and
`C_{N+1} = 3^{W_N}C_N + W_N 2^N`. Define

    Λ_i = 3^{O_i}+C_{t_i},
    δ_i = ⌊log₂Λ_i⌋−t_i−d_i,       δ̂_i = ⌊O_iα⌋−t_i−d_i.

**Result.** No two consecutive blocks are unsaturated. For all `i ≥ 11`,
`δ̂_i ≥ 0`, and `δ̂_i → ∞`. The set
`I = {i ≥ 11 : block i is saturated}` is infinite and satisfies

    ρ_i−δ_i ≥ (71/1450)d_i−2 → ∞       along I.

Every anchor is positionally pd, H1 holds in TENDING form, and DIV* holds over
all word positions. The least nonnegative cylinder representatives `R_N`
tend to infinity; equivalently the seed `ν(W)` has infinitely many nonzero
binary digits. In particular, `ν(W) ∉ Z_{≥0}`.

The links and their standing are explicit:

| Link | Standing and role |
|---|---|
| Two-gap elimination and consecutive exclusion | Held below by an author-recorded proof; the effective block threshold is 0. |
| Ceiling, carry, deficit, H1 and DIV* bounds | Held below for this shape and every `d₀ ≥ 24`, including the first block. |
| L604's toll residue and seed lift | Provisional source, tier 0 with its recorded evidence debts; the exact consumed identities and the order step are derived below. |
| Toll-corrected deficit criterion | Tier-0 candidate on its source route; proved below for finite prefixes at the indices actually consumed. |
| L577's anchor and H1 interface | Provisional source, tier 0; its vocabulary is used, and the positional word argument is given directly. |
| L605's family argument | Tier-0 provisional pattern with evidence debts; none of its shape-specific conclusions is imported. |
| L601's TIF* interpretation | Provisional source, tier 0; supplies the interpretation as a slice of the open L527 target. |

The source roles are
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604's toll-transfer law]],
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|the toll-corrected deficit criterion]],
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor-clearance reduction]],
and [[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605's earlier family construction]].
There is no unproved mathematical link in this restricted author-recorded
argument. Independent scrutiny of it, and the source cards' retained evidence
debts, remain distinct obligations; this page repairs no source card's standing.

## Exact two-gap elimination

The following finite lemma does not assume a realized orbit. Let `d,G,e,j`
be positive integers with `1 ≤ j < G` and `G+j+1 ≤ e`. Put
`κ = G+1+e`, `u = [−3^{−d}]_{2^κ}`, and let `r₁,r₂` be the toll residues at
gaps `G,G+1`, with following depth `e`. Then

    r₁ < 2^{G+j} and r₂ < 2^{G+1+j}    iff    u < 2^j.             (1)

In that event,

    r₁ = u(2^G−1),    r₂ = u(2^{G+1}−1),    u3^d ≡ −1 (mod 2^κ). (2)

To prove the forward direction, the defining congruences give positive
integers `m₁,m₂` with

    m₁2^{G+e} = r₁3^d+(2^G−1),
    m₂2^{G+1+e} = r₂3^d+(2^{G+1}−1).

Consequently
`Δ = r₂(2^G−1)−r₁(2^{G+1}−1)` is divisible by `2^{G+e}`. Both subtracted
products are positive and less than `2^{2G+1+j}`. Thus

    |Δ| < 2^{2G+1+j} ≤ 2^{G+e},

so `Δ = 0`. Since
`gcd(2^G−1,2^{G+1}−1) = gcd(2^G−1,1) = 1`, there is a common positive
integer `a` with `r₁ = a(2^G−1)` and `r₂ = a(2^{G+1}−1)`. The residues and
both factors are odd, so `a` is odd. Substitution into the second equation
and cancellation of its odd factor give `2^κ | a3^d+1`. Moreover,

    a < 2^{G+j}/(2^G−1) = 2^j + 2^j/(2^G−1) < 2^j+1.

Here `j < G` makes the last fraction less than 1. Hence `a ≤ 2^j`; because
`j ≥ 1` and `a` is odd, `a ≤ 2^j−1`. This is below `2^κ`, so `a = u` and
(2) follows.

Conversely, if `u < 2^j`, each product `(2^g−1)u`, for `g = G,G+1`, is
positive, less than `2^{g+j}`, and below its modulus `2^{g+e}`. It is
congruent to the corresponding toll residue, so it is that residue. This
proves (1). In particular, double failure is a precise digit event, not a
density inference about orbit windows. Since `u ≡ 5` or `7 (mod 8)`, it
cannot occur at `j = 1,2`. For `j = 0` with `G+1 ≤ e` and `e ≥ 3`, the same determinant
argument forces the common odd factor to be 1, hence
`3^d ≡ −1 (mod 8)`, impossible. L604 supplies the full adjacent-gap
conclusion for `e ≥ 3` without the determinant size restriction.

## Consecutive exclusion from the first block

Write `d = d_i`, `e = d_{i+1}`, `s = e−d`. Exact ceiling bounds are

    6d/5 ≤ e ≤ (6d+4)/5,       d/5 ≤ s ≤ (d+4)/5,
    3d/10 ≤ G_i ≤ (3d+9)/10,  j_i ≤ (18d+107)/100,
    3d/10 ≤ g_i ≤ (3d+19)/10.                                (3)

For `d ≥ 24` they imply

    j_i ≤ (18d+107)/100 < 3d/10 ≤ G_i,
    G_i+j_i+1 ≤ (48d+297)/100 ≤ 6d/5 ≤ e.                    (4)

Thus (1) applies at every block. The strict comparisons of powers used below
are certified by `3² > 2³` and `3⁵ < 2⁸`, so `3/2 < α < 8/5`.

Suppose blocks `i,i+1` both fail. Their cofactors satisfy `u_i < 2^{j_i}`,
`u_{i+1} < 2^{j_{i+1}}` and the pure forms (2). The moduli increase:
`κ_{i+1} > κ_i`, since the depths increase and the base gaps do not decrease.
Reducing the second pure form modulo `2^{κ_i}` gives

    u_i ≡ 3^s u_{i+1} (mod 2^{κ_i}).                         (5)

There is no wrap. Applying (3) at the next depth gives
`j_{i+1} ≤ (108d+607)/500`; hence

    log₂(3^s u_{i+1}) < αs+j_{i+1}
                     < (268d+1247)/500
                     < 3d/2+1 ≤ κ_i.                       (6)

The middle strict comparison is `747 < 482d`, valid for `d ≥ 24`.
Both representatives in (5) lie between 0 and `2^{κ_i}`, so
`u_i = 3^s u_{i+1} ≥ 3^s`. But

    αs > 3s/2 ≥ 3d/10 > (18d+107)/100 ≥ j_i,                 (7)

contradicting `u_i < 2^{j_i}`. No two consecutive blocks are unsaturated.
The explicit block threshold is **0**, uniformly for all `d₀ ≥ 24`.

This does not exclude short-spacing towers of pure forms. The exact relation
`a = 3^s b` permits chains while `sα < j`; the limiting tower span here is
`(9/(50α))d`. In particular this argument supplies no exclusion for the
small-spacing regime `s ≤ (11/100)d`. The contradiction uses
the actual spacing `s_i ≥ d_i/5`. L604's adjacent-gap density remains a
statement across alternative completions, never a density theorem along an
orbit-selected schedule.

The smaller-modulus setting really admits short-spacing pairs: for
`G=5`, `e=10`, `j=4`, `κ=16`, the depths `756,757` have cofactors `15,5`.
They satisfy the two pure forms and `15=3·5`. The evidence regenerates this
witness; these fixed-window data are not the designed schedule.

## Carry control and the sub-critical deficit

Put `A_i = 2^{t_i}/3^{O_i}` and `c_i = C_{t_i}/3^{O_i}`. Iterating the finite
carry recursion across `1^{d_i}0^{g_i}` gives exactly

    A_{i+1} = A_i 2^{d_i+g_i}/3^{d_i},
    c_{i+1} = c_i + A_i(1−(2/3)^{d_i}).                      (8)

For every `d_i ≥ 24`, including block 0, (3) gives

    d_i+g_i+1 ≤ (13d_i+29)/10 ≤ 3d_i/2 < αd_i.

Thus `A_{i+1} < A_i/2`, and since `A₀ = 1`, `c₀ = 0`,

    A_i ≤ 2^{−i},       0 ≤ c_i < Σ_{h<i}2^{−h} < 2           (i ≥ 1).

Also `c₀ = 0 < 2`. Since `Λ_i = 3^{O_i}(1+c_i)` and `1 ≤ 1+c_i < 3 < 4`,

    0 ≤ δ_i−δ̂_i ≤ 2.                                      (9)

The carry therefore costs at most two bits; it has not been discarded.

The depth recursion gives `d_i ≥ (6/5)^i d₀` and
`d_h ≤ (5/6)^{i−h}d_i` for `h < i`, so `O_i ≤ 5d_i`.
Using `Σ_{h<i}g_h ≥ 3O_i/10` gives the upper bound

    δ̂_i ≤ (α−13/10)O_i−d_i ≤ (5α−15/2)d_i.                (10)

For the lower bound, telescope `d_i = d₀+Σ_{h<i}(d_{h+1}−d_h)` and use (3):

    O_iα−t_i−d_i
      = Σ_{h<i}[(α−1)d_h−g_h−(d_{h+1}−d_h)]−d₀
      ≥ (α−3/2)O_i−(27/10)i−d₀.

The certificate `3¹² = 531441 > 524288 = 2¹⁹` gives
`α−3/2 > 1/12`. Since `O_i ≥ 5d₀((6/5)^i−1)`, the floor yields

    δ̂_i ≥ L_i(d₀)
         := (5d₀/12)((6/5)^i−1)−(27/10)i−d₀−1.             (11)

This is an effective bound. The integer comparison `6¹¹ > 7·5¹¹` gives
`(6/5)¹¹ > 7`, whence
`L₁₁(d₀) > 3d₀/2−307/10 ≥ 53/10` for every `d₀ ≥ 24`.
Furthermore

    L_{i+1}(d₀)−L_i(d₀) = (d₀/12)(6/5)^i−27/10 > 113/10
                                                             (i ≥ 11).

Therefore **`δ̂_i ≥ 0` for all `i ≥ 11`**, and `δ̂_i → ∞`.
These words are sub-critical. Their shape also satisfies
`R(1+β) = 39/25 < 19/12 < α`, strictly outside the parametric wedge.
No asymptotic claim from L605's different shape is used.

## The criterion on the saturated subsequence and the kill

Let `I = {i ≥ 11 : block i is saturated}`. Every pair `11+2h,12+2h`
contains a saturated block, so `I` is infinite. On `I`, the selector gives

    ρ_i ≥ g_i+j_i ≥ 3d_i/10 + 3d_{i+1}/20 ≥ (12/25)d_i.

Together with (9)–(10), and the exact certificate `3²⁹ < 2⁴⁶`, this yields

    ρ_i−δ_i ≥ [12/25−(5α−15/2)]d_i−2
             ≥ (71/1450)d_i−2 → ∞        along I.             (12)

Here `5·(46/29)−15/2 = 25/58` and `12/25−25/58 = 71/1450 > 0`.
The margin concerns the actual chosen gap and the carry-corrected deficit.

For completeness, derive the finite-prefix deficit criterion at exactly
these indices. If `M ≥ 1` realizes the prefix through the next odd run,
write `T^{t_i}(M)+1 = 2^{d_i}H_i`. The zero following the `d_i` ones makes
the depth exact and `H_i` positive odd. The odd-run identity
`T(x)+1 = 3(x+1)/2` and the next `g_i` even steps imply

    2^{g_i+d_{i+1}}H' = 3^{d_i}H_i+2^{g_i}−1

for a positive integer `H'` (the next run need only have depth at least
`d_{i+1}`). Hence `H_i = r_i+k2^{g_i+d_{i+1}}`, with `k ≥ 0`.
The whole-prefix cylinder identity, obtained by induction from the carry
recursion, is `2^{t_i}T^{t_i}(M) = 3^{O_i}M+C_{t_i}`. Consequently

    3^{O_i}M+C_{t_i}+2^{t_i} = 2^{t_i+d_i}H_i
                              ≥ 2^{t_i+d_i}r_i.             (13)

**The Archimedean input is `H_i ≥ r_i`: a positive integer in its residue
class is at least the least positive representative.** This is the rent
floor transferred to the seed, escape (i) of the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|door's cylinder-coordinate PRE-KILL]].
The congruence alone would not exclude any word.

For `i ∈ I`, (11) gives `δ̂_i ≥ 0`, so
`2^{t_i} ≤ 2^{t_i+d_i} ≤ 3^{O_i}`. Thus the left side of (13) is at most

    (M+1)(3^{O_i}+C_{t_i}+2^{t_i}) ≤ 2(M+1)Λ_i.

Using `r_i ≥ 2^{ρ_i}` and `Λ_i < 2^{⌊log₂Λ_i⌋+1}` proves

    log₂(M+1) ≥ ρ_i−δ_i−2 ≥ (71/1450)d_i−4.                  (14)

A fixed `M` cannot satisfy (14) along infinite `I`, because `d_i → ∞`.
The seed 0 is excluded by the first letter `1`. Hence **no nonnegative
integer realizes `W`**.

The least representative formulation is equally finite at each use. The
unique representatives satisfy `R_{N+1} = R_N+ε_N2^N`, `ε_N ∈ {0,1}`:
given a prefix class, lifting its seed by `2^N` changes the state at time
`N` by the odd number `3^{O_N}`, so exactly one lift has the next prescribed
parity. Induction supplies a representative realizing every finite prefix
and this compatibility. Since `W` starts odd, `R_N ≥ 1` for `N ≥ 1`.
At `N_i = t_{i+1}+d_{i+1}`, (14) applies to `M = R_{N_i}`. Monotonicity then
upgrades divergence along `I` to `R_N → ∞`. Its compatible 2-adic limit
`ν(W)` has infinitely many nonzero binary digits, as asserted.

## This word's H1 and DIV*

Use L577's positional vocabulary directly on the word. The anchor score is
`B_i = 3d_i−2t_i`. A run position `t_i+m` has depth `d_i−m` and score
`B_i−5m`; a zero position `k` has depth 0 and score `−2k`. By (3),

    B_{i+1}−B_i = 3d_{i+1}−5d_i−2g_i ≤ −2d_i+12/5 < 0.

Later anchor scores strictly decrease. They dominate their own run positions,
and even positions have decreasing scores. Thus every required suffix maximum
is attained and every anchor is pd. At the even exit `e_i = t_i+d_i`, the
first later anchor has the largest later anchor score, giving clearance

    Q_i = 3d_{i+1}−2g_i ≥ 3d_i−19/5 > 0.                    (15)

No position in gap `i` is pd: the next anchor beats its score by at least
`Q_i > 0`. A run position of depth `a` is pd exactly when `5a ≥ Q_i`.
For any `V`, choose `i` with `3d_i−19/5 > 5V`. Every later pd position
belongs to a run `h ≥ i` and has depth at least
`Q_h/5 ≥ (3d_h−19/5)/5 > V`. This is **eventually every pd depth exceeds
`V`**, the TENDING form, not merely unbounded depth. Pd anchors recur, and
the word begins at its first anchor, so there is no initial even segment to
omit. This proves the non-vacuous positional H1 required by L601.

Finally put `P_N = 3^{O_N}/2^N`, `S_N = C_N/3^{O_N} ≥ 0`.
By (8), `P_{t_i} = 1/A_i ≥ 2^i`. Inside a run `P_N` rises by a factor `3/2`
per letter; across the following gap it decreases only to
`P_{t_{i+1}} > 2P_{t_i}`. Hence `P_N ≥ 2^i` throughout block `i`, and
`P_N → ∞` over all positions. Therefore `P_N(1+S_N) → ∞`, exactly DIV*.
The contraction holds from block 0 for every allowed `d₀`, so no early-block
DIV* debt is hidden in an eventual estimate. With H1 and the nontermination
proved above, this is the stated restricted slice of TIF*; it does not prove
L527 for other words.

## Sign and scope of the mechanism

The map's `+1` produces the toll `2^g−1`. The determinant uses the two
coprime adjacent tolls to force a common factor, and their sign yields the
pure form `u3^d ≡ −1`. This is a two-point digit statement about inverse
powers of 3 followed by the order comparison (13). It consumes no size-only
saturation bound or L328-shaped Diophantine input. The short-spacing tower
regime and the single-event pricing wall remain open at their stated scope.

The gap selector is essential to this proof: a failure at a fixed chosen gap
does not imply failure at its unused adjacent completion. The separate
[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|unequal-toll theorem]]
proves adjacent-pair saturation and integer-realizer exclusion for fixed-gap
`w_R` without that completion inference. The word `w*` remains outside both
results. The effective threshold, ceiling bookkeeping,
carry-corrected subsequence, and early-block DIV* are discharged only for the
family stated here.

## Published-shelf context (the demand's field sweep, recorded)

The saturation demand's published shelf was swept field by field and
confirms the door's assessment; the durable verdicts: Stewart-class digit
bounds die three ways (count-vs-run shortfall by a factor
`C·log d/(1−c) → ∞`; no bottom-window transfer — the positive-power
representative of `3^{−d} mod 2^k` has exponent exponential in the
digit height; the (*) coefficients carry unboundedly many digit
blocks); Furstenberg ×2/×3 rigidity (Shmerkin, Wu) emits polynomial
counts for FIXED invariant targets and exceptional-parameter
dimensions, never statements about the diagonal family of shrinking
cylinders the demand poses — though ineffectivity per se would not
block schedulability (a density-1-over-`d` statement, even
ineffective, would suffice: the designer chases good depths inside
windows `[Rd, (R+ε)d]`); the tower-sparse full-avoidance construction
(Lagarias, ternary expansions of powers of 2, Thm 1.2) is the standing
caution that thin exponent sequences can be uniformly bad — a proof
must consume the designed depths' geometric density, which is exactly
what the pair elimination does; Gelfond/Mauduit–Rivat digit
correlation and subgroup exponential sums both sit in regimes
(polynomial density; segment length `≥ q^δ`) unboundedly far from the
demand's logarithmic-length segments; the full-period census is exact
and elementary (`#{d in a period : residue < 2^A} = 2^{A−2}`) — all
hardness is localization, and pairs localize for free.

## Standing obligation — DISCHARGED (survey-level novelty pass)

The owed literature pass keyed to `3^n ≡ −a (mod 2^k)` with small `a`
was swept across five lanes (generalized Ramanujan–Nagell; order/dlog
structure; two-instance gap principles; covering congruences; the
same-`d` two-form elimination). Verdicts: the cross-`d` rigidity's
ENGINE is printed in three costumes — Bennett 2001 ("On some
exponential Diophantine equations of S. S. Pillai", display (3.5) +
Lemma 4.1: the v₂-side two-instance modulus forcing), Beukers 1981
(Acta Arith., generalized Ramanujan–Nagell I, Lemmas 4/6/8: the 2-adic
gap principle and Padé determinant), de Weger (CWI Tract 65, §3.9/3.11:
the pure-form frame, digit-randomness assumed) — but its STATEMENT (two
pure-form hits with free small cofactors at spacing `s` force
`a_d = 3^s·a_e` exactly) is located in no print; the same-`d` two-gap
elimination (nested moduli, coprime Mersenne coordinates, pure-form
conclusion) is unlocated in any costume and is the more distinctive
step; no print supplies the threshold both-gap forcing free (the p-adic
two-log shelf misses the bulk event by a structural factor ≈ 330 with
the two-log `E` parameter pinned at 3). Novelty risk for the mint: LOW
as posed — with the wording caution that the bare arithmetic core, if
ever stated in isolation, is assemblable from printed standard moves:
the mint should present the core as elementary-and-assembled, in the
toll frame, with the citation set above attached. Both halves of the
original caution sentence are confirmed: the engine exists in costume,
the composition with the toll machinery has no print trace. Beukers's
three lemmas are carded individually at
[[../library/beukers_1981_ramanujan_nagell/_index|Beukers (1981)]] —
[[../library/beukers_1981_ramanujan_nagell/lemma_4|Lemma 4]],
[[../library/beukers_1981_ramanujan_nagell/lemma_6|Lemma 6]] and
[[../library/beukers_1981_ramanujan_nagell/lemma_8|Lemma 8]] (claims
checked; no proof verified) — named here as one printed costume and
imported nowhere. Caution from the card: the collective label above
assigns no label to any single lemma; the card reads Lemma 4 as the
Padé determinant, Lemma 6 as the gap principle by congruences modulo
powers of 2, and Lemma 8 as a gap principle running through the units
of Q(√d) (Lemma 7), not 2-adic; all three concern `x² − D = 2^n`, not
the `3^n ≡ −a (mod 2^k)` shape, whose statement this route itself
records as unlocated.

## Evidence and remaining verification

[evidence/main.py](evidence/main.py) checks the exact arithmetic and finite
instances of the displayed argument, including actual double-failure events,
all selector faces, both tie choices, carry offsets, finite suffix clearances,
and seed floors on prefixes realized by direct shortcut-T iteration. Seven
named mutations must fail at their intended checks. The
[evidence page](evidence/_index.md) states the exact ranges and commands.
These are author checks; the infinite and all-start quantifiers are carried
by the proof above.

The retained [pair probe](evidence/pair_rigidity_probe.py) checks its original
finite boxes and counts with explicit nonzero failure exits. The optional
[design-freedom statistics](evidence/design_freedom_stats.py) are exploratory
measurements, not premises of this proof. They are not part of main.py's
contract. No census expansion is used to infer the saturation lemma.

Independent examination of the whole composed argument remains owed before
any higher standing is asserted. L604 and L605 retain their recorded evidence
debts, and L601 remains tier 0. The restricted saturation supply and its
composition remain author-recorded research; the universal
saturation problem, the fixed-gap words, and L527 remain open.
