---
name: theory/g1_tower/L13620_cubic_plateau_entry_and_doubling
desc: |
  Shatters the O(d^2)-bit plateau entry-height barrier to Omega(d^3)
  bits for all but exp(-Omega(d)) of all 2^k depth-d plateau words:
  log_2(X_0 + 2) + Lambda > ((a + alpha d)/4) k^(2/3) - O(k^(1/6)),
  cubic entry height H >= (alpha^3/486 - o(1)) d^3, cubic clearance
  range A_3 (d / log_2 d)^3 with A_3 < (1.01 alpha/2)^3, and a.s. cubic
  doubling-schedule exclusion below (7 alpha/48)^3 d_n^3.
tags: []
sources: []
id: L13620
statement: |
  Let T(x) = x/2 for even x and T(x) = (3x + 1)/2 for odd x on Z_(>=1),
  and put alpha = log_2 3. For depth d >= 6, put a = floor(alpha d) - 2,
  p = 2^a, R = 3^d, u = R - 2^d. A positive integer X_0 follows a binary
  word b = b_0 ... b_(k-1) in {0, 1}^k at depth d if positive integers
  X_0, ..., X_k obey p 2^(b_i) X_(i+1) = R X_i + u for 0 <= i < k, with
  lambda_i = alpha d - a - b_i in (1, 3) and Lambda = sum_(i=0)^(k-1) lambda_i.
  For k >= 1, put r = floor(k^(2/3)/4), Delta = ceil((3/2) sqrt(r)),
  s = ceil(k^(1/6)), and m_0 = floor((k - 2r + 1)/(2r)).
  (a) SUPER-QUADRATIC ENTRY BOUND ON ALL BUT EXPONENTIALLY FEW WORDS:
  there exists an absolute integer k_0 such that for every k >= k_0 and
  every d >= 6, all but at most a 2 r exp(-m_0 / 50) = exp(-Omega(k^(1/3)))
  fraction of all 2^k words b in {0, 1}^k have the property that every
  positive integer follower X_0 of b at depth d satisfies
  log_2(X_0 + 2) + Lambda > (a + alpha d) floor(k^(2/3)/4) - ceil(k^(1/6)).
  (b) CUBIC ENTRY-HEIGHT FLOOR: taking k = floor((alpha/9)^3 d^3)
  ((alpha/9)^3 = 0.00546172...), for all sufficiently large d, all but
  an exp(-Omega(d)) fraction of all 2^k words enforce
  log_2(X_0 + 1) >= (alpha^3 / 486 - o(1)) d^3
  (alpha^3 / 486 = 0.00819258...).
  (c) CUBIC CLEARANCE-INEQUALITY RANGE: for every fixed
  A_3 < (1.01 alpha / 2)^3 = 0.51278003..., for all sufficiently large d
  and every k in [floor((d / log_2 d)^2), A_3 (d / log_2 d)^3], all but
  an exp(-Omega(k^(1/3))) <= exp(-Omega((d / log_2 d)^(2/3))) fraction
  of words b in {0, 1}^k satisfy the clearance inequality
  k log_2(1 + q) <= 1.01 log_2(X_0 + 1) with C = 0 on all depth-d chains
  obeying the recurrence (with depth(X_k) = d).
  (d) ALMOST-SURE CUBIC DOUBLING-SCHEDULE EXCLUSION: for doubling depths
  d_n = 64 * 2^n (n >= 0) and any fixed deterministic sequence of
  positive integers (L_n)_(n>=0) with
  limsup_(n -> infinity) L_n / d_n^3 < (7 alpha / 48)^3 = 0.01234887...,
  with probability 1 over i.i.d. fair bits (b_(n,i))_(n>=0, 0<=i<L_n),
  no positive integer follows the infinite doubling schedule (d_n, L_n, b).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T10:43:42Z
---

# theory/g1_tower/L13620_cubic_plateau_entry_and_doubling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_proof|_proof]]: Proof of L13620: reflection principle and Hoeffding bound for pointwise
tube failure p_bad <= 8 exp(-9/2) < 1/10, 2r-spaced independence
concentration giving >= (4/5)(k - 2r + 1) good indices, self-contained
two-sided divisibility at r = floor(k^(2/3)/4), cubic entry/clearance/
doubling deductions via Borel-Cantelli, and multiscale L-block adversary
sharpness remark.

[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence/_index|evidence/]]: Certified 133-bit flint.arb and exact Fraction verification for L13620:
p_bad < 1/10, Hoeffding/KL concentration rates, exact 3/4 < 4/5 margin,
(alpha/9)^3, alpha^3/486, (1.01 alpha/2)^3, and (7 alpha/48)^3.

***

**Breaks the `O(d^2)`-bit plateau entry-height barrier to `Omega(d^3)`
bits (`alpha^3 / 486 = 0.00819258... d^3`) for all but an `exp(-Omega(d))`
fraction of all `2^k` depth-`d` plateau words, extends the clearance
inequality to `A_3 (d / log_2 d)^3` hops, and excludes doubling
schedules up to `(7 alpha / 48)^3 d_n^3` almost surely.**

## Statement

