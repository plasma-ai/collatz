---
name: theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts
desc: |
  Bands [L, 8L) with lower edges a factor 16 apart. (a) N consecutive odd
  values of any orbit, D_0 of them outside the bands, satisfy
  2N <= 35 D_0 + 3 log2(X+1) + 5K + 27, so an orbit with H1 stays only
  O(log X) odd steps almost wholly in such bands. (b) A stretch of about
  sqrt(X) distinct values almost wholly in the bands has a share above
  0.0585 of pd values of depth one. (c) Two counts of the integers at
  the middle of a path. Parts rest on L328 and on exact finite counts.
tags: []
sources: []
id: L13569
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For odd z put e(z) = v2(3z + 1) and
  O(z) = (3z + 1) / 2^(e(z)); the odd values of an orbit of T, in order,
  are an orbit of O. Put alpha = log2 3 and
  H2(x) = -x log2 x - (1 - x) log2(1 - x). The depth is d(x) = v2(x + 1)
  and the envelope is G(x) = max over j >= 0 of (3 d(T^j(x)) - 2j), an
  attained maximum. x is pd when G(x) = 3 d(x); an odd x is pd of depth
  one when d(x) = 1 and G(x) = 3. An orbit of T satisfies H1 when for
  every integer V there is a time after which every pd time t has
  d(x_t) > V. A band system below X is a finite list of reals
  1 <= L_1 < ... < L_J with L_(j+1) >= 16 L_j and 8 L_J <= X; its bands
  are the intervals [L_j, 8 L_j) and U is their union. A stretch is a
  list of N consecutive values of an orbit of O, and D_0 is the number
  of them outside U.
  (a) For every orbit of O, every band system below X and every stretch,
  2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27, where K is the number of
  values of the stretch that are pd with d <= 6. If the orbit of T
  through the stretch satisfies H1, then K <= K_0, the finite number of
  its times t with x_t odd, pd and d(x_t) <= 6, and D_0 <= N/20 implies
  N <= 12 log2(X + 1) + 20 K_0 + 108.
  (b1) Put lambda_0 = (alpha/2 - 67/120)/4 = 0.05853697.... For every
  c > 0 and every lambda < lambda_0 there are delta > 0 and X_0 such
  that, for every real X >= X_0, every band system below X and every
  stretch of N >= c sqrt(X) pairwise distinct values with
  D_0 <= delta N, more than lambda N values of the stretch are pd of
  depth one.
  (b2) For a value z_i of an orbit z_0, z_1, ... of O let Y be the power
  of 2 with Y <= z_i < 2Y, n = ceil(log3(8Y)) and e_j = e(z_j). When
  i >= n put S^-_l = e_(i-n) + ... + e_(i-n+l-1) and
  S^+_l = e_i + ... + e_(i+l-1) for 0 <= l < n; z_i agrees when some
  integer k has S^+_l - S^-_l = k for all but at most n/10 of these l,
  and it disagrees at every offset otherwise. For every c > 0 and every
  kappa > 0 there are delta > 0 and X_0 such that, for every real
  X >= X_0, every band system below X and every stretch of
  N >= c sqrt(X) pairwise distinct values with D_0 <= delta N, at most
  kappa N values z_i of the stretch with i >= n agree. For every c > 0
  there are delta > 0 and X_0 such that every such stretch has at least
  N/20 values that lie in U, are pd of depth one and disagree at every
  offset.
  (c) Let n >= 2 and P = 3^n. A list is a sequence of n integers
  a_0, ..., a_(n-1), each at least -1, with partial sums A_j. Labels
  for a list are b_0, ..., b_n in {0, 1, 2} with
  e_i = a_i + b_i - b_(i+1) >= 1 for every i; with them
  S_i = e_0 + ... + e_(i-1), D = 2^(A_n), and the chart is
  C = sum over i < n of 3^(n-1-i) 2^(A_i + 2 - b_i), a positive integer.
  For a past list a^- and a future list a^+, E is the largest
  |A_j - j alpha| over both lists and 0 <= j <= n. An integer w with
  1 <= w <= P passes when there are labels on both lists, a witness,
  with b^-_n = b^+_0, v2(w) = 2 - b^-_n, D_- w = C^- (mod P) and
  P w + C^+ = 0 (mod D_+).
  (c1) Let r and s be powers of 2, each at least 1, and d an integer.
  Put C_0 = (4/3) n P 2^E, M = min(D_-, D_+), K = s D_- - r P and
  J = |K| + s C_0/P. Then K is not 0, the integers w that pass with a
  witness having r C^+ - s C^- = d number at most
  (1 + 2J/M)(1 + s C_0/|K|), and |K| > r P / (1040 n^(13.3)). So for
  every eta > 0 there are eps > 0 and n_0 such that this number is at
  most P^eta whenever n >= n_0, E <= eps n and log2(r s) <= eps n, for
  every d.
  (c2) Put gamma = (H2(1/10) + 3/10)/alpha = 0.48518220.... For every
  eta > 0 there are eps > 0 and n_0 such that, for n >= n_0 and
  E <= eps n, at most P^(gamma + eta) integers w pass with a witness
  for which some integer k has S^+_i - S^-_i = k for all but at most
  n/10 indices 0 <= i < n.
  (c3) For every n >= 6 there is a real phi in [0, 1) such that the
  list a_i = floor(phi + (i+1) alpha) - floor(phi + i alpha) has
  D = 2^(A_n) > P, and for it at least 2^(133 n/120 - 136) distinct
  rationals w = C/(D - P), with C the chart of labels with
  b_0 = b_n = 2, satisfy 1 <= w <= P, have an odd numerator and a
  denominator prime to 6, and satisfy D w - C = P w. With this list as
  past and as future and the same labels on both, these w satisfy the
  two congruences of (c) in the rings of rationals with denominator
  prime to 3 and to 2, with C^+ - C^- = 0 and S^+_i = S^-_i for every i;
  so the bounds of (c1) and (c2) fail for rational w.
  Clauses (b2), (c1), (c2), and (c3) for n >= 65, use L328, the measure
  |log2 3 - p/q| > 1/(360 q^(14.3)), which is derived from Rhin's
  Proposition as published. Clause (b1) uses an exact finite
  computation, a weighted count below 2^67 on each of 121 phase cells
  of length 120; clause (c3) uses two more. No threshold delta, X_0,
  eps or n_0 is computed.
  [map: shortcut T and the odd-point Syracuse map]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-04T03:49:33Z
