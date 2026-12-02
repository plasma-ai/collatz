---
name: theory/g2_divergence/L13538_odd_count_horizon_criterion
desc: |
  Count the starts below 2^h that have at least tau h odd terms among
  their first L h. If the count is o(2^h) along one sequence, for a
  threshold tau below (3/5)(L - 1), or below kappa + (3/5)(L - 2 kappa)
  at a horizon L past 2 kappa = 4.82, every orbit reaches 1. The same
  follows from a bound for the mixed mass with a loss below an explicit
  allowance, such as M(3419/2000, 21, 1/20) or M(17/16, 6, 1/256).
  These two clauses rest on L13522. With no hypothesis: past the
  horizon 2 kappa, a bound that holds on every set of 2^h consecutive
  integers has a loss above the allowance at every tilt, by
  (2/5)(L - 2 kappa) log2 z.
tags: []
sources: []
id: L13538
statement: |
  T is the shortcut map on the integers: T(n) = n/2 for even n and
  (3n + 1)/2 for odd n. For q >= 0, a_q(n) is the number of odd terms
  among n, T(n), ..., T^(q-1)(n). Put kappa = 1/(2 - log2 3) =
  2.40942... and, for real z > 1, D(z) = log2((1 + z)/2). For real
  L >= 1 and an integer h >= 1 write q_h = floor(L h). (a) Let L >= 1
  and tau be real, with tau < (3/5)(L - 1), or with L > 2 kappa and
  tau < kappa + (3/5)(L - 2 kappa). If the number of integers
  1 <= n < 2^h with a_(q_h)(n) >= tau h is o(2^h) along one sequence
  of integers h tending to infinity, then every positive orbit of T
  reaches 1. (b) For z > 1, L >= 1 and eps >= 0, let M(z, L, eps) be
  the statement that there is a constant C with
  sum over 0 <= n < 2^h of z^(a_(q_h)(n)) <=
  C h^C 2^((1 + eps + L D(z)) h) for every h >= 1. If M(z, L, eps)
  holds with eps < (3/5)(L - 1) log2 z - L D(z), or with L > 2 kappa
  and eps < (kappa + (3/5)(L - 2 kappa)) log2 z - L D(z), then every
  positive orbit of T reaches 1. The first condition holds at
  (z, L, eps) = (3419/2000, 21, 1/20) and the second at
  (17/16, 6, 1/256). (c) For every z > 1, L > 2 kappa and eta > 0, and
  every large h, there is a set of 2^h consecutive positive integers
  on which the sum of z^(a_(q_h)(n)) is at least
  2^((1 - eta) h) z^((L - kappa) h). So a bound as in (b) that holds,
  with one constant, on every set of 2^h consecutive positive integers
  has eps >= L (log2 z - D(z)) - kappa log2 z. This exceeds the second
  allowance of (b) by (2/5)(L - 2 kappa) log2 z and the first by
  ((2/5) L + 3/5 - kappa) log2 z, and both differences are positive.
  Clauses (a) and (b) use L13522; clause (c) does not. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13522, L13523]
created: 2026-12-02T10:21:48Z
updated: 2026-12-02T10:22:44Z
---

# theory/g2_divergence/L13538_odd_count_horizon_criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence/_index|evidence/]]: Exact checks for the criterion by odd counts at a horizon: the
constants and the two examples of allowances, the floor 7 and the
size inequality on every start below 20000, the lift and the run of
odd terms on boxes, and one small instance of the family of starts
that merge. The clauses themselves cannot be tested.

***

## Statement

`T(n) = n/2` for even n and `T(n) = (3n + 1)/2` for odd n, on the
integers. For `q >= 0`, `a_q(n)` is the number of odd terms among
`n, T(n), ..., T^(q-1)(n)`. Write `beta = log2 3`,
`kappa = 1/(2 - beta) = 2.40942...` and, for real `z > 1`,
`D(z) = log2((1 + z)/2)`. A *horizon* is a real `L >= 1`; for an
integer `h >= 1` put `q_h = floor(L h)`.

**The count and the mass.** For a real `tau`,

    N(h) = #{ 1 <= n < 2^h : a_(q_h)(n) >= tau h }.

For `z > 1` and `eps >= 0`, `M(z, L, eps)` is the statement: there is a
constant C with

    sum over 0 <= n < 2^h of z^(a_(q_h)(n))  <=  C h^C 2^((1 + eps + L D(z)) h)