For depth `d >= 6`, put `a = floor(alpha d) - 2`, `p = 2^a`, `R = 3^d`,
`u = R - 2^d`, and let `X_0, ..., X_k` be positive integers obeying
`p 2^(b_i) X_(i+1) = R X_i + u` along `b in {0, 1}^k`, with
`lambda_i = alpha d - a - b_i in (1, 3)` and
`Lambda = sum_(i=0)^(k-1) lambda_i`. Set `r = floor(k^(2/3)/4)`,
`Delta = ceil((3/2) sqrt(r))`, `s = ceil(k^(1/6))`, and
`m_0 = floor((k - 2r + 1)/(2r))`.

- **(a) Super-quadratic entry bound on all but exponentially few words.**
  For all `k >= k_0` (absolute `k_0`) and every `d >= 6`, all but at
  most a `2 r exp(-m_0 / 50) = exp(-Omega(k^(1/3)))` fraction of all
  `2^k` words `b in {0, 1}^k` enforce
  `log_2(X_0 + 2) + Lambda > (a + alpha d) floor(k^(2/3)/4) - ceil(k^(1/6))`
  for every positive integer follower `X_0`.
- **(b) Cubic entry-height floor.** At `k = floor((alpha/9)^3 d^3)`
  (`(alpha/9)^3 = 0.00546172...`), for all sufficiently large `d`, all
  but an `exp(-Omega(d))` fraction of words enforce
  `log_2(X_0 + 1) >= (alpha^3 / 486 - o(1)) d^3`
  (`alpha^3 / 486 = 0.00819258...`).
- **(c) Cubic clearance-inequality range.** For every fixed
  `A_3 < (1.01 alpha / 2)^3 = 0.51278003...`, large `d`, and
  `k in [floor((d / log_2 d)^2), A_3 (d / log_2 d)^3]`, all but an
  `exp(-Omega(k^(1/3)))` fraction of words satisfy
  `k log_2(1 + q) <= 1.01 log_2(X_0 + 1)` (`C = 0`).
- **(d) Almost-sure cubic doubling-schedule exclusion.** For doubling
  depths `d_n = 64 * 2^n` (`n >= 0`) and any fixed sequence `(L_n)` with
  `limsup L_n / d_n^3 < (7 alpha / 48)^3 = 0.01234887...`, with
  probability `1` over i.i.d. fair bits `(b_(n,i))`, no positive integer
  follows `(d_n, L_n, b)`.

The complete proof is on [the proof page](_proof.md).

## What it says

Every earlier unconditional plateau bound (`L13513(a)`, `L13514(a)`, and
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619 clause (b)]])
stopped at `O(d^2)` bits because worst-case bit-sum spans grow linearly
(`delta_j = j`, `Sigma_delta = r^2`), forcing `r < sqrt(k)`. On typical
binary words, however, the reflection principle plus Hoeffding's bound
shows that at each center `t`, both past and future random walks stay
within `Delta = ceil((3/2) sqrt(r))` of `j/2` with probability at least
`9/10` (`p_bad <= 8 exp(-9/2) = 0.08887197... < 1/10`). Partitioning
`{r, ..., k - r}` into `2r` residue classes modulo `2r` makes all
windows within each class pairwise disjoint and independent, so
Hoeffding concentration guarantees `|T| >= (4/5)(k - 2r + 1)` good
centers outside an `exp(-Omega(k^(1/3)))` exception set. On `T`,
`Sigma_delta <= 6 r^(3/2) + 4r <= (3/4) k + k^(2/3)` leaves a strict
`1/20` margin below `(4/5) k` at `r = floor(k^(2/3)/4)`, lifting the
entry height from `O(d^2)` to `Omega(d^3)` bits, the clearance range by
a full factor `d / log_2 d`, and the doubling-schedule depth regime from
`d ~ H^(1/2)` down to `d ~ H^(1/3)`.

## What it does not give

- **No worst-case `Omega(d^3)` bound for every word.** As explained in
  the sharpness remark on [the proof page](_proof.md), a multiscale
  `L`-block adversary (`L = floor(sqrt(k))` random blocks switching
  between densities `1/4` and `3/4`) forces single-tube spread
  `Delta(r) >= sqrt(r L)` and pushes single-tube selection back to
  `O(d^2)`. Breaking `O(d^2)` uniformly over all words requires
  combining multiple density regimes.
- **No settlement of `log_depth_case` Theorem A for random words.**
  Exponential plateau length `M_d = 2^(d - 6)` exceeds `d^3`; see
  [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]
  for partial-tube exclusions at length `M_d`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero corpus dependencies;
the proof is completely self-contained. No independent review is filed
under the verification contract, and no Lean declaration covers the
claim.

**Area frame.**
[[theory/g1_tower/_index|The g1_tower chapter frames plateau entry-height floors, clearance ranges, and doubling-schedule exclusions]].

**Comparison-only references.**
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]],
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]],
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|clearance_inequality]]
provide the `O(d^2)` baseline that this card surpasses by a full power
of `d`; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence/main.py
```

Both default and `--quick` runs finish in under one second and certify
`p_bad < 1/10`, exact Hoeffding/KL rates, `3/4 < 4/5`, and all four
cubic constants in 133-bit `flint.arb`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend beyond single-tube selection to defeat the multiscale
      `L = sqrt(k)` block adversary on all plateau words
