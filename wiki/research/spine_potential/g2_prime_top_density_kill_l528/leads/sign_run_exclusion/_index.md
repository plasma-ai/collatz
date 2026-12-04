---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion
desc: |
  Sign-run exclusion for pair-balanced germs: a realizer z bounds every
  right-maximal source run, agreement or anti-agreement, by
  7R - (i_0+k)log_2(243/128) < log_2((3105z+4644)/2) (L797 plus SM0).
  On aperiodic sources, agreement runs give back the collision face;
  anti-agreement runs give
  a new excluded class ANTI with explicit members off the face, outside
  QP and TW. Every fixed-weight run class is null, which limits its
  coverage without deciding P5 or the general SM height gap.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-20T01:45:08Z
updated: 2026-12-04T02:12:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/evidence/_index|evidence/]]: Evidence for the sign-run exclusion lead: the Proposition AP word with
and without flips, its planned anti-runs and exact scores, agreement
and anti-agreement scores over every shift of the prefix, placement
facts on the prefix, and the 27-test congruence on the reference
families' kernel bases. Finite corroboration only. Exit 0 = green.

***

**Lead, tier 0 (author-recorded), with reviewed components.** The
[[theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/_index|L797
whole-conclusion examination]] covers the rational sign-run bound,
Proposition AP's irrationality implication and Proposition BW's stated
bound. The complete realizer exclusion and the placement claims retain
their separate author standing and dependencies.
The driver in section 7 is *computational evidence* at its stated finite
range. Nothing here is P5, rung (ii) of
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|the steady-drift door]],
L528, or the Collatz conjecture.

**Dependency disclosure.** Theorem AR consumes Lemma SM0 of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|the sum-modulus lead]],
and through it THEOREM U of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
and I.5/(0.1) of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]],
all load-bearing at their tier-0 candidate standing. Its arithmetic core is
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797]] (proved,
tier 1), which uses none of them. The placement in section 2 consumes
Propositions PB1 and PB3 and Theorem PB4(a) of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]
at their tier-0 candidate standing.

## 1. The exclusion

Fix a source word `xi`, put `a_j = (-1)^(xi_j)`, `F(z) = T_xi(z)`,
`alpha = 128/243` and `c = (5 log_2 3 - 7)/2`, so that
`2c = log_2(243/128) = 0.9248...`. A **sign run** of `xi` is a quadruple
`(sigma, k, i_0, R)` with `sigma` in `{1, -1}`, `k >= 1`, `i_0 >= 0`,
`R >= 1`, `a_(i+k) = sigma a_i` for `i_0 <= i < i_0 + R`, and
`a_(i_0+R+k) != sigma a_(i_0+R)` (right-maximal). For `sigma = 1` it is a
source agreement `xi_(i+k) = xi_i`; for `sigma = -1` an anti-agreement
`xi_(i+k) = 1 - xi_i`. Its **score** is `7R - 2c(i_0 + k)`. When `xi` is not
eventually periodic, every maximal run is finite and so right-maximal.

> **Theorem AR (sign-run exclusion; candidate, tier 0).** If a positive
> integer `z` realizes `d = 2 + mu(xi)`, then every sign run of `xi`, of
> either sign, satisfies
>
>     7R - 2c(i_0 + k) < log_2((3105 z + 4644)/2).
>
> Hence if the sign-run scores of `xi` are unbounded above, `d` has no
> positive integer realizer.

*Proof.* By SM0, a realizer forces `F_2 = u_0/115` with
`u_0 = A/2 = -27(115z + 154)/2`. Apply L797(b) with `u = u_0` and `v = 115`:
`|u_0| + (243/115)*115 = (3105z + 4158)/2 + 243 = (3105z + 4644)/2`. ∎

The bound is effective: a single run of score `s` in the realized germ
forces `3105 z + 4644 > 2^(s+1)`. In the coordinates of section 6 of the
sum-modulus lead, the proof is a statement about the peel integers
`u_j = 115 T_(sigma^j xi)(alpha)`: a run makes `u_(i_0) - sigma u_(i_0+k)`
divisible by exactly `2^(7R+1)`, while `|u_j| + 243` grows at most like
`(243/128)^j`. In germ coordinates `u_j = -(27/2)(115 z_(2j) + 154)` at the
block anchors `z_(2j)`, so an anti-agreement run is a sum condition on
`115(z_(2i_0) + z_(2i_0+2k)) + 308`, the counterpart of the difference
`z_t - z_s` that the equal-factor collision spends.

## 2. Placement: the collision face and the new class ANTI