updated: 2026-12-04T03:54:25Z
---

# theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_proof|_proof]]: Proof of the claim on bands of width eight: the envelope and its
telescope, the inequality of clause (a), labels and the least residue,
the potential of a stretch, clean blocks and phases, the count of lists
of advances, the recursion on a block with its finite certificate, the
share of pd values of depth one, the two counts of midpoints, the
values that agree, the rational control, and what the proof does not
give.

[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence/_index|evidence/]]: Exact checks for the claim on bands of width eight: the three finite
computations of the proof (a weighted count below 2^67 and more than
2^133 label lists on every phase cell at length 120, and a finite
range for the rational control); the recursion behind the weighted
count against an enumeration from the definitions; the constants;
clause (a) and the steps of its proof on true orbits; the identities
on labelled paths and on midpoints; and controls.

***

## Statement

**The maps.** T is the shortcut map on the positive integers:
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. For odd z put
`e(z) = v2(3z + 1)` and

    O(z) = (3z + 1) / 2^(e(z)),

the next odd value of the orbit of z under T. The odd values of an
orbit of T, in order, are an orbit of O. Put `alpha = log2 3` and
`H2(x) = -x log2 x - (1 - x) log2(1 - x)`.

**Depth, envelope, pd and H1.** These are the notions of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the open claim that fixes pd times and H1]],
written out. The **depth** is `d(x) = v2(x + 1)`. The **envelope** is

    G(x) = max over j >= 0 of (3 d(T^j(x)) - 2j),

an attained maximum. x is **pd** (present-dominated) when
`G(x) = 3 d(x)`, and a time t of an orbit `x_t = T^t(x_0)` is pd when
`x_t` is. An odd x is **pd of depth one** when `d(x) = 1` and
`G(x) = 3`. The orbit satisfies **H1** when for every integer V there
is a time after which every pd time t has `d(x_t) > V`.

**Bands.** A **band system below X** is a finite list of reals
`1 <= L_1 < ... < L_J` with `L_(j+1) >= 16 L_j` and `8 L_J <= X`. Its
**bands** are the intervals `[L_j, 8 L_j)`, and U is their union. This
is a band system of width 8 below X in the sense of L13504. A
**stretch** is a list of N consecutive values of an orbit of O, and
`D_0` is the number of them outside U.

**Claim.**