for every `h >= 1`. Independent fair letters would give
`2^h ((1 + z)/2)^(q_h)`; the right side is `C h^C 2^(eps h)` times
that, up to the factor `((1 + z)/2)^(L h - q_h)`, which lies between 1
and `(1 + z)/2`. This is the estimate of the
[[research/g1_tower/mixed_mass_past_bit_length/_index|research page on the mixed mass]],
with `floor(L h)` where that page takes `L h` an integer.

**Claim.**

- **(a)** Let `tau < (3/5)(L - 1)`, or let `L > 2 kappa` and
  `tau < kappa + (3/5)(L - 2 kappa)`. If `N(h_j) = o(2^(h_j))` along
  one sequence `h_j -> infinity`, then every positive orbit of T
  reaches 1.
- **(b)** If `M(z, L, eps)` holds with

      eps < (3/5)(L - 1) log2 z - L D(z),

  or with `L > 2 kappa` and

      eps < (kappa + (3/5)(L - 2 kappa)) log2 z - L D(z),

  then every positive orbit of T reaches 1. Call the two right sides
  the first and the second *allowance*. The first is above `1/20` at
  `(z, L) = (3419/2000, 21)`, where it is `0.0843...`. The second is
  above `1/256` at `(z, L) = (17/16, 6)`, where it is `0.00635...`.

- **(c)** Let `z > 1`, `L > 2 kappa` and `eta > 0`. For every large h
  there is a set of `2^h` consecutive positive integers on which the
  sum of `z^(a_(q_h)(n))` is at least
  `2^((1 - eta) h) z^((L - kappa) h)`. So a bound of the form of (b)
  that holds, with one constant, on every set of `2^h` consecutive
  positive integers has

      eps >= L (log2 z - D(z)) - kappa log2 z.

  This floor exceeds the second allowance by
  `(2/5)(L - 2 kappa) log2 z` and the first by
  `((2/5) L + 3/5 - kappa) log2 z`. Both are positive for
  `L > 2 kappa`. At `(z, L) = (17/16, 6)` the floor is `0.0476...`
  against the allowance `0.00635...`.

Clauses (a) and (b) use
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0)]].
Clause (c) does not.

By
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2)]]
the conclusion of (a) and (b) is the three statements L526, L527 and
L528 together;
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25 (tier 1)]]
passes between the shortcut map and the ordinary one.

**Where the hypotheses can hold.** On the typical path used in the
proof, the l-th odd term comes at the time `2l + o(h)`, for every l up
to `kappa h - o(h)`. So for `tau < min(L/2, kappa)` about a quarter of
the starts below `2^h` are counted, and the hypothesis of (a) fails.
In particular the first case is empty for `L <= 5`, where
`(3/5)(L - 1) < kappa`; and whenever it applies with `L > 2 kappa`,
the second case applies with a threshold larger by `3/5 - kappa/5`.
The first case is kept for its proof, which uses no descent. A start
that comes down by the typical path and then turns in the cycle of 1
has about `(L/2) h` odd terms among its first `L h`. So what the claim
offers is the window `L/2 < tau < kappa + (3/5)(L - 2 kappa)`, of
width `(L - 2 kappa)/10`, at the horizons `L > 2 kappa`.

## Proof

**The count used.** Put `D_0 = 2^(2^(2^163))`. L13522: for every
positive integer t not divisible by 3 and every real `X >= D_0 t`,
at least `X/(t^(25/11) D_0)` odd integers x with `X/32 <= x < X` reach
the odd part of t under the accelerated map, hence under T. Only the
count is used; the bound for the values along the paths is not.

**Three facts on orbits.**

- *Residues.* If x is odd then `3x + 1 = 1 mod 3`, and halving keeps a
  number prime to 3 prime to 3. So after the first odd term of an
  orbit no term is divisible by 3.
- *The floor 7.* The integers 1 to 6 reach 1: the cycle of 1 is
  `1 -> 2 -> 1`, and `4 -> 2`, `3 -> 5 -> 8 -> 4`, `6 -> 3`. So an
  orbit that does not reach 1 has every term at least 7.
