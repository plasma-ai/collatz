---
name: theory/g1_tower/L13495_h1_residence_exponent
desc: |
  A divergent shortcut orbit satisfying H1 stays at most X^(s* + o(1))
  consecutive steps at values up to X, where s* = (3/5) H2(q) =
  0.5768506779..., q = (p - 2/5)/(3/5) and p = 1/log2 3; so its window
  maxima grow at least like L^(1/s* - o(1)). A collision count of parity
  windows weighted by their frequencies, with the pd count and H1 putting
  all-one blocks at two fifths of the times.
tags: []
sources: []
id: L13495
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, let n >= 1, x_t = T^t(n) for t >= 0, and let log2
  be the logarithm to base 2. Put d_t = v2(x_t + 1), the checkpoint
  depth, and D3(x) = max_{h >= 0} (3 v2(T^h(x) + 1) - 2h), an attained
  maximum; a time t is present-dominated (pd) when D3(x_t) = 3 d_t.
  Suppose that the orbit is divergent (x_t -> infinity as t -> infinity)
  and satisfies H1: for every integer V >= 0 there is K such that every
  pd time t >= K has d_t > V. For real X >= 1 let R_n(X) be the largest
  integer N >= 0 such that x_s, ..., x_(s+N-1) are all at most X for
  some s >= 0 (N = 0 always qualifies, and R_n(X) <= X since the values
  of a divergent orbit are distinct). Put p = 1/log2 3,
  q = (p - 2/5)/(3/5), H2(z) = -z log2 z - (1-z) log2(1-z) and
  s* = (3/5) H2(q) = 0.5768506779.... Then (a) for every eps > 0 there
  is X_0 such that R_n(X) <= X^(s* + eps) for every real X >= X_0;
  equivalently, since R_n(X) >= 1 for X >= n,
  limsup_{X -> infinity} log2 R_n(X) / log2 X <= s*. (b) For every
  eps > 0 there is an integer L_0 such that for all integers L >= L_0
  and s >= 0, max_{s <= t <= s+L} x_t >= (L + 1)^(1/(s* + eps)); here
  1/s* = 1.7335508792.... X_0 and L_0 depend on the orbit. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-29T09:14:54Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/L13495_h1_residence_exponent

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13495_h1_residence_exponent/_proof|_proof]]: Proof of the H1 residence exponent: three facts that hold on every
orbit (the product formula with its congruence, the run law, the pd
count on an interval), a price bound for parity windows under a product
law with an all-one atom, the collision of distinct windows, and the
limit; then the remark on the weight of the score, a finite lemma that
would give the quadratic statement, and a formal word on which H1 holds.

[[theory/g1_tower/L13495_h1_residence_exponent/evidence/_index|evidence/]]: Certified constants and finite checks for the residence exponent: the
constants the pages print, the steps of the proof that hold on every
orbit, the collision chain on stretches of real orbits, the H1 step on
a formal word that satisfies H1, and controls that fail when a
hypothesis is dropped.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. Fix `n >= 1`, write `x_t = T^t(n)`, and
let log2 be the logarithm to base 2. The definitions below are those of
the statement of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the open kill of the tower horn, which fixes D3, pd times and H1]],
written out. The **checkpoint depth** at time t is `d_t = v2(x_t + 1)`;

    D3(x) = max_{h >= 0} (3 v2(T^h(x) + 1) - 2h)

is an attained maximum; and a time t is **present-dominated** (pd) when
`D3(x_t) = 3 d_t`. The orbit satisfies **H1** when for every integer
`V >= 0` there is K such that every pd time `t >= K` has `d_t > V`. It
is **divergent** when `x_t -> infinity`.

For real `X >= 1`, `R_n(X)` is the largest integer `N >= 0` such that
`x_s, ..., x_(s+N-1)` are all at most X for some `s >= 0`: the length of
the longest run of consecutive values at most X. Put

    p = 1/log2 3,    q = (p - 2/5)/(3/5),
    H2(z) = -z log2 z - (1 - z) log2(1 - z),
    s* = (3/5) H2(q) = 0.5768506779...

**Claim.** Let the orbit be divergent and satisfy H1.

(a) For every `eps > 0` there is `X_0` such that `R_n(X) <= X^(s* + eps)`
for every real `X >= X_0`. Equivalently,

    limsup_{X -> infinity} log2 R_n(X) / log2 X <= s*.

