---
name: theory/g0_cycles/L120_achievable_set_parametrization
desc: |
  L120 (achievable-set parametrization): at a rung (n, k) with
  D = 2^n - 3^k > 0, the shape-(n, k) parity words with s[0] = 1 are
  exactly the valid displacements of the mechanical base word; rho
  is the exact mass-weighted evaluator sum_t M_t 2^{u_t}; every
  displacement is reached by block-moves through valid
  intermediates; single moves are the prefix-sum shift algebra. The
  rung's achievable rho-set is fully parametrized. Proved; map: T
  (cycle-equation side).
tags: []
sources: []
id: L120
statement: |
  Fix a rung (n, k) with D := 2^n - 3^k > 0. Words are cyclic parity
  vectors s in {0,1}^n of shape (n, k) (k ones), normalized to
  s[0] = 1; rho(s) is the affine constant of the shortcut map T over
  s (T^n(x) = (3^k x + rho)/2^n for any x carrying s; fixed point
  x_0 = rho/D). The BASE word is the mechanical (Sturmian) rung word
  with 1-positions p_0 = 0 < p_1 < ... < p_{k-1}, p_t = floor(tn/k),
  and MASSES M_t := 3^{k-1-t} 2^{p_t}. A displacement is an integer
  vector u = (u_0, ..., u_{k-1}) with u_0 = 0; it is VALID iff the
  shifted positions p_t + u_t are strictly increasing and lie in
  [0, n-1]. Then: (1) BIJECTION -- the shape-(n, k) words with
  s[0] = 1 are exactly the valid displacements of the base word;
  (2) EVALUATION -- rho(s(u)) = sum_t M_t 2^{u_t}, an integer, with
  every term integral (p_t + u_t >= 0); (3) REACHABILITY -- write a
  word's BLOCK COMPOSITION as the vector of cyclic gaps
  c = (c_0, ..., c_{k-1}) from each 1-position to the next (c_t >= 1,
  sum_t c_t = n); a single BLOCK-MOVE transfers one even step from a
  donor block with entry >= 2 to another block. Every valid
  displacement is reached from the base word by a finite sequence of
  single block-moves all of whose intermediate words are valid
  shape-(n, k) words, the donor's entry holding >= 2 at each
  step; hence the many-move achievable rho-set at the rung IS
  { sum_t M_t 2^{u_t} : u valid }; (4) SINGLE-MOVE MATCH -- moving
  one even step from a later block to an earlier one shifts the
  intermediate 1-positions up by 1 and rho by +S; the reverse move
  shifts them down and rho by -S/2; S = the sum of M_t 2^{u_t} over
  the shifted positions -- the prefix-sum shift algebra, of which
  one-interval rotation shifts are the special case. [map: T
  (cycle-equation side)]
status: proved
tier: 0
lean: Collatz.L120.claim
depends_on: []
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T19:54:41Z
---

# theory/g0_cycles/L120_achievable_set_parametrization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L120_achievable_set_parametrization/_proof|_proof]]: Proof of L120: the four parts -- bijection with valid
displacements, the mass evaluator for rho, greedy block-move
reachability through valid intermediates, and the single-move
prefix-sum shift algebra -- derived from the affine word calculus.

[[theory/g0_cycles/L120_achievable_set_parametrization/evidence/_index|evidence/]]: Machine evidence for L120: exhaustive bijection and evaluator
checks on three small rungs, evaluator/realizer agreement on
random displacements at a deeper rung, greedy block-move
reachability with per-step validity in both directions, and the
single-move prefix-sum shift algebra, all in exact arithmetic.

***

**Significance.** This is the soundness certificate for every
displacement-box search over a rung of the 2^n - 3^k lattice: the
achievable rho-set at a rung is not merely sampled by valid
displacements of the base word -- it IS that set, exactly, and every
member is reached through valid intermediates by single block-moves.
A hunt over displacement windows (e.g. {-1, 0, +1}^T boxes around
the base word) therefore explores genuinely realizable parity words,
and near-integrality of rho(u)/D certifies statements about actual
rational T-cycles, not about an abstract knapsack. The mass
decomposition rho = sum_t M_t 2^{u_t} separates the rung-fixed part
(the masses M_t of the base word) from the combinatorial degrees of
freedom (the displacement u), which is what makes window sweeps and
ladder tables over rungs computable at depth.

**Scope and non-claims.** The claim is per-rung and purely
combinatorial/algebraic: it says nothing about WHICH displacements
make |rho mod D| small (the empirical layer above it), and carries
no distributional content. The s[0] = 1 normalization quotients the
rotation class; rho of a rotation differs, but integrality of
x_0 = rho/D is rotation-invariant -- the fixed point of the j-th
rotation is the iterate T^j(x_0), T maps an integer carrying the
word's parity to an integer, and going once around the cycle returns
x_0 = T^{n-j}(x_j), so every rotation's fixed point is integral as
soon as one is -- so the normalization loses no integer-cycle
candidates. Naming note: the two directions of a
single move have carried opposite left/right labels in different
renderings; the statement above names them by the position-shift
direction (later-to-earlier donation shifts positions up, rho by
+S), which is unambiguous -- the substance (+S doubling case, -S/2
halving case) is identical in all renderings.

**Kinship, not dependency.** rho and the fixed point x_0 = rho/D are
the affine calculus of the cycle equation (in the area's cycle
algebra this is L1/L6 territory, the cycle bijection and algebra
package); the proof here derives the evaluator from the affine
composite directly, so the claim stands self-contained.

**How to verify.** [_proof.md](_proof.md) proves the four parts.
`evidence/main.py` checks, in exact integer arithmetic: the
bijection exhaustively on three small rungs (words <-> valid
displacements, independent enumerations agreeing in count and
round-trip); the evaluator against an independent computation of
rho over the word (and the fixed point rho/D against the cycle
equation) on all small-rung words plus seeded random displacements
at a deeper rung; reachability by driving the greedy block-move
path to random targets with per-step validity asserts and the exact
step count sum |b_t - c_t| / 2, in both directions; and the
single-move shift algebra exhaustively from the base word and from
random words. Runtime is seconds.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); every part is machine-checked by the evidence.
The claim is consumed by the deeper ladder and window machinery of the
area (certified ladder tables, window sweeps, and the rung-lattice
anatomy around
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]'s floor
arithmetic) as the layer that makes their searches searches over real
cycles. The declaration named in the `lean:` field,
`Collatz.L120.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
other independent verification record (subject paths and date, scope,
verdict) is retained under `evidence/verify/`, so the card is
author-recorded (tier 0); the standing rests on the proof, the evidence
and the Lean declaration named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the ladder-anatomy stratum: the exact parametrization of a
rung's achievable displacement set -- the soundness certificate
under every window sweep]].

## Roadmap

- [x] All four parts proved by the self-contained argument in
  [_proof.md](_proof.md); evidence green (exhaustive small-rung and
  seeded deep-rung checks, exact arithmetic).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths and date,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x]
  [[research/g0_cycles/achievable_set_parametrization_l120/doors/mitm_many_move_hunt/_index|mitm_many_move_hunt]]
  walled -- certified window optima track the information floor D/3^|T| with no
  onset of concentration across three rungs.

The mathematics is closed; the parametrization is exact and is consumed
as-is by the area's ladder and window machinery. The open item is the
independent verification record.

## Research

Approaches and exploratory work concerning L120 are collected in
[[research/g0_cycles/achievable_set_parametrization_l120/_index|its research collection]].
