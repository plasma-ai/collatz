---
name: theory/spine_potential/L13610_g_group_joint_projection_floor
desc: |
  Universal G = 2m joint-projection lower floor on H1 sublinear-run
  sawtooth families directly on exact integer 2m-copy difference norms.
  Recovers the four-piece limit Floor_4(2/5) = (4 s* - 3/5)/3 =
  0.569134237281..., proves strict optimality of G = 2 with
  Floor_2(2/5) = 0.555421300378... > 1/2, and determines the exact
  infinite-block sub-1/2 depth threshold a_inf* in (0.4309109161,
  0.4309109162).
tags: []
sources: []
id: L13610
statement: |
  Put alpha = log_2 3, p_0 = 1/alpha, q_a = (p_0 - a)/(1 - a), and
  g(a) = (1 - a) H_2(q_a) for a in (0, p_0), with s* = g(2/5). For an
  even group count G = 2m >= 2, put
  mu_m(a) = min(1/(2m), H_2(q_a)/2) in (0, 1/2] and
  Floor_(2m)(a) = (1 - a)(H_2(q_a) - mu_m(a)) / (1 - mu_m(a)).
  Fix a in (0, p_0) and horizon L > 1. As B -> infinity with
  q = floor(L B), integer scales ell = ell_B -> infinity with
  ell = o(B) and r = r_B -> infinity with r = o(ell), define the
  sawtooth sublinear-run word family W_saw(a; B, L) subset {0, 1}^q
  by partitioning [0, q) into floor(q/ell) complete cells of length ell
  (plus a zero-fixed tail of length < ell), fixing the first
  floor(a ell) letters of each complete cell to 1, and partitioning the
  remaining free part of length ell_free = ell - floor(a ell) into
  sub-blocks of length r (each having floor(q_a r) ones) plus a final
  incomplete sub-block of length r' < r (with floor(q_a r') ones).
  For any partition of [0, q) into disjoint pieces J_1, ..., J_D of
  lengths u_j and exterior E_ext = [0, q) \ union_j J_j, define on each
  piece J_j the exact integer 2m-copy difference multiplicity
  c_j^(m)(x) = #{(w_1, ..., w_m, w'_1, ..., w'_m) in W_j^(2m) :
  sum_(nu=1)^m (C(w_nu) - C(w'_nu)) = x} (x in Z), where
  C(w) = sum_(i=0)^(u_j - 1) w_i 2^i 3^(O_w([i+1, u_j))) is the piece
  numerator and W_j is the restriction of W_saw(a; B, L) to J_j.
  Given orders k_j in [1, infinity] obeying the G-group admissibility
  budget sum_(j=1)^D (u_j / q)(1 - 1/k_j) <= min(1, 2m(1 - 1/L)) + o(1),
  set B_(2m)({J_j, k_j}) = |W_ext| prod_(j=1)^D ||c_j^(m)||_(k_j)^(1/(2m)).
  (a) UNIVERSAL LOWER FLOOR: for every fixed L > 1 and every partition
  family with D ell = o(B) and ell = o(min_j |J_j|),
  liminf_(B -> infinity) (1/B) log_2 B_(2m)({J_j, k_j})
  >= L (1 - a) max(H_2(q_a)/2, H_2(q_a) - min(1/(2m), 1 - 1/L))
  >= Floor_(2m)(a),
  with equality in the second inequality attained uniquely at
  L* = (1 - mu_m(a))^(-1) whenever H_2(q_a) < 1. Every modular
  reduction (in particular modulo 2^(u_j) or modulo 3^(a_j)) can only
  increase ||c_j^(m)||_(k_j) and therefore satisfies the same floor.
  (b) MONOTONICITY IN G = 2m AND H1 EVALUATIONS: for every a in (0, p_0)
  and m >= 1, Floor_2(a) <= Floor_(2m)(a) <= g(a), with strict
  monotonicity Floor_2(a) < Floor_4(a) < Floor_6(a) < ... -> g(a)
  whenever H_2(q_a) in (1/2, 1). At a = 2/5:
  Floor_2(2/5) = s*/(2 - H_2(q_(2/5))) = 0.555421300378... > 1/2
  (at L* = 1.925702167...),
  Floor_4(2/5) = (4 s* - 3/5)/3 = 0.569134237281... (at L* = 4/3),
  Floor_6(2/5) = (6 s* - 3/5)/5 = 0.572220813553..., and
  Floor_8(2/5) = (8 s* - 3/5)/7 = 0.573543631955... .
  (c) EXACT SUB-1/2 DEPTH THRESHOLD: over a in [0, p_0],
  Floor_2(a) < 1/2 holds if and only if (3 - 2a) H_2(q_a) < 2,
  equivalently a > a_inf*, where a_inf* in (0.4309109161, 0.4309109162)
  is the unique root of (3 - 2a) H_2(q_a) = 2 on [0, p_0]. No G-group
  joint-projection count on W_saw(a) at any block length, modular base,
  horizon, or order mix can reach exponent 1/2 for a <= 0.4309109161.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/spine_potential/L13610_g_group_joint_projection_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13610_g_group_joint_projection_floor/_proof|_proof]]: Proof of L13610: exact integer support bound on sawtooth sublinear-run
