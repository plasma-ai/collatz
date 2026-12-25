---
name: theory/g1_tower/L15009_clearance_rate_quadratic_residence
desc: |
  On a divergent H1 orbit, if the stretch after each late pd anchor is at
  most (1-a)/a times the next pd depth, the residence exponent is at most
  g(a); below the ratio mu* = 1.2141918675... it is below 1/2. No
  Subspace input and no height hypothesis. The ratio is the weight of
  L13495's remark: the hop forces H1_mu. H1 itself gives only the ratio
  3/2, so the quadratic statement stays open.
tags: []
sources: []
id: L15009
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, let n >= 1, x_t = T^t(n) for t >= 0, log2 the
  logarithm to base 2, and d_t = v2(x_t + 1). For real mu > 0 call a
  time t mu-dominated when mu d_t >= mu d_(t+h) - h for every integer
  h >= 0; a pd time is a 3/2-dominated time. The orbit satisfies H1_mu
  when for every integer V >= 0 there is K such that every mu-dominated
  time t >= K has d_t > V; H1 is H1_(3/2). It is divergent when
  x_t -> infinity. For a divergent orbit and real X >= 1, R_n(X)
  is the largest integer N >= 0 such that x_s, ..., x_(s+N-1) are
  all at most X for some s >= 0. An anchor is a time t with d_t >= 1 and either t = 0 or
  x_(t-1) even; the pd anchors, the anchors that are pd times, are
  c_0 < c_1 < ...; put b_r = d_(c_r), G_r = c_(r+1) - c_r - b_r and
  Q_r = 3 b_(r+1) - 2 G_r. Put alpha = log2 3, p = 1/alpha,
  H2(z) = -z log2 z - (1-z) log2(1-z),
  g(f) = (1-f) H2((p-f)/(1-f)) for 0 <= f < p, f* the root of
  g(f) = 1/2 in (2/5, 1/2), f* = 0.4516320444..., and
  mu* = 1/f* - 1 = 1.2141918675....
  (a) On every orbit, for every real mu > 0, every r >= 0 and every
  mu-dominated time t with c_r <= t < c_(r+1),
  (1 + mu) d_t >= mu b_(r+1) - G_r.
  (b) If the orbit satisfies H1 and
  limsup_(r -> infinity) G_r/b_(r+1) < mu, then it satisfies H1_mu.
  (c) If the orbit is divergent, satisfies H1 and
  limsup_(r -> infinity) G_r/b_(r+1) <= (1-a)/a for some a in
  [2/5, p), then limsup_(X -> infinity) log2 R_n(X)/log2 X <= g(a).
  (d) If the orbit is divergent, satisfies H1 and
  limsup_(r -> infinity) G_r/b_(r+1) < mu*, equivalently
  liminf_(r -> infinity) Q_r/b_(r+1) > 3 - 2 mu* = 0.5716162648...,
  then there are delta > 0 and X_0 such that R_n(X) <= X^(1/2 - delta)
  for every real X >= X_0; so R_n(X)/sqrt(X) -> 0. delta depends only
  on the limsup and is explicit in any upper bound for it below mu*;
  X_0 depends on the orbit and is not effective. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13495
  - L577
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/L15009_clearance_rate_quadratic_residence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_proof|_proof]]: A mu-dominated time in a pd hop sees the next pd anchor,
so (1 + mu) d_t >= mu b_(r+1) - G_r; a clearance rate therefore
forces H1_mu, and the remark of L13495 turns H1_mu into an exponent.

[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence/_index|evidence/]]: Certified constants and the hop inequality on real orbits.

***