Write `COL` for the aperiodic pair-balanced germs whose agreement runs (`sigma = 1`)
have unbounded scores, and `ANTI` for those whose anti-agreement runs
(`sigma = -1`) do. Theorem AR excludes `COL` and `ANTI`.

**`COL` is the aperiodic pair-balanced collision face.** Let `E(d)` be the collision
excess of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]].
An agreement run `(1, k, i_0, R)` gives the collision
`(s, t, M) = (2i_0, 2i_0 + 2k, 2R)` of `d`, whose score is
`7R - 2c(i_0 + k) + theta` with `|theta| < 1.3` by PB1; so `COL` lies in
`{E = infinity}`. Conversely, as in the proof of PB3, a collision with even
shift `h = 2k` forces an agreement run of shift `k` and length at least
`floor(M/2)` from `i_0 = ceil(s/2)`, whose score is the collision's up to a
bounded term; a collision with odd shift `h = 2k + 1` forces, at the even
and the odd positions, anti-agreements of shifts `k` and `k + 1` on the same
stretch, hence `xi_(i+k) = xi_(i+k+1)` there: a constant run (an agreement of
shift 1) of length at least `floor(M/2) - 1` starting at most `t/2+1`, whose
score again dominates the collision's up to a bounded term. So
`{E = infinity}` is contained in `COL`, and the two coincide on the
aperiodic pair-balanced stratum. Every finite run there has a finite
right-maximal extension; extending preserves the score lower bound used
in this argument. The aperiodicity restriction is necessary: a constant
source has infinite agreements and infinite collision excess, but no
right-maximal agreement run. Theorem AR therefore reproves the face's exclusion
there, and through L797(c) it upgrades it: every germ in `COL` has an
irrational 2-adic seed.

**`ANTI` is new ground.** An anti-agreement run is not an equal factor of
`d`: with `h = 2k + 1` the even positions match but the odd positions need
`xi_i = xi_(i+1)`. So `ANTI` is not contained in the face, and the
following explicit members show that it reaches beyond it.

> **Proposition AP (explicit members off the face; candidate, tier 0).**
> Let `xi* = prod_(n>=1) 1^n 0` be PB4's source. Build
> `xi = W_0 C_1 W_1 C_2 W_2 ...` as follows. `W_0 = xi*[0, 64)`. With `P_m`
> the length built before `C_m`, put `L_m = ceil(P_m/7)`, let `C_m` be the
> complement of the last `L_m` letters built (all inside `W_(m-1)`), and let
> `W_m` be the next `P_m` letters of `xi*` after those used by `W_(m-1)`.
> In each `W_m`, optionally flip the middle letter (the earlier middle
> letter for even length) of the first complete `1`-run of `xi*` of length
> at least 21 wholly contained in its first `floor(P_m/2)` letters.
> If none exists, make no flip. Both resulting `1`-runs have length at
> least 10. Every
> such word is aperiodic and lies in `ANTI`; its germ has `E(d) < infinity`;
> its zero set and its one set both have positive upper density, so it is
> not in QP; it contains no factor `xi*[0, 55)` outside `W_0`, so it is not
> in TW; and it is neither a tail of Thue–Morse nor of paperfolding, nor
> their complements. The flip choices give uncountably many distinct
> words.

*Proof.* *Anti-runs.* The last `L_m` letters before `C_m` and `C_m` itself
form an anti-agreement run of shift `L_m` starting at `P_m - L_m`, of length
at least `L_m`. Its score is at least `7 L_m - 2c P_m >= (1 - 2c) P_m`, and
`1 - 2c = 0.0751... > 0` because `243 < 256`. Since `P_(m+1) > 2 P_m`, the
scores are unbounded. The lengths are consistent: the first copy fits
in `W_0`, and for `P=P_m>=64`,
`L_(m+1)=ceil((2P+ceil(P/7))/7) <= 15P/49+8/7 <= P/2`.
Thus the next copy lies wholly in the last half of `W_m`, beyond its
possible flip in the first half.

*No long agreements.* Take an agreement run of shift `k >= 1` on
`[i_0, i_0 + R)` and put `n = i_0 + k + R`. The segments `W_j` and `C_j`
meeting `[0, n)` number at most `2 log_2 n + 2`, because `P_(j+1) > 2P_j`
and `P_1 = 64`. Cut the run at every segment boundary of the left window
and of the right window, and isolate every flipped letter. Allowing six
cuts per segment gives at most `16 log_2(n+2) + 24` pieces, each either
an isolated flip or comparing unflipped stretches of two segments. On such a
piece of length `lambda`:

- two `W`-stretches, or two `C`-stretches, compare two different windows of
  `xi*` (each position of `xi*` is used once by the `W`'s and at most once,
  complemented, by the `C`'s, and complementation preserves agreement). By
  PB4(a) the piece holds at most one zero of `xi*`, so `lambda` is at most
  the sum of two consecutive zero gaps of `xi*` below position `n`, which is
  at most `2 sqrt(2n) + 6`;
- a `W`-stretch against a `C`-stretch, both outside `W_0`: the `W`-stretch
  has zeros only at zeros of `xi*` and the `C`-stretch has ones only there;
  both are spaced at least 12 apart, and every agreeing position is a zero
  of one or a one of the other, so `lambda <= 2 lambda/12 + 2`, that is
  `lambda <= 2`;
- a piece with either stretch inside `W_0`, or at a flipped letter, has
  `lambda <= 64`.

Hence `R <= (16 log_2(n+2) + 24)(2 sqrt(2n) + 70)`. Since `n = i_0 + k + R`, this
forces `R = O(sqrt(i_0 + k) log(i_0 + k + 2))`, so the agreement scores
`7R - 2c(i_0 + k)` are bounded above; constant runs are the case `k = 1`.
By the `COL` paragraph above, `E(d) < infinity`.

*Outside QP, TW, Thue–Morse and paperfolding.* Outside `W_0` the zeros of
`xi*` are at least 12 apart, so for `m >= 2` the block `C_m` contains at
least `11 L_m/12 - 1` zeros and `W_m` at least `11 P_m/12 - 2` ones; as
`L_m >= P_m/7`, both symbols have positive upper density, while a set that is
eventually a quadratic progression has density zero. For TW: a
TW-occurrence `d[s : s+J_n] = d*[0 : J_n]` needs `s` even (an odd start fails
at the third letter, since `d[2i+1] = 3 - xi_i` and `d[2i+2] = 2 + xi_(i+1)`),
so it is an occurrence of `xi*[0, J_n/2)` in `xi`; and `H_n - rho_s`
unbounded needs `n` unbounded, because `rho_s >= 0`. The factor
`xi*[0, 55)` has complete `1`-runs of each length `2, ..., 9`. Outside `W_0`
the complete `1`-runs of `xi` have length 1 inside a `C`, at least 10 inside
a `W` (a flip leaves two runs of length at least 10), and any other run
touches a segment boundary; a window of length 55 meets at most two segment
boundaries (segments after `W_0` have length at least 10 and `W`'s at least
64), each touched by at most two runs, so the window holds at most 4 complete
runs with length between 2 and 9, fewer than the 8 that `xi*[0, 55)`
needs. So `xi*[0, 55)`
occurs only at finitely many starts below 64. Arbitrarily long occurrences
at one such start would make the tail equal to `xi*`, contrary to the
positive upper density of zeros. Thus their lengths are bounded and the
word is outside TW. Thue–Morse and paperfolding, their tails and their
complements, have bounded runs, while `W_m` contains `1`-runs of unbounded
length. An eventually periodic word with unbounded runs is eventually
constant, and this word has both symbols with positive upper density, so it
is aperiodic.

*Uncountability.* The fresh base cursor tends to infinity and is at most
`P_m`. The base runs below `2P_m` have length `O(sqrt(P_m))`, so the first
`floor(P_m/2)` letters of every sufficiently late `W_m` contain a complete
base run of length at least 21. The eligible positions are fixed
independently of all choices. Different choices first differing at one
eligible stage give different letters in that `W_m`. ∎

Thue–Morse itself lies in `ANTI`: its block
`[2^m, 2^(m+1))` is the complement of `[0, 2^m)`, a run of score at least
`(7 - 2c) 2^m`. Thus `ANTI` adds uncountably many members outside the union
of QP, TW, Thue–Morse and paperfolding, and outside the collision face; no
containment of those four entire classes in `ANTI` is asserted. It is a
partial result below rung (ii): pair balance forbids the steering
counterfamily's long depth-2 runs.

The class AC of
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|L798]]
is a second explicit family in `ANTI` outside all those sets. Its longer
complementary copies give unshifted modular witnesses at infinitely many
levels, with
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/_index|the full composition with Theorem SM]]
recorded separately.

## 3. The sum-modulus view: height-one witnesses are sign runs