- *The size.* If `v >= 7` is odd then `T(v) = v (3 + 1/v)/2 <= (22/7) v/2`.
  So if the terms `T^i(y)`, `0 <= i < r`, are all at least 7 and `a'`
  of them are odd, then `T^r(y) <= y (22/7)^(a') 2^(-r)`. Since
  `22^3 = 10648 < 10976 = 32 * 7^3`, `log2(22/7) < 5/3`. If moreover
  `T^r(y) >= 1`, then

      a' >= (3/5)(r - log2 y).                                      (1)

**Reduction of (a).** Suppose some positive orbit does not reach 1. It
has an odd term, since halving alone decreases, and a later odd term
t, which by the first fact is not divisible by 3. This t does not
reach 1. Fix it, before any h is chosen, and put
`c = t^(-25/11)/D_0 > 0`. For every
h with `2^h >= D_0 t`, L13522 with `X = 2^h` gives a set `P_h` of at
least `c 2^h` odd x with `2^(h-5) <= x < 2^h` that reach t. None of
them reaches 1. By the second fact every term of the orbit of such an
x is at least 7. We show that, for large h, at least `(c/2) 2^h` of
them have `a_(q_h)(x) >= tau h`. Then `N(h) >= (c/2) 2^h` for every
large h, against the hypothesis.

**Clause (a), first case.** Take `x` in `P_h`, `y = x` and `r = q_h`
in (1): `a_(q_h)(x) >= (3/5)(q_h - h) >= (3/5)((L - 1) h - 1)`. For
`tau < (3/5)(L - 1)` this is at least `tau h` for large h, for every x
of `P_h`.

**The typical path.** Section 1 of the proof of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]],
display (2): for every small fixed `eps' > 0` there are `delta > 0`
and a constant `C_1` such that, outside `O(2^((1 - delta) B))` of the
odd starts x of B bits, there is an index `p_0` with

    | p_0 - kappa B | <= C_1 eps' B,      b(y_(p_0)) <= 2 eps' B,
    y_i >= 2^(eps' B/2)  for 0 <= i <= p_0,

where `y_0 = x, y_1, ...` are the odd terms of the orbit of x in
order and `b` is the bit length. Let s be the time of `y_(p_0)` in the
T-orbit: `T^s(x) = y_(p_0)` and `a_s(x) = p_0`. By display (4) of that
proof,

    y_(p_0) = x 3^(p_0) 2^(-s) prod over i < p_0 of (1 + 1/(3 y_i)),

and the product is at most `exp(p_0 2^(-eps' B/2)) <= 2` for large B.
Since `y_(p_0) >= 1` and `x < 2^B`, `2^s <= 2^(B+1) 3^(p_0)`, so

    s <= B + 1 + beta p_0 <= (1 + beta kappa) B + C_2 eps' B = 2 kappa B + C_2 eps' B,   (2)

because `1 + beta kappa = 2 kappa`.

**Clause (a), second case.** Let `L > 2 kappa` and
`tau < kappa + (3/5)(L - 2 kappa)`. The x of `P_h` are odd and have
between `h - 4` and h bits. Remove from `P_h` the exceptional starts
of the typical path at each of these five bit lengths: at most
`O(2^((1 - delta) h))` in all, fewer than `(c/2) 2^h` for large h. Let
x remain, with B bits. By (2), `s <= 2 kappa h + C_2 eps' h < q_h` for
`eps'` small and h large. Apply (1) to `y = y_(p_0)` and `r = q_h - s`:
the terms are at least 7, so

    a_(q_h)(x) = p_0 + a' >= p_0 + (3/5)(q_h - s - 2 eps' B).

With `s <= B + 1 + beta p_0` this is at least
`(1 - (3/5) beta) p_0 + (3/5)(L h - B) - 2 - (6/5) eps' B`. Here
`1 - (3/5) beta > 0`, so `p_0 >= (kappa - C_1 eps') B` gives

    a_(q_h)(x) >= (3/5) L h + (kappa - (3/5)(1 + beta kappa)) B - C_3 eps' h - 2
               = (3/5) L h - (kappa/5) B - C_3 eps' h - 2
               >= (kappa + (3/5)(L - 2 kappa)) h - C_3 eps' h - 2,

since `B <= h` and `(3/5) L - kappa/5 = kappa + (3/5)(L - 2 kappa)`.
Choose `eps'` with `C_3 eps' < kappa + (3/5)(L - 2 kappa) - tau`. Then
`a_(q_h)(x) >= tau h` for large h, for at least `(c/2) 2^h` starts.
This proves (a). ∎