pieces, diagonal and flat Holder norm floors, convexity and Jensen
minimization over horizons L > 1, monotonicity in G = 2m, unique root
enclosure for a_inf*, and fixed-scale dispersion contrast.

[[theory/spine_potential/L13610_g_group_joint_projection_floor/evidence/_index|evidence/]]: 133-bit flint.arb certification of Floor_(2m)(2/5) for m = 1..4,
L*(2/5), and the unique root a_inf* in (0.4309109161, 0.4309109162),
plus exact finite enumeration of fixed-scale dispersion at u = 12,
m = 3.

***

**Every `G = 2m` joint-projection count on exact integer difference
norms obeys the universal lower floor `Floor_(2m)(a)` on height-flat
`H1` sublinear-run families, strictly minimized at `G = 2` with
`Floor_2(2/5) = 0.555421300378... > 1/2`, and crosses `1/2` if and only
if the fixed-ones density `a` exceeds `a_inf* in (0.4309109161,
0.4309109162)`.**

## Statement

Put `alpha = log_2 3`, `p_0 = 1/alpha = 0.6309297535...`,
`q_a = (p_0 - a)/(1 - a)`, and `g(a) = (1 - a) H_2(q_a)` for
`a in (0, p_0)`, with `s* = g(2/5) = 0.5768506779...`. For an even group
count `G = 2m >= 2`, put `mu_m(a) = min(1/(2m), H_2(q_a)/2)` and
`Floor_(2m)(a) = (1 - a)(H_2(q_a) - mu_m(a)) / (1 - mu_m(a))`. Let
`W_saw(a; B, L)` be the sawtooth sublinear-run family of length
`q = floor(L B)` and `B_(2m)({J_j, k_j})` the `G`-group joint-projection
upper bound on exact integer `2m`-copy difference multiplicities
`c_j^(m)` as defined in the frontmatter.

- **(a) Universal lower floor.** For every fixed `L > 1` and every
  partition family with `D ell = o(B)`, `ell = o(min_j |J_j|)`, and
  orders `k_j in [1, infinity]` satisfying the `G`-group admissibility
  budget,
  `liminf_(B -> infinity) (1/B) log_2 B_(2m)({J_j, k_j}) >= L (1 - a) max(H_2(q_a)/2, H_2(q_a) - min(1/(2m), 1 - 1/L)) >= Floor_(2m)(a)`,
  with equality in the second inequality attained uniquely at
  `L* = (1 - mu_m(a))^(-1)` whenever `H_2(q_a) < 1`. Any modular
  reduction (modulo `2^(u_j)` or modulo `3^(a_j)`) can only increase
  `||c_j^(m)||_(k_j)` and obeys the same floor.
- **(b) Monotonicity in `G = 2m` and `H1` evaluations.** For every
  `a in (0, p_0)` and `m >= 1`, `Floor_2(a) <= Floor_(2m)(a) <= g(a)`,
  with strict monotonicity `Floor_2(a) < Floor_4(a) < Floor_6(a) < ...`
  tending to `g(a)` whenever `H_2(q_a) in (1/2, 1)`. At `a = 2/5`:
  - `m = 1` (`G = 2`): `Floor_2(2/5) = s*/(2 - H_2(q_(2/5))) = 0.555421300378... > 1/2`
    at `L* = 1.925702167...`;
  - `m = 2` (`G = 4`): `Floor_4(2/5) = (4 s* - 3/5)/3 = 0.569134237281...`
    at `L* = 4/3`;
  - `m = 3` (`G = 6`): `Floor_6(2/5) = (6 s* - 3/5)/5 = 0.572220813553...`;
  - `m = 4` (`G = 8`): `Floor_8(2/5) = (8 s* - 3/5)/7 = 0.573543631955...`.