(b) For every `eps > 0` there is an integer `L_0` such that for all
integers `L >= L_0` and `s >= 0`,

    max_{s <= t <= s+L} x_t >= (L + 1)^(1/(s* + eps)),    1/s* = 1.7335508792...

`X_0` and `L_0` depend on the orbit, through the index that H1 supplies
for a depth bound, so the claim is not effective.

**Reading.** Once X is large, such an orbit makes fewer than `X^0.577`
consecutive steps at values up to X, and the largest value in a long
window of length L exceeds `L^1.733`. Here `p = 0.6309297535...` and
`q = 0.3848829226...`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
independent review has been filed, and no Lean declaration covers the
claim. The proof uses no other claim's result and no published theorem:
the [proof page](_proof.md) proves each ingredient in the form it needs,
so `depends_on` is empty. The statement uses the definitions of L527,
written out above; L527 is open, and its result is neither used nor
affected. One lemma, that two positive integers with the same parity
word of length L are congruent modulo `2^L`, is one direction of
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2, cited for attribution only]].
The library card holds that theorem at read status claims checked; the
proof page proves the direction it uses and checks the printed statement
against that use, hypothesis by hypothesis.

**Novelty: modest.** The claim is a corollary-level assembly of
ingredients the corpus already holds, joined by a standard coding
inequality (Gibbs' inequality for a product law). On file already:

- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980, the occupation exponent of divergent orbits]],
  at tier 0, is the H1-free form, and without H1 it is stronger. Its
  clause (b) bounds every visit below X, not only consecutive ones, by
  `10 X^(19/20)`, with the sharper exponent `H2(p) = 0.9499555271...`;
  its clause (c) gives window maxima at least `((L+1)/10)^(20/19)` for
  every L. Its Lemma 1 contains the congruence lemma used here. `H2(p)`
  is the value at 0 of the function g of the remark below, whose value
  at 2/5 is s*.
- The two-fifths density of pd times.
  [[theory/g1_tower/L11125_present_dominated_density/_index|L11125]], at
  tier 0, proves the telescoping of the pd count from time 0, with lower
  density `kappa/5`; the proof page runs the same telescoping on an
  interval below a ceiling, keeping the endpoint term, which gives two
  fifths there.
  [[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/_index|The COROLLARY of the pd ladder page]], marked
  proved on an author-recorded research page, gives
  `#pd(N) >= (2/5) N - (3/5) log2 Phi(N) + O(1)` under H1 and a height
  envelope Phi.
  [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]], at
  tier 0, gives the two-fifths share of pd runs between pd exits under
  H1.
- The constant.
  [[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/_index|THEOREM D of the corridor family page]], derived
  on an author-recorded research page and not marked proved there, has
  s* as the limit of the Hausdorff dimensions of a family of constructed
  H1 words. There it is a lower value for the dimension of a class of
  words, reached by a construction, not a ceiling on any quantity of an
  orbit. Its `rho*`
  equals q, and section 10 of the proof page shows that its limit
  formula equals s*.
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/g1_statement_draft|A draft statement on the top-density front]] names
  the same decimal as an entropy ceiling, without a derivation.
- The nearest collision argument on file,
  [[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|the positional height and complexity fence]], compares
  a height with the number of distinct factors of a parity word.
  It does not weigh the factors by their frequencies.

Not on file in the corpus before this claim: a residence or occupation
exponent that uses H1, and the collision argument weighted by
frequencies, which prices the distinct parity windows of one stretch
below a ceiling under a product law with an all-one atom.