- **(a), every orbit.** For every orbit of O, every band system below
  X and every stretch,
  `2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27`, where K is the number of
  values of the stretch that are pd with `d <= 6`. If the orbit of T
  through the stretch satisfies H1, then `K <= K_0`, the finite number
  of its times t with `x_t` odd, pd and `d(x_t) <= 6`, and
  `D_0 <= N/20` implies `N <= 12 log2(X + 1) + 20 K_0 + 108`.
- **(b1), pd values of depth one.** Put
  `lambda_0 = (alpha/2 - 67/120)/4 = 0.05853697...`. For every `c > 0`
  and every `lambda < lambda_0` there are `delta > 0` and `X_0` such
  that, for every real `X >= X_0`, every band system below X and every
  stretch of `N >= c sqrt(X)` pairwise distinct values with
  `D_0 <= delta N`, more than `lambda N` values of the stretch are pd
  of depth one.
- **(b2), values that agree.** For a value `z_i` of an orbit
  `z_0, z_1, ...` of O let Y be the power of 2 with `Y <= z_i < 2Y`,
  `n = ceil(log3(8Y))` and `e_j = e(z_j)`. When `i >= n` put
  `S^-_l = e_(i-n) + ... + e_(i-n+l-1)` and
  `S^+_l = e_i + ... + e_(i+l-1)` for `0 <= l < n`. The value `z_i`
  **agrees** when some integer k has `S^+_l - S^-_l = k` for all but
  at most `n/10` of these l, and it **disagrees at every offset**
  otherwise. For every `c > 0` and every `kappa > 0` there are
  `delta > 0` and `X_0` such that, for every real `X >= X_0`, every
  band system below X and every stretch of `N >= c sqrt(X)` pairwise
  distinct values with `D_0 <= delta N`, at most `kappa N` values
  `z_i` of the stretch with `i >= n` agree. And for every `c > 0`
  there are `delta > 0` and `X_0` such that every such stretch has at
  least `N/20` values that lie in U, are pd of depth one and disagree
  at every offset.
- **(c), the finite setting.** Let `n >= 2` and `P = 3^n`. A **list**
  is a sequence of n integers `a_0, ..., a_(n-1)`, each at least `-1`,
  with partial sums `A_j`. **Labels** for a list are `b_0, ..., b_n`
  in `{0, 1, 2}` with `e_i = a_i + b_i - b_(i+1) >= 1` for every i.
  With them `S_i = e_0 + ... + e_(i-1)`, `D = 2^(A_n)`, and the
  **chart** is the positive integer
  `C = sum over i < n of 3^(n-1-i) 2^(A_i + 2 - b_i)`. For a past list
  `a^-` and a future list `a^+`, E is the largest `|A_j - j alpha|`
  over both lists and `0 <= j <= n`. An integer w with `1 <= w <= P`
  **passes** when there are labels on both lists, a **witness**, with
  `b^-_n = b^+_0`, `v2(w) = 2 - b^-_n`, `D_- w = C^- (mod P)` and
  `P w + C^+ = 0 (mod D_+)`.
- **(c1), one difference.** Let r and s be powers of 2, each at least
  1, and d an integer. Put `C_0 = (4/3) n P 2^E`,
  `M = min(D_-, D_+)`, `K = s D_- - r P` and `J = |K| + s C_0/P`. Then
  K is not 0, the integers w that pass with a witness having
  `r C^+ - s C^- = d` number at most `(1 + 2J/M)(1 + s C_0/|K|)`, and
  `|K| > r P / (1040 n^(13.3))`. So for every `eta > 0` there are
  `eps > 0` and `n_0` such that this number is at most `P^eta`
  whenever `n >= n_0`, `E <= eps n` and `log2(r s) <= eps n`, for
  every d.
- **(c2), few disagreements.** Put
  `gamma = (H2(1/10) + 3/10)/alpha = 0.48518220...`. For every
  `eta > 0` there are `eps > 0` and `n_0` such that, for `n >= n_0`
  and `E <= eps n`, at most `P^(gamma + eta)` integers w pass with a
  witness for which some integer k has `S^+_i - S^-_i = k` for all but
  at most `n/10` indices `0 <= i < n`.
- **(c3), a control.** For every `n >= 6` there is a real `phi` in
  `[0, 1)` such that the list
  `a_i = floor(phi + (i+1) alpha) - floor(phi + i alpha)` has
  `D = 2^(A_n) > P`, and for it at least `2^(133 n/120 - 136)`
  distinct rationals `w = C/(D - P)`, with C the chart of labels with
  `b_0 = b_n = 2`, satisfy `1 <= w <= P`, have an odd numerator and a
  denominator prime to 6, and satisfy `D w - C = P w`. With this list
  as past and as future and the same labels on both, these w satisfy
  the two congruences of (c) in the rings of rationals with
  denominator prime to 3 and to 2, with `C^+ - C^- = 0` and
  `S^+_i = S^-_i` for every i. So the bounds of (c1) and (c2) fail for
  rational w.