For a sign run, or a subinterval of one, with `k <= 2R`, put `r = R` and
`s = i_0 + k - 2R - 1`, and
suppose `s >= 0`. The polynomial `Q = 1 - sigma z^k` lies in the kernel
lattice `Lambda_r` of the shifted source `a_(s+1), a_(s+2), ...` used in the
sum-modulus lead's shifted windows: its window conditions are
`a_(s+j) = sigma a_(s+j-k)` for `2r + 1 <= j <= 3r`, which is the run. Its
height is 1 and `Q(1) = 1 - sigma`. For `sigma = -1`, `Q(1) = 2` is a unit
modulo 115, so Theorem SM(a) in its shifted form applies with height
exponent 0; with `D = (2R + 1)(2R + 2)` its margin
`(21R + 8) - 2R log_2 243 - s log_2(243/128) - log_2 D` equals
`7R - 2c(i_0 + k) + 2c + 8 - log_2 D`, the sign-run score up to a logarithm.
This margin tends to infinity if the score minus
`log_2((2R+1)(2R+2))` does, with `s>=0` at every chosen window. Unbounded
score alone does not supply that stronger condition. For `sigma = 1`,
`Q(1) = 0` and the modulus test is silent, which is why the
agreement half needs the peel argument (or the face) rather than SM. Thus
Theorem SM's height-one, two-term witnesses are exactly the anti-agreement
runs in its order window. The late splices in Proposition AP have linear
score and do meet the stronger margin with `R=k=L_m` and
`s=P_m-2L_m-1>=0`. L798 instead supplies an exact rule at unbounded
unshifted levels, avoiding the shifted margin entirely. Neither inference
is asserted for every member of `ANTI`. Theorem AR covers every sign run,
including `k>2R` and negative proposed shifts, and has no logarithmic loss.

**A third prime: the 27 test (candidate, tier 0).** In SM1's setting a
realizer has `27 | A/2`, so whenever the order and size bounds force the
identity `(A/2) N_Q = 115 N_P`, it gives
`27 | N_P`. Since `N_P` is congruent to `128^(2r) p_(2r)` modulo 243, where
`p_(2r) = [QF]_(2r)`, the same forced identity requires `27 | [QF]_(2r)`.
Thus infinitely many levels with the stated height budget and with
`27` not dividing `[QF]_(2r)` also exclude a realizer: at sufficiently
large levels its fixed size constant is absorbed. This is an additional
modular test beside `5` or `23` not dividing `Q(1)`; no general selection
rule for that coefficient is proved here.

## 4. The ceiling: fixed-weight run classes are null

L797(a) excludes, by the same proof, every source whose relation runs of
weight at most 127 have unbounded scores `7R - 2c i_T` (for larger weights it
needs `v_2(c_R) <= 6` explicitly). These are the witnesses of
bounded height and bounded support in the Padé language.

> **Proposition BW (bounded-weight ceiling; candidate, tier 0).** Fix
> `W >= 2`. For the uniform Bernoulli measure on `xi`, almost surely the
> scores `7R - 2c i_T` of all relation runs of weight at most `W` (nonzero
> integer weights `eps_t`, positions `i_1 < ... < i_T`, relation
> `sum_t eps_t a_(i_t+m) = 0` for `0 <= m < R`) are bounded above.

*Proof.* Fix positions and weights. Reveal `m = 0, 1, ...` in turn. The
letter `a_(i_T+m)` has the largest index in relation `m` and does not occur
in relations `m' < m`, so conditional on all earlier letters the relation
`m` holds for at most one of its two values, with probability at most
`1/2`. A run of length `R` therefore has probability at most `2^(-R)`. A
score at least `B` needs `R >= (2c i_T + B)/7`. There are at most
`(i_T + 1)^W (2W + 1)^W` position and weight choices with largest position
`i_T`, so the probability of some score at least `B` is at most
`sum_(n>=0) (n+1)^W (2W+1)^W 2^(-(2cn+B)/7)`, which is a finite constant
times `2^(-B/7)` and tends to 0. ∎

Thus these unbounded-score criteria of each fixed weight, including `COL`,
`ANTI` and their multi-term relatives, cover null sets of sources. The
countable union over fixed weights is null too. This is a coverage theorem,
not a statement that a specified hypothetical realizer is outside them,
and not an obstruction to every instrument using bounded-weight data. A
realizer-specific theorem forcing one of these criteria would be additional
mathematics. Their nullity also does not identify them with the seventh
wall's equal-factor face: Proposition AP and L798 explicitly lie outside
that face. QP's exclusion is not of this kind: its Tschakaloff
denominators have unbounded weight, although QP itself is countable. A proof
of Theorem SM's height hypothesis for every aperiodic source would escape the
fixed-weight coverage limitation; the finite witnesses on the driver's
pseudorandom source are dense (section 6).