**Clause (b).** Each n with `a_(q_h)(n) >= tau h` contributes at least
`z^(tau h)` to the sum. So `M(z, L, eps)` gives

    N(h) <= C h^C 2^((1 + eps + L D(z) - tau log2 z) h).

Under the first condition choose `tau < (3/5)(L - 1)` with
`eps + L D(z) < tau log2 z`; under the second, `tau < kappa + (3/5)(L - 2 kappa)`
with the same inequality. Then `N(h) = o(2^h)` and (a) applies.

*The two examples.* At `z = 3419/2000`, `L = 21`: the first allowance
is `12 log2 z - 21 D(z)`. With `m = (1 + z)/2 = 5419/4000`, the exact
inequality `z^144 > 2 m^252` gives `12 log2 z - 21 D(z) > 1/12`, above
`1/20`. At `z = 17/16`, `L = 6`: the second allowance is
`(kappa + (3/5)(6 - 2 kappa)) log2(17/16) - 6 log2(33/32) = 0.00635...`,
above `1/256 = 0.0039...`; the evidence encloses it. ∎

**Clause (c).** Fix `z > 1`, `L > 2 kappa`, `eta > 0`, and a small
`eps' > 0`. Take the odd starts n of exactly h bits; there are
`2^(h-2)` of them. Outside `O(2^((1 - delta) h))` of them the typical
path gives `p_0`, the value `y = y_(p_0)` and its time s, with
`p_0 >= (kappa - C_1 eps') h`, `y < 2^(2 eps' h)` and, by (2),
`s <= (2 kappa + C_2 eps') h`. The triples `(s, y, p_0)` number at most
`C_4 h^2 2^(2 eps' h)`. So, for large h, a set G of at least
`2^(h - 3 - 2 eps' h)/(C_4 h^2)` of these starts shares one triple
`(s, y, a)`, with `a = p_0`.

*The lift.* For integers n, K and `s >= 0`:
`T^s(n + 2^s K) = T^s(n) + 3^(a_s(n)) K`, and the first s terms of the
two orbits have the same parities. This is an induction on s: if
`T^i(n + 2^s K) = T^i(n) + 3^(a_i(n)) 2^(s-i) K` with `i < s`, the two
values have the same parity, and one step of either kind keeps the
form.

*The run.* If `w = -1 mod 2^r` with `r >= 1`, then w is odd and
`T(w) = (3w + 1)/2 = -1 mod 2^(r-1)`. So the terms
`w, T(w), ..., T^(r-1)(w)` are odd.

Put `r = q_h - s`, positive for `eps'` small and h large, and choose
an integer `0 <= K < 2^r` with `y + 3^a K = -1 mod 2^r`. For n in G,
the start `n' = n + 2^s K` has `a_s(n') = a` and
`T^s(n') = y + 3^a K`, whose next r terms are odd. So

    a_(q_h)(n') = a + q_h - s >= (L - kappa) h - C_5 eps' h - 1.

The starts `n'`, for n in G, lie in the set
`{2^s K + 1, ..., 2^s K + 2^h}` of `2^h` consecutive positive
integers. On it the sum is at least

    #G z^((L - kappa - C_5 eps') h - 1) >= 2^((1 - eta) h) z^((L - kappa) h)

for `eps'` small against `eta` and h large.

*The floor.* A bound `C h^C 2^((1 + eps + L D(z)) h)` on every such
set therefore has `1 + eps + L D(z) >= 1 - eta + (L - kappa) log2 z`
for every `eta > 0`, which is the stated inequality. Subtracting the
second allowance leaves
`(L - 2 kappa - (3/5)(L - 2 kappa)) log2 z = (2/5)(L - 2 kappa) log2 z`.
Subtracting the first leaves
`(L - kappa - (3/5)(L - 1)) log2 z = ((2/5) L + 3/5 - kappa) log2 z`,
positive for `L > (5 kappa - 3)/2 = 4.52...`, hence for
`L > 2 kappa = 4.81...`. ∎

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and
no Lean declaration covers the claim.

- **Clauses (a) and (b) rest on L13522**, through its count alone. That
  claim is tier 0: its Lean file was checked against a public
  development outside the corpus's Lean tree, and nothing in it is
  below `X = D_0 t`. The same count, in the form of Lau's Theorem 1.3
  for the ordinary map, is what clauses (a) and (b) of
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 (tier 0)]]
  rest on. This claim is that criterion with another count: odd terms
  at a horizon, where L13524 counts witnesses that stay above a value.