**Relation to the literature.** A power saving for the visits of an
orbit to an interval is prior, and it needs no H1.
[[../library/garcia_tal_1999_dossier/_index|Garcia and Tal's Theorem 1]]
bounds, in display (6) of its proof, the number of points in any window
of a complete set of representatives of the relation
`H^k(a) = H^k(b)` by a power saving whose constants are shown only to
exist; the library holds that window bound at `(M, d) = (3, 2)` at read
status proof verified. Two values of an orbit that does not repeat
never share an iterate at equal times, so its values lie in such a set.
Hence the number of all its visits to an interval of length X,
consecutive or not, is at most a power of X below 1, with an exponent
that is not explicit; L980 makes the exponent 19/20 explicit. What this
claim adds is the exponent `s*` for consecutive visits under H1. That
exponent was not found in the literature searched on 2026-11-29, which
is not a claim that no one has it.

**Significance.** For an orbit satisfying H1 the corpus had the
two-fifths density of pd times but no bound on how long the orbit can
stay low. This claim turns that density into an exponent: below a
ceiling X an H1 orbit makes at most `X^(s* + o(1))` consecutive steps,
against `10 X^(19/20)` visits in all from L980 without H1. So for every
`c < 1/s*`, every long enough window of length L of such an orbit
reaches a value above `L^c`.

**What the result is not.** It does not prove the quadratic statement,
that every divergent orbit satisfying H1 has `R_n(X)/sqrt(X) -> 0`, and
it says nothing about L527 beyond the stated exponent. No divergent
orbit is known, with or without H1. It bounds runs of consecutive
values only, not the total time spent below X, and its constants are not
effective.

**Remark: the weight of the score.** The pd condition compares
`3 d_(t+h) - 2h`, a weight 3/2 on the depth against the time. Take a
weight mu
instead, with `log2 3 - 1 < mu < 1/(log2 3 - 1)`: call t mu-dominated
when `mu d_t >= mu d_(t+h) - h` for every `h >= 0`, and suppose that the
depths tend to infinity along the mu-dominated times. Then the same
proof gives the exponent `g(1/(1 + mu))` in clause (a), where

    g(f) = (1 - f) H2((p - f)/(1 - f))    (0 <= f < p),

so that `g(2/5) = s*`. g is strictly decreasing, and `g(1/(1 + mu))` is
below 1/2 exactly when `mu < mu* = 1.2141918...`. So, for this method,
the gap between the claim and the quadratic statement is the gap between
the weights 3/2 and mu*. For `mu <= 3/2` every pd time is mu-dominated,
so the hypothesis implies H1 and is stronger. This is a statement about
what the proof would give under a hypothesis that is not known to hold
for any orbit, not a result about orbits. Section 7 of the proof page
derives it.

**A hypothesis on the pd anchors that gives H1_mu.** Let `b_r` be the
depth at the r-th pd anchor, that is, the r-th pd time that starts a
maximal run of odd values, and let `G_r` be the number of steps from
the even exit of that run to the next pd anchor.
[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (tier 0)]]
proves that H1 with `limsup G_r/b_(r+1) < mu` implies the hypothesis of
the remark at mu, called H1_mu on the proof page. So a divergent H1
orbit with `limsup G_r/b_(r+1) < mu*` satisfies the quadratic statement,
which is clause (d) there. H1 alone gives only
`limsup G_r/b_(r+1) <= 3/2`.

**Reported: quadratic residence from few shallow weight-1 records.**
*Report, not derived here.* No second reader has read the argument;
only its author's text stands behind it.
[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|A research page gives the argument, in its section on shallow weight-1 records]].
With `D^mu_t = max_{h >= 0} (mu d_(t+h) - h)`, as in section 7 of the
proof page, call

    e^mu_t = D^mu_t + 1 - D^mu_(t+1)

the **drop** at time t. It is at least 0 and at most `1 + mu`. It is
positive exactly when `mu d_t > mu d_(t+h) - h` for every `h >= 1`,
and t is then a **strict record** of weight mu. For an interval I of
N times and an integer `r >= 1` put

    Z^mu_r(I) = (1/N) sum of e^mu_t over the t in I with d_t < r.

The report is about a divergent orbit satisfying H1.

- **A necessary condition.** If intervals `I_i` of lengths
  `N_i -> infinity` have all their values at most `C N_i^2`, for a
  fixed C, then `liminf_i Z^1_4(I_i) >= 0.03052533...`.
- **A sufficient condition.** If
  `limsup_{N -> infinity} sup_b Z^1_4([b, b + N)) <= 0.030`, then
  `R_n(X) <= X^(0.4994746675... + o(1))`, so the quadratic statement
  holds for the orbit. It is enough that the strict records of weight
  1 with `d_t <= 3` have upper Banach density at most 1.5 percent,
  because each drop is at most 2.