**A linear lower rate on the clearance at pd anchors bounds the
residence exponent of a divergent H1 orbit by an explicit entropy, and
pushes it below 1/2 once the rate passes a fixed threshold, with no
Subspace input and no hypothesis on heights.**

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2`
for odd x, on the positive integers. Fix `n >= 1`, write
`x_t = T^t(n)`, and put `d_t = v2(x_t + 1)`, the checkpoint depth.

For a real weight `mu > 0`, a time t is **mu-dominated** when

    mu d_t >= mu d_(t+h) - h    for every integer h >= 0.

At `mu = 3/2` these are the present-dominated (pd) times of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which fixes pd times and the tending horn H1]].
The orbit satisfies **H1_mu** when for every integer `V >= 0` there is
K such that every mu-dominated time `t >= K` has `d_t > V`; H1 is
H1_(3/2). The orbit is **divergent** when `x_t -> infinity`.
For a divergent orbit and real `X >= 1`, let `R_n(X)` be the
greatest integer `N >= 0` such that `x_s, ..., x_(s+N-1)` are
all at most X for some `s >= 0`. Since the sites are distinct,
`R_n(X) <= floor(X)`.

An **anchor** is a time t with `d_t >= 1` and either `t = 0` or
`x_(t-1)` even: the start of a maximal odd run, as in
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577, the anchor-clearance reduction]].
The **pd anchors** are the anchors that are pd times,
`c_0 < c_1 < ...`. Put

    b_r = d_(c_r),    G_r = c_(r+1) - c_r - b_r,
    Q_r = 3 b_(r+1) - 2 G_r.

So `b_r` is the depth at the pd anchor `c_r`, `c_r + b_r` is the even
exit of the run that starts there, and `G_r` is the stretch from that
exit to the next pd anchor. Put `alpha = log2 3`, `p = 1/alpha`,
`H2(z) = -z log2 z - (1-z) log2(1-z)` and

    g(f) = (1 - f) H2((p - f)/(1 - f))    (0 <= f < p),

the function of the remark on the weight of the score of
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]].
Let `f*` be the root of `g(f) = 1/2` in `(2/5, 1/2)`, so
`f* = 0.4516320444...`, and put `mu* = 1/f* - 1 = 1.2141918675...`.

**Claim.**

(a) On every orbit, for every real `mu > 0`, every `r >= 0` and every
mu-dominated time t with `c_r <= t < c_(r+1)`,

    (1 + mu) d_t >= mu b_(r+1) - G_r.

(b) If the orbit satisfies H1 and
`limsup_(r -> infinity) G_r/b_(r+1) < mu`, then it satisfies H1_mu.

(c) If the orbit is divergent, satisfies H1 and
`limsup_(r -> infinity) G_r/b_(r+1) <= (1-a)/a` for some a in
`[2/5, p)`, then

    limsup_(X -> infinity) log2 R_n(X) / log2 X <= g(a).

(d) If the orbit is divergent, satisfies H1 and
`limsup_(r -> infinity) G_r/b_(r+1) < mu*`, equivalently

    liminf_(r -> infinity) Q_r / b_(r+1) > 3 - 2 mu* = 0.5716162648...,

then there are `delta > 0` and `X_0` such that
`R_n(X) <= X^(1/2 - delta)` for every real `X >= X_0`; so
`R_n(X)/sqrt(X) -> 0`. `delta` depends only on the limsup and is
explicit in any upper bound for it below `mu*`; `X_0` depends on the
orbit and is not effective.

## What it says

Clause (a) holds on every orbit. A mu-dominated time inside a pd hop
must not be beaten by the next pd anchor, which lies at most
`d_t + G_r` steps ahead. Clause (b) turns this into a transfer: on an
H1 orbit, an upper bound for `limsup G_r/b_(r+1)` gives the horn H1 at
every weight above that bound. Clauses (c) and (d) feed that into the
remark on the weight of the score of L13495, whose hypothesis is H1_mu.

The hypothesis reads in the clearance coordinates of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453, which proves Q_r > 0 for late successive pd anchors on an H1 orbit]].
That fact gives `limsup G_r/b_(r+1) <= 3/2` on every H1 orbit, so (c)
at `a = 2/5` is the exponent `s* = g(2/5) = 0.5768506779...` of
L13495(a). As the ratio falls from 3/2 the bound `g(a)` falls with it.
At ratio 1, that is `a = 1/2`, it is `g(1/2) = 0.4147697251...`. It
crosses 1/2 at the ratio `mu*`. For comparison,
[[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633(b)]]
proves the exponent `5711/10000` for every divergent H1 orbit, through
the finite-place Subspace theorem. The bound here is below that one
exactly when the ratio is below `(1 - a_1)/a_1 = 1.4743259872...`,
where `g(a_1) = 5711/10000` and `a_1 = 0.4041504656...`.

## What it does not give

It does not prove the quadratic statement for H1 orbits. H1 gives
only the ratio 3/2, and the threshold `mu*` lies
`3/2 - mu* = 0.2858081324...` below it. In clearance terms, H1 gives
`liminf Q_r/b_(r+1) >= 0` and (d) needs more than
`0.5716162648...`. No orbit satisfying H1 is known, so no orbit is
known to which (b), (c) or (d) applies; an orbit that reaches 1 meets
the rate hypothesis at ratio 1 on its final cycle, but not H1. No
divergent orbit is known at all, and the claim moves nothing toward
L527. The hypothesis is a growth condition on a hypothetical H1
orbit. It is not the demand rate law that L527's roadmap asks for,
which would have to be derived from H1.

H1 for words does not force a ratio below 3/2. The word in the proof
of L1453 has pd anchors of depths `b_(i+1) = b_i^3` and stretches
`G_i = (3 b_(i+1) - b_i)/2`. It satisfies H1 as a word, and
`G_i/b_(i+1)` tends to 3/2. The formal word of section 9 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495's proof page]]
also satisfies H1 as a word, and its ratio tends to
`100 (alpha - 1)/(100 - 37 alpha) = 1.4144429...`, above `mu*`. Neither
word comes from a positive integer: L1453 records this for the first
through
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's exclusion of geometrically growing anchors]],
and L13495's proof page reports it, without deriving it, for the
second. So an argument that reads only the positions of the runs cannot
derive a ratio below `mu*` from H1. It must use that the orbit is the
orbit of an integer.

The hypothesis is on every late pd hop, not on a subsequence. The
bound concerns runs of consecutive values only. `X_0` is not
effective; `delta` is explicit once an upper bound below `mu*` for the
limsup is given. At ratios between `1.4743259872...` and 3/2 the bound
is weaker than the exponent `5711/10000` that L13633(b) proves for
every divergent H1 orbit through the finite-place Subspace theorem.

## What was on file and what is new

On file (L13690 and L13725 write `d_r` for the depth `b_r` at a pd
anchor):

- The exponent `g(1/(1 + mu))` under H1_mu and the threshold `mu*` are
  the remark on the weight of the score on
  [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495's card]],
  derived in section 7 of its proof page. That remark is stated under
  H1_mu, a hypothesis on all mu-dominated times. It does not say which
  hypothesis on the pd anchors gives H1_mu.
- [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|L13690(c2)]]
  starts from the same kind of hypothesis,
  `limsup G_r/b_(r+1) <= 709/541`, and derives the depth condition of
  L13611 at `a_0 = 541/1250` on rows with `B_i = o(N_i)`. With the
  height hypothesis of L13612 it then gets the exponent `4999/10000`
  through L13633(c.2), which rests on the finite-place Subspace theorem.
  That route needs the height hypothesis, which no claim supplies. The
  depth step alone needs neither heights nor L13653, on which
  L13690's card is conditional, and it is written for a general
  share `a_0`.
- The same rate hypothesis, in the form `limsup G_r/K_r <= 1 - a_0` with
  `K_r = G_r + b_(r+1)`, is the hypothesis of L13690(b) and of
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(c)]].
  They bound heights, times and variation with it, not residence.
- [[research/g2_divergence/band_residence/strict_saving_under_h1|A research report on the strict saving]]
  concerns rows with the depth condition at a. Step 2 of its argument
  bounds their exponent by `g(a)` without the Subspace theorem. The full
  report, under that theorem, gives `g(a) - eta(a)` with an unknown
  `eta(a) > 0` when `0 < 1 - 2 q_a < 1/sqrt 2`, where
  `q_a = (p - a)/(1 - a)`. It is a report, not a claim, and it says
  nothing about pd anchors.
- [[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589(a)]]
  is another sufficient condition for quadratic residence under H1. Its
  hypothesis is on shallow records, not on pd anchors: an upper Banach
  mean at most `368/10000` for the drops of weight 1 at depths at most
  3, or at most `6/10000` for the drops of weight `6/5` at depths below
  10. Under H1_mu at the matching weight that mean is 0, so by (b) a
  ratio below `6/5` implies the second of these conditions.

*A second route to (c) and (d).* The depth step of L13690(c2) turns the
hypothesis of (c) into the depth condition at a on rows with
`B_i = o(N_i)`, and Step 2 of the report then gives the exponent
`g(a)`. This route needs neither heights nor the Subspace theorem, so
the content of (c) and (d) was within reach of arguments on file.
Where `0 < 1 - 2 q_a < 1/sqrt(2)`, the full report strengthens
this bound to `g(a) - eta(a)`. At `a = f*` this restriction
holds, and the stronger bound puts the exponent below 1/2 at
the endpoint `limsup G_r/b_(r+1) <= mu*`, which (d) leaves out.

New: clause (a), the transfer (b) from a clearance rate to H1_mu, and
the filing of (c) and (d) as a claim. With (a) and (b) the remark of
L13495 becomes a statement about the pd anchor stream of L577 and
L1453, and (c) and (d) are a short corollary of that remark. They use
no Subspace theorem and no hypothesis on heights. L13690(c2), stated at
the ratio `709/541`, needs the height hypothesis.

**The search behind "new".** On 2026-12-24 the ledger
(`wiki/lemmas.md`), `wiki/theory` and `wiki/research` were searched for
H1_mu, mu-dominated, weight of the score, the decimals 1.2141 and
0.4516, `G_r/d_(r+1)`, `Q_r/d`, clearance rate, linear clearance,
depth share and depth condition. The hits are the pages named above,
pages that use the remark of L13495 or its constants without a
hypothesis on pd anchors, claims that bound residence from the depth
condition, pages on another clearance rate, which measures the
clearance against the number of odd steps, and unrelated uses of the
same phrases or decimals. None of the others bounds a residence
exponent by a rate on `G_r/b_(r+1)`. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims. No review under `docs/verification.md` is filed.

**Dependency roles.**
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]], at
tier 0, supplies the remark on the weight of the score: every divergent
orbit satisfying H1_mu, for `alpha - 1 < mu < 1/(alpha - 1)`, has
residence exponent at most `g(1/(1 + mu))`; and, from section 7 of its
proof page, that g is strictly decreasing with
`alpha - 1 < mu* < 3/2`. Clauses (c) and (d) use the remark. The
remark is derived on L13495's proof page and stated on its card, but
it is not part of its statement field. Clauses (c) and (d) rest on
that tier-0 derivation, for which no independent review is filed.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]], at
tier 0, supplies the definition of anchors, the run law through an odd
run, and clause (F), that pd anchors recur beyond every index. Clauses
(a) and (b) use them. No published theorem is used.

## How to verify

Read the [proof](_proof.md): one inequality for (a), a limit for (b),
and two applications of the remark for (c) and (d). Then run the
[evidence](evidence/_index.md) from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence/main.py

It encloses every decimal these pages print and checks the
inequality of (a) at six weights on the orbits of all seeds below
20000. Those orbits reach 1 and do not satisfy H1, so the run does not
test (b), (c) or (d).

## Roadmap

- [ ] The quadratic statement for every divergent H1 orbit: open. A
  proof that H1 forces `limsup G_r/b_(r+1) < mu*` would give it through
  (d); the corpus has only the ratio 3/2. Such a proof must use that
  the orbit is the orbit of an integer, since H1 for words allows
  ratios up to 3/2.
- [ ] A Subspace bound at depth share above 2/5. The proof of the
  depth step of L13690(c2) is written for a general share. An explicit
  run of the L13611 and L13633(b) engine at a share above 2/5, without
  the height hypothesis, could raise the ratio threshold above `mu*`.
  It would do so if the certified bound came out below 1/2 at some
  share below `f*`. No such certificate is on file, and no computation
  on file shows that this engine gives a bound below `g(a)` near
  `a = f*`. At `mu*` itself the report on the strict saving, with the
  same depth step, already gives an exponent below 1/2, as a report and
  not as a claim.
