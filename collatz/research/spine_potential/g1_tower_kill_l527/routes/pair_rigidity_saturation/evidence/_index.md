---
name: research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence
desc: |
  Failure-sensitive finite checks for the pair-rigidity proof: exact
  ceilings, full residue periods with double failures, all selector
  faces, both tie choices, carry and suffix clearances, and directly
  realized prefix seed floors. Seven mutations must fail. Optional
  design-freedom statistics remain outside the proof contract.
tags: []
sources: []
created: 2026-08-01T02:05:00Z
updated: 2026-09-07T11:02:20Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/design_freedom_stats.py|design_freedom_stats.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/pair_rigidity_probe.py|pair_rigidity_probe.py]]: ...

***

The universal result is proved on the [route page](../_index.md). These are
finite author checks of its arithmetic and interfaces; neither a passing sample
nor a mutation control supplies independent verification or an infinite theorem.

Run from the repository root, using the installed shared tools package:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/main.py
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/main.py --quick
```

The full run takes a few minutes or less. `--quick` reduces the ranges below;
it retains every kind of check and all seven mutation controls. Exact integer
and rational comparisons are used throughout. `tools.Checker` and explicit
exceptions preserve failure exits under `python3 -O`. No cached success output
is read or generated as evidence.

## Exact scope

The driver verifies the power certificates used to bracket `log₂3`, the
explicit onset inequality at `i=11`, and the deficit margin `71/1450`.
It checks the exact ceilings and determinant, size, no-wrap, and first-block
contraction inequalities at every integer `d=24..2024`. The proof's affine
bounds, rather than this finite interval, carry the all-depth conclusion.

A fixed small search constructs all four selector faces from actual toll
residues: both gaps succeed, only the base succeeds, only the upper succeeds,
and both fail. Both tie choices are checked. The respective retained witness
inputs `(d,G,e,j)` are `(1,2,5,1)`, `(1,2,5,4)`, `(1,3,5,4)`, and
`(2,2,6,5)`; these test the selector off the designed shape, where its failure
branches can be exercised.

The generic block-law checks enumerate these complete periods. Each step
certifies an inverse against a separately updated forward power, checks both
toll congruences, checks the double-failure iff, and verifies factorization and
the pure form at every failure. The first four rows attain the determinant
boundary `e=G+j+1`.

| `G` | `e` | `j` | `κ` | Period length | Small cofactors at double failures | Mode |
|---|---|---|---|---|---|---|
| 2 | 4 | 1 | 7 | 32 | none | both |
| 3 | 6 | 2 | 10 | 256 | none | both |
| 4 | 8 | 3 | 13 | 2048 | 5, 7 | both |
| 5 | 10 | 4 | 16 | 16384 | 5, 7, 13, 15 | both |
| 4 | 14 | 3 | 19 | 131072 | 5, 7 | both |
| 5 | 15 | 3 | 21 | 524288 | 5, 7 | full |

The driver requires the exact number of hits and the listed cofactor set. At
`κ=16`, the hits `(d,u)=(756,15),(757,5)` exhibit the permitted short-spacing
relation `15=3·5`; this is not a pair of consecutive designed blocks.

The full schedule checks use starts `24,25,30,37,40,100`, 40 blocks each, with
both tie choices. Quick uses starts `24,25,100`, 24 blocks each. They check
pair saturation, the `i≥11` sub-critical tail, the carry-corrected margin,
the carry and contraction bounds, decreasing anchor scores, and the
`P_{t_i}≥2^i` bound. Clearance is independently recomputed from the finite
suffix maximum of the sampled anchor scores, not copied from the next-block
formula. This finite suffix check does not assert control over an uncomputed
infinite suffix; the route's monotonicity proof supplies that control.

At blocks `0,2,11` of every sampled word, a second implementation builds the
prefix carry letter by letter, constructs its least representative, and
iterates shortcut `T` to check every prescribed bit. It checks the exact
first depth, the next forced depth, the hit identity, the nonnegative lift,
the whole-prefix seed identity, and the deficit criterion wherever
`δ̂_i≥0`. Block 20 of both `d₀=25` tie choices is also checked directly:
`d₂₀=1014`, `O₂₀=4908`, and `δ₂₀−δ̂₂₀=2`. This pins an actual two-bit carry
offset rather than assuming one bit suffices. Full mode checks 38 such
prefixes; quick checks 20.

## Failure controls

Every ordinary run launches each listed corruption and requires exit 1 from
its intended mathematical guard. A timeout, import error, or traceback does
not count as a successful rejection.

| `--mutation` | Changed quantity | Required rejecting guard |
|---|---|---|
| `drop_sign_site` | Replaces `1−2^g` by `−2^g`. | Toll parity, range, and congruence. |
| `inverse_direction` | Uses `3^d` in place of `3^{−d}`. | Toll parity, range, and congruence. |
| `modulus_plus_one` | Computes the least residue at an extra modulus bit. | Toll parity, range, and congruence. |
| `selector_base_only` | Always takes the base gap. | The selector on a face where only the upper gap succeeds. |
| `ceiling_floor` | Replaces ceiling by floor. | Exact ceiling inequalities. |
| `carry_drop` | Substitutes `δ̂` for `δ`. | Independently rebuilt prefix carry deficit. |
| `clearance_plus_one` | Adds one to the next-block clearance. | Recomputed finite suffix clearance. |

For example, running `main.py --quick --mutation carry_drop` must fail;
ordinary `main.py --quick` requires that failure itself. The controls test
specific ways a finite checker could become detached from the displayed
argument. They do not claim coverage of every possible defect.

## Retained probes

`pair_rigidity_probe.py` is included in every ordinary main run. Its original
box contains 28 double-failure instances at `d≤35`, `G≤10`, `e≤43` and
`j=e−G−3`; all must obey the factorization and pure form. Its `κ=22`, `A=9`
full-period census must have 128 hits and 61 no-wrap close pairs, with no
rigidity violation. Its original 35-block schedule from `d₀=20` must reproduce
zero double failures, minimum threshold margin 19, and final depth 12629.
These clauses now have explicit nonzero failure exits and use exact ceilings.

`design_freedom_stats.py` is optional exploratory output. Its residues and
threshold decisions are exact, while its statistical displays use floating
point. The original measured ranges are retained, but those statistics are
not premises of the proof and are not consumed by `main.py`. Its completion
banner makes no promise of a check on every printed statistic; only its
explicit window-width bound is a regression guard.