The sufficient condition is weaker than H1_mu at `mu = 1`, under which
only finitely many strict records of weight 1 have depth at most 3.
The report has the same two statements at weight `6/5` and depths
below 10, with the constants `0.00073059...` and 0.0006. It also has
two limits. On the formal word of section 9 of the proof page, with
cells that hold no four consecutive ones, the mean of the drops of
weight 1 at depths at most 3 is `0.17165157...`, above 0.030; so H1
for words does not give the sufficient condition. And there are
positive integers whose orbits reach 1 and hold windows, as long as
wished, with pd depths as large as wished and with these shallow
drops; so no rule that reads a finite window can derive the
sufficient condition from H1. The corpus has no proof that H1 implies
the sufficient condition.

**Where the argument stops.** The quadratic statement is open. Section 8
of the proof page states a finite lemma about the integers in
`[1, 2^B]`, with no orbit hypothesis. It tests each such x against
pairs (u, v) of binary words of length k, with `k` about `5B/8`: x
passes when, for some pair whose score `J(u, v)`, defined there from a
product law, is at least `(41/100) 2k`, x satisfies a congruence modulo
a power of 3 set by u, as if u were the k parity letters before x, and a
congruence modulo `2^k` set by v, as if v were the k letters from x on.
The lemma bounds the number of x that pass by `2^((1/2 - eta) B)`, with
the quantifier: there exist `eta > 0` and `B_0` such that the bound
holds for all `B >= B_0`. The proof page shows that the lemma would
imply the quadratic statement. The lemma is open, and it could be false.
It fails
for every `B < 205`, so `B_0` is needed, and eta must not depend on B.
Two reported remarks on the proof page, not derived there, say that
any eta of the lemma is at most `0.08974...`, by an explicit family of
passing integers, and that the formal word of section 9 is not the
parity word of a positive integer.

**How to verify.** Read [_proof.md](_proof.md): three lemmas that hold
on every orbit, a price bound in which H1 is used once, and a collision
bound. Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13495_h1_residence_exponent/evidence/main.py

The run takes a few seconds; `--quick` reads fewer orbits and shorter
formal words. It
encloses every constant these pages print in ball arithmetic. On real
orbits it checks, in exact integers, the steps of the proof that hold on
every orbit and the midpoint congruences of the finite lemma. It builds
a formal word that satisfies H1 at base depth 4000 and checks its pd
positions, with the same word at base depth 1000 as a control on which
the H1 step fails; further controls fail when divergence or the form of
the map is dropped. No divergent orbit is known, and H1 fails on every
orbit a computer can follow, so the run does not test the claim: its
finite checks accompany the proof and do not replace it. No published
theorem is rerun.

## Roadmap

- [ ] The quadratic statement: every divergent orbit satisfying H1 has
  `R_n(X)/sqrt(X) -> 0`. Open. This claim gives the exponent s*, above
  1/2; the remark shows that the same proof gives an exponent below 1/2
  under H1_mu for `mu < mu*`, a hypothesis stronger than H1.
  [[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (tier 0) derives H1_mu from H1 and a bound on the gaps between pd anchors]],
  a bound that, for `mu < mu*`, is not known to follow from H1.
  Reported, not derived here:
  [[research/g2_divergence/band_residence/strict_saving_under_h1|a research page reports that under H1 the exponent s* can be lowered by a positive amount of unknown size]],
  and that the count behind that saving, which bounds four collision
  probabilities one by one, gives no exponent below
  `(4 s* - 3/5)/3 = 0.56913423...`, so that count cannot reach 1/2.
  A second reader judged that both statements stand; they are not
  claims.
  Also reported, not derived here:
  [[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|a report on the affine rigidity lead turns the quadratic statement into an upper bound for one Fourier coefficient of the binary digits of a confined segment]].
  If the statement fails on an orbit, the first cosine coefficient of
  the digits of its odd values differs between the low digit ranks
  and all the ranks by at least `(2 alpha - 3)/4 = 0.04248...`, in the
  part that a second reader judged correct, and by at least
  `0.11352...` in a sharper part that no second reader has read. No
  upper bound below either is proved on segments of orbits.
- [ ] The finite lemma of section 8 of the proof page, with the
  quantifier "there exist `eta > 0` and `B_0` such that for all
  `B >= B_0`". Open, and it could be false; the proof page shows that
  it would give the quadratic statement.

The standing is author-recorded: no independent review has been filed.