## 5. Wall tests

*Twin.* On the minus lane the forced value is `A^-/230` with
`A^- = 27(115 z^- - 154)` and `4 | z^-`, so L797(b) with `u = A^-/2`,
`v = 115` gives the bound with `log_2((3105 z^- + 4644)/2)` for the
twin's aperiodic pair-balanced germs. That is a divergence-only statement;
the inhabited periodic twin code `(110)^infinity` is not pair-balanced, so it
is outside the class. *Ghost.* Deleting the
deposit deletes U, the forced value and the peel integers; on the
deposit-free class the instrument has no content, so it reads the deposits.
*Creature.* Periodic codes are L260's (tier 0); an eventually periodic
source has a rational value, and L797(b) bounds its finite runs, consistent
with that value (checked on rational instances by the L797 driver). The
instrument uses no periodicity premise. *Walls.* It is not a deficit-sign
reader, not a fixed-horizon 2-adic or fixed-modulus 3-adic reader, not a
fixed-prime congruence or finite-fiber reader, and uses no counting as a
kill. Its agreement half is the equal-factor face, but its anti-agreement
half extends beyond it by Proposition AP and L798. The separate nullity
statement in section 4 supplies no wall identification or universal kill.

## 6. What remains: the unbounded-weight selection

For general aperiodic sources, Theorem SM still needs, at infinitely many
levels, a kernel vector of
height at most `2^(cr)` passing a modular test, or a short spanning set.
Section 3 shows the height-one, two-term witnesses are the sign runs;
section 4 shows every fixed-weight family is null. A source with bounded
relation-run scores (almost every source, and every source off `COL`,
`ANTI` and their fixed-weight relatives) needs witnesses whose weight grows
with `r`. The remainder's leading 2-adic valuation is then not uniformly
controlled by the weight. The modular tests of SM or an exact
nonvanishing argument such as QP's remain possible inputs, and the height
of such witnesses is the open
problem. L798 discharges the direct selection on AC only. The first height
battery, recorded in section 10 of the sum-modulus
lead, finds at every reference jump level `r <= 40` spanning height at most
8, and on the pseudorandom family, at `r = 20, 30, 36` and `40`, the
least-height reduced rows with `115` not dividing `Q(1)` have height at most
2 and at least 16 nonzero coefficients: dense, not run-like. This does not
assert optimality among all modular witnesses. Those are finite facts and
prove no asymptotic law.

**Post-mortem.** The two-term construction proves new memberwise
exclusions, but BW leaves almost every source outside every fixed-weight
unbounded-score criterion. To cover every source by this route requires
unbounded-weight witnesses or an additional theorem restricting the
sources of realizers. A proposed inverse theorem, that confinement of all
budgeted vectors to one hyperplane forces a large bounded-weight run,
has neither a proof nor a retained counterexample. Hypothetical finite
peels of a rational `u/115` are not counterexamples without constructing
their windows and checking both sides of the proposed implication. The
peel-window Diophantine problem of the sum-modulus lead remains another
possible input; neither it nor the inverse theorem is supplied here.

## 7. Evidence

`evidence/main.py` (stdlib, exact integers in every verdict; a few seconds)
builds the Proposition AP word without flips and with every allowed flip on
a prefix of length 9000 (2500 with `--quick`). It checks that each planned
anti-run is present and that its score is at least `P_m/14` by exact integer
power comparison (`1 - 2c > 1/14`), and it enumerates maximal positive
agreement and anti-agreement intervals with an in-prefix breaking letter
over every shift. Proper right-maximal suffix starts are omitted. On the full
prefix the largest enumerated agreement score is `88.59...`, attained near
position 100 inside `W_1` (the scale of PB4's `E(d*)`, between 99 and 105);
every enumerated agreement run
with `i_0 + k >= N/4` has a negative score; and the largest anti-agreement
score exceeds 700. It also scans the depth germ `d` of the prefix directly
for maximal positive equal-factor intervals over every shift: the largest
enumerated PB1 main term
`(7/2)M - ct` is the same `88.59...`, so the anti-runs create no collision of
`d` there. It checks the absence of `xi*[0, 55)` outside `W_0` and
the density of both symbols on the prefix. It also checks the 27-test
congruence `N_P = 128^(2r) [QF]_(2r) (mod 243)` on the saturated kernel bases
of the five reference families at `r <= 12`, and `27 | A/2`. These finite
checks corroborate the arguments above; the universal statements are the
proofs.

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/evidence/main.py