No threshold `delta`, `X_0`, `eps` or `n_0` is computed.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
review under the verification rules has been filed, and no Lean
declaration covers the claim. The statements come from a working text.
The author of this page derived every step on the
[proof page](_proof.md) from that text and from the reports of two
second readers, and wrote the [evidence program](evidence/main.py).
The claim rests on the following.

- **One claim of the corpus.**
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) gives |log2 3 - p/q| > 1/(360 q^(14.3)) for all integers p and q >= 1]].
  It is used through Lemma 9.1 of the proof page, a lower bound for
  `|2^h - 3^n|`, in four places: the bound for `|K|` in clause (c1);
  clause (c2), which uses clause (c1); clause (b2), which uses clause
  (c2); and clause (c3) for `n >= 65`. L328 is a derivation from
  [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition, a published lower bound for integer combinations of 1, ln 2 and ln 3]],
  which the library holds at read status claims checked, proof not
  verified; L328's tier does not certify Rhin's proof. So these four
  uses are conditional on Rhin's Proposition as published. The count
  `(1 + 2J/M)(1 + s C_0/|K|)` of clause (c1), clause (a) and clause
  (b1) do not use it.
- **Three exact finite computations**, which the evidence program
  reruns. For clause (b1): on each of the 121 phase cells of length
  120, a weighted count of lists of triples is below `2^67`; the
  largest value is `2^66.2378...`, on one cell only. For clause (c3):
  on each of the 121 cells there are more than `2^133` label lists
  with both end labels 1, the least number being
  12527248470280220602622019860835545288547; and
  `2^(ceil(n alpha)) - 3^n >= 8n/3` for `6 <= n <= 64`, with two
  integer comparisons that carry the range from 65 on.
- **No other claim.** The proof page proves the facts about the
  envelope that it needs; they are also Lemmas 2 and 3 of
  [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0)]].
  It proves again, in the form it needs, the lemmas on labels and on
  phases of
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1), whose method it follows]].
  It does not use the published Subspace theorem on which L13504
  rests.

**Who read it.** Two second readers read the working text and judged
that its statements stand. The first was a second session of the same
model family as the text's author. The second was a model of another
family; it fixed its verdict before it opened the first reader's
report, and that report changed nothing. Both recomputed the weighted
count of clause (b1) with programs of their own. Neither reading was a
review under the verification rules: no reviewer was charged with this
page, and no record is filed. They give no tier, and none is claimed
beyond tier 0.

**Where the statement differs from what the readers read.** The
statement field follows the second reader's statement of the result,
with three changes, each derived on the proof page.

- Clause (a) has the constants 35 and 27 where the working text has 37
  and 32. The second reader derived 35 and 27. The proof page gives
  `2N <= 35 D_0 + 3 log2(X + 1) + 5K + 24`; the statement keeps 27.
  Clause (a) is stated for every orbit, with K counted inside the
  stretch, as the second reader noted.
- Clause (c1) bounds `|K|` through L328, by `r P / (1040 n^(13.3))`.
  The readers' form uses Rhin's Proposition directly, with the larger
  of `|h|` and n in place of n.
- Clause (b2) is stated with quantifiers, in two parts. The readers'
  form is the equivalence at the end of section 11 of the proof page,
  which follows from the second part.

**What the readers did not check, so that it is not claimed.** Rhin's
proof. The working text's table of small cases beyond its first row,
and its section on averages over translations of one residue set:
neither is in the claim. No hypothesis of clauses (b1) and (b2) can be
tested on a known orbit.

**What it says.** L13504 counts endpoints in bands of width eight and
excludes a stay of length `X^sigma` almost wholly in such bands only
for `sigma` above 0.6204. Clause (a) is an inequality with no
exponent: on any orbit, a stretch with few values outside the bands
has about two fifths of its values pd of depth at most 6, up to a term
`3 log2(X + 1)`. An orbit with H1 has only finitely many such values,
so its stretches with at most a twentieth of their values outside the
bands have length `O(log X)`. Clauses (b1) and (b2) concern any orbit
with distinct values: a stretch of about `sqrt(X)` values almost
wholly in the bands holds a fixed share of values that are pd of depth
one, and at least `N/20` of them disagree at every offset. Clause (c)
is the finite count behind (b2): the integers that can sit at the
middle of a path of 2n steps, by what the n steps before and the n
steps after impose.