- **(c) Exact sub-`1/2` depth threshold.** Over `a in [0, p_0]`,
  `Floor_2(a) < 1/2` holds if and only if `(3 - 2a) H_2(q_a) < 2`,
  equivalently `a > a_inf*`, where `a_inf* in (0.4309109161,
  0.4309109162)` is the unique root on `[0, p_0]`.

The complete proof is on [the proof page](_proof.md).

## What it says

In the joint-projection architecture of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
and
[[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving-under-H1 research note]],
splitting a long parity window into `G = 2m` groups bounds word counts
by a product of `L^k` norms of `2m`-copy difference multiplicities. On
sawtooth sublinear-run words (`W_saw(a)`), every complete cell of length
`ell` has fixed one-count `o_cell`, so the `3^(O_w)` weights between
cells are independent of the word and every cell's free-part numerator
has size at most `2^(ell_free + o(ell))`. Consequently, the exact
integer support of `c_j^(m)` has bit-rate at most `(1 - a) + o(1)` —
even without reducing modulo `2^(u_j)` or `3^(a_j)`. Combining the
diagonal lower bound with flat Holder gives a convex piecewise-linear
floor minimized uniquely at `L* = (1 - mu_m(a))^(-1)`.

Increasing `G` beyond `2` strictly worsens the floor whenever
`H_2(q_a) in (1/2, 1)` (in particular at `H1`'s `a = 2/5`), recovering
the four-piece limit `(4 s* - 3/5)/3` at `m = 2` and showing that `G = 2`
is optimal across all even `G`. Yet even at `G = 2` with unlifted exact
integer norms and `b -> infinity`, `Floor_2(2/5) = 0.555421300378...`
stays strictly above `1/2`, and reaching below `1/2` within any
`G`-group joint-projection count requires depth density `a > a_inf* =
0.4309109161...`.

## What it does not give

- **No upper bound on actual Collatz orbit counts.** This is an
  obstruction to the `G`-group joint-projection counting architecture on
  the synthetic sublinear-run family `W_saw(a)`, not an existence
  construction of divergent Collatz orbits.
- **No exclusion of non-joint-projection mechanisms.** Arguments that
  exploit global orbit coherence across cells or constraints beyond
  piece-wise `2m`-copy difference norms are outside the scope of this
  floor.

## What was on file and what is new

[[research/g2_divergence/band_residence/strict_saving_under_h1|The strict-saving-under-H1 page]],
clause (d), recorded the four-piece lower limit
`(4 s* - 3/5)/3 = 0.569134237281...` at `a = 2/5`. This card generalizes
that obstruction to all even `G = 2m >= 2`, all horizons `L > 1`, all
admissible order allocations, all `a in (0, p_0)`, and exact integer
norms over `Z` (subsuming both Base-2 and Base-3 modular reductions),
proves strict optimality of `G = 2`, establishes the sharp `H1` floor
`Floor_2(2/5) = 0.555421300378...`, and isolates the exact infinite-block
sub-`1/2` depth threshold `a_inf* in (0.4309109161, 0.4309109162)`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
every inequality and root enclosure is self-contained. No independent
review is filed under the verification contract, and no Lean declaration
covers the claim.

**Area frame.**
[[theory/spine_potential/_index|The spine_potential chapter frames joint-projection count architectures and their sharp lower floors]].

**Comparison-only references.**
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]], and
[[research/g2_divergence/band_residence/strict_saving_under_h1|strict_saving_under_h1]]
provide context for the `G`-group admissibility budget and the `a = 2/5`
four-piece benchmark; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13610_g_group_joint_projection_floor/evidence/main.py
```

Both default and `--quick` runs complete in under one second and certify
`Floor_(2m)(2/5)` (`m = 1..4`), `L*(2/5)`, monotonicity, the unique root
`a_inf* in (0.4309109161, 0.4309109162)` in 133-bit `flint.arb`, and the
exact `u = 12, m = 3` fixed-scale dispersion contrast.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Identify counting mechanisms beyond `G`-group piece-wise
      difference norms capable of crossing `1/2` at `a = 2/5`