- **The second cases of (a) and (b), and clause (c), use L13523 through
  section 1 of its proof**: the descent of a typical path, displays (2)
  and (4). That section is proved there from the bijection of parity
  words and does not use L13523's hypotheses on slopes. The time bound
  (2) of this proof is derived here from those two displays.
- **Clause (c) restates, with its proof, a limit recorded on the
  research page**, "Starts that merge": the page gives the family and
  the floor, and this claim adds the comparison with the allowances.
- **Where the statement comes from.** The implication at the horizon
  21 and its sharper form at every horizon past `2 kappa` were derived
  on 2 December 2026 in two independent sessions of the outside model
  `gpt-6.2-astra`, each a proposal and not a proof page. A reading of
  those proposals by Claude Fable 5.2 proved the implication again; it
  is not a filed review. The proof above was written afresh by the
  page's author, also Claude Fable 5.2, who read of that work only the
  reading's own proof, once; it agrees with clause (b) at the horizon
  21 and with the floor of clause (c).
- **One adversarial reading of this page.** On 2 December 2026 a
  session of `gpt-6.2-astra` read the card, the proof and the evidence
  program, with programs of its own. It found one error in the proof
  of (a): the cycle of 1 under the shortcut map was misstated. The
  statement was not affected, and the proof here has the correction.
  It found the use of L13522, the two clocks of the descent, clause
  (b) with both examples and clause (c) to stand, and it asked for the
  qualifications that "What it does not give" now carries. That reader
  is independent of the page's author by model family, and not of the
  two outside derivations. No record of the reading is filed, so it
  gives no tier.

**What it says.** A divergent orbit or a second cycle would put a
fixed positive share of the starts below `2^h` on paths that never go
below 7. All but a few of those paths have more odd terms than a path
that comes down and then turns in the cycle of 1: at the horizon L, at
least about `(kappa + (3/5)(L - 2 kappa)) h` against `(L/2) h`, a
difference of `(L - 2 kappa) h/10`. So it is enough to show that few
starts have that many odd terms, and a weighted sum does it when its
loss is small. At the horizon 5 the threshold is `2.5181... h`: few
starts with `a_(5h)(n) >= 2.51 h` would be enough.

**What it does not give.**

- **No bound with a sufficient loss is proved, at any horizon.** Bounds
  with a larger loss exist: `a_q <= q` gives `M(z, L, eps)` with
  `eps = L (log2 z - D(z))` at every horizon, and
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
  proves two estimates at the tilt `8/5`, at the horizons `133/100` and
  `181/100`, on every interval. By clause (c) no estimate that holds on
  every interval can serve past `2 kappa`, at any tilt: a proof must
  use that the interval is the first one, or a family of intervals
  that holds it. At horizons up to `2 kappa` the hypotheses cannot
  hold at all, as said under the claim.
- **No converse.** If every orbit reaches 1, the starts that come down
  by the typical path reach a value of at most `2 eps' h` bits, and
  nothing on file bounds, on the scale of h, the time those values
  then need. So the hypotheses of (a) and (b) are not known to follow
  from the conjecture. The reading named above sketches a converse for
  the count at `tau > L/2`, conditional on a timed theorem on fixed
  targets from a preprint that
  [[theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525 (tier 0)]]
  also uses. It is not derived here and is not part of the claim.
- **Not a statement about one orbit.** The hypotheses count starts.
  They exclude no explicit orbit and bound no cycle.
- **The constant `3/5` is not sharp.** It stands for `1/log2(22/7)`,
  and for large values the true rate is `1/log2 3`. A sharper constant
  widens the allowances a little and changes nothing in clause (c)'s
  comparison beyond its factor.

**How to verify.** Read the proof with the statement of L13522 and
section 1 of the proof of L13523. Then rerun the evidence from the
repository root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence/main.py

## Roadmap

Open: either hypothesis, at any horizon. By clause (c) the missing
estimate is one that tells the interval `[0, 2^h)` from the others;
the
[[research/g1_tower/mixed_mass_past_bit_length/_index|research page]]
records the one line on file that does, the endpoint after h steps.