**What must not be concluded.**

- **Not L527.** Clause (a) excludes one pattern of slow growth for an
  orbit with H1. It does not exclude a divergent orbit with H1. No
  divergent orbit is known, with or without H1.
- **Nothing is excluded without H1.** Clauses (b1) and (b2) say what a
  stretch of about `sqrt(X)` distinct values almost wholly in bands of
  width eight must contain. They do not exclude it, and L13504's
  exponent 0.6204 at width eight is not improved for orbits without
  H1.
- **Not L528, and no conjunct of it.** The values that clause (b1)
  finds are pd of bounded depth, which is the pattern that
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the open claim on bounded-depth subsequences of a divergent orbit]],
  would exclude; the corpus has no reduction of L528 to this.
- **Nothing at an explicit size** in clauses (b1), (b2), (c1) and
  (c2): no threshold is computed. Clause (a) is explicit, but `K_0` is
  not computable from H1.
- **Not for rationals.** Clause (c3) shows that the counts of (c1) and
  (c2) fail when w is allowed to be rational.
- **Not unconditional.** The four uses of L328 are conditional on
  Rhin's Proposition as published.

**Relation to the corpus.** A search of the corpus was made on
2026-12-04, over the ledger `wiki/lemmas.md`, the pages under
`wiki/theory/` and `wiki/research/`, and the library's cards. The
terms were: "band system", "bands of width", "width eight",
"eightfold", "8 L_j", "[L, 8L)", "pd of depth one", "depth-one pd",
"depth exactly one", "passing midpoint", "disagree at", "35 D_0",
"37 D_0", and the decimals 0.05853 and 0.48518. It found the
following.

- The only claims on band systems are
  [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1), for bands of width four]],
  and L13504, for width five and eight. Neither has a hypothesis on
  depths. No claim bounds a stay in bands of width eight below the
  exponent 0.6204, with or without H1.
- [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0) bounds a run of consecutive values at most X of a divergent orbit with H1 by X^(0.5768... + o(1))]].
  It has no bands. Clause (a) has bands and gives a logarithm; neither
  claim contains the other.
- The hits for "pd of depth one" and "depth-one pd" in the ledger are
  L4271, L4349, L4827, L4842 and L4953. They concern single pd values
  of depth one in other constructions. No claim counts the pd values
  of depth one of a stretch.
- In the library these terms occur on one card only, that of the
  published Subspace theorem, where it names L13504 as a consumer.
- The research pages on these statements are
  [[research/g2_divergence/band_residence/_index|the folder on residence in bands, which reports the working text behind this claim and what it leaves]].

**Relation to the literature.** No search of the literature was made
for this claim, and the second reader lists the comparison with the
literature among the things it did not check. So nothing is said here
about whether these statements are in print. The nearest results that
the corpus has read are those named on L13504's card.

**How to verify.** Read the [proof page](_proof.md): clause (a) is its
section 2, clause (b1) its sections 3 to 8, clause (c) its sections 9,
10 and 12, and clause (b2) its section 11. The three steps marked
Certificate are finite computations. Then rerun the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence/main.py

The full run takes well under a minute. It recomputes the three
certificates, compares the recursion behind the weighted count with an
enumeration from the definitions on every cell of every length up to
8, encloses the constants, tests clause (a) and the two steps of its
proof on stretches of orbits that reach 1, and runs controls. The
[evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No gap is known in the proof as written. These things stay on record.

- [ ] The claim stands at tier 0 until an independent review of this
  text is filed.
- [ ] Four uses are conditional on Rhin's Proposition as published,
  through L328.
- [ ] The thresholds of clauses (b1), (b2), (c1) and (c2) are not
  computed.
- [ ] Without H1 the corpus has no proof that a stretch of about
  `sqrt(X)` distinct values almost wholly in bands of width eight does
  not exist; the search above found none. By clause (b2) it would be
  enough to bound below `sqrt(P)` the integers that pass with a
  witness that disagrees at every offset.
  [[research/g2_divergence/band_residence/h1_and_depth_one_visits|A research page states that count with the tests that a pd value of depth one adds, as a report]],
  and
  [[research/g2_divergence/band_residence/count_of_centers|another reports what is known about it]].
