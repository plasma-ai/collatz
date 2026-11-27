---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence
desc: Exact complete-word witnesses for source normalization, grouping and cut charges, paid rational centers, and the remaining primitive-output obligation.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T15:40:20Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/main.py
```

The default reruns every leg, including the full bounded-stretch word grid.
With `--quick`, only that grid is reduced, to 256 words. The complete run
is intended to take a few minutes on a workstation. Python's standard
library, SymPy, and the repository's `tools.Checker` are the dependencies.
No paper, external service, working-state file, or cached output is read.
Fresh diagnostics are written under ignored `output/`.

**Coverage.** `normalized_source.py` checks the termwise block-price bound,
the exact original-source cutoff, source excess, and absorbed identity in
L3780. Its deterministic inputs include 120 generated finite words, complete
partitions into two and three groups when the normalized list has at most
eight terms, explicit phase inversions, pumped macros, seed seven, and three
actual words with two high-phase blocks and prescribed source excess.
All source choices are regenerated from their integer formulas or parity
cylinders and every prescribed parity letter is replayed.

`potential.py` checks L3781's local integer contraction on actual positive
orbits of ten specified or deterministically generated seeds. It tests only
intervals meeting the full minimum-state and clearance hypotheses. The
infinite cofinal conclusion rests on the proof, not the finite sample.
The multiplier-five countercontrol includes its chart congruence.

`grouping_charge.py` checks L3782's strengthened multiplicative inequality,
complete-toll envelopes and local terminal criterion on all two- and
three-group partitions of 100 generated finite chains, with explicit
cancellation witnesses added. `toll_counter.py`, `ternary_spike.py` and
`deep_spike.py` regenerate the exact seed-45 and deep families. Their
local finite score assertions are not global pd assertions.

`pumped_word.py` checks individual finite macros and paid terminal groups;
the infinite positional word is established by the written argument.
`smooth_gauge.py` checks all valuation and height inequalities for 2,480
deterministic rescalings. `fixed_cut.py` preserves seed seven's original
bank through its tested prefixes. `controls.py` checks signed and multiplier
cycles and reports finite charged losses for fixed original seeds.

`moving_points.py` constructs full-prefix primitive points and exact outside
parts for the regular ramp, both shallow-burst ramps and a plateau control.
It searches the stated consecutive partitions and the shorter arbitrary
partitions. Its heights are numerical diagnostics, not an asymptotic
small-target verdict. `entropy.py` enumerates the seven grids
(k,s,width)=(5,3,1),(6,3,1),(5,10,1),(6,10,1),(5,30,1),(6,30,1),(5,3,2),
whose total is 1,933,312. It checks exact parity-cylinder and bank identities;
its numerical maxima are exploratory. `lattice.py` checks exact rational
LLL transformations and congruences on the ramp, burst and three fixed
seeds. Its reported basis norms are upper bounds for successive minima.

`positive_compression.py` checks the exact source-phase margin identity,
the last-toll source ceiling, the sharper binary interval bound, and
positive source splittings at their stated hypotheses. It also checks
projective height and local proximity under signed changes, the exact
local-bank relation rank and original-source joining height, the sparse
hyperplane cover of partition clouds, and the one-point polynomial root
test. The latter two are tests of proposed quantitative repairs, not
assertions about every subspace or determinant method. Universal bounds
are justified in the [positive-compression argument](../positive_compression.md).

`fractional_carry.py` checks the unconditional primitive balance bounds
for two and three positive outputs, including arbitrary positive source
shares and fractional toll columns on complete finite words. Its integer
controls include 45,150 pairs, 227,920 triples and 400,000 deterministically
sampled triples. The four-output failure is retained at its exact scope.
The same program constructs the signed carry-ideal coefficients, checks
every residual and height bound, and extracts the full endpoint content
on the regular ramp, complete shallow-burst words and actual fixed seeds.
It pays the finite realizers' source heights when testing other target
values. The earlier-bank gcd inventory, long-bridge countercontrols and
unrestricted smooth sums are also regenerated. These tests support the
[signed-image argument](../signed_carry_image.md); they certify no
small-target supplier or infinite fixed-source realization.

`cut_inventory.py` checks the exact joint cut profiles and bridge overlaps
of L3785, simultaneously saturates every capacity on both complete ramps
at 4, 8 and 12 resets, and regenerates the compact seed-5832699 overlap
counterexample. Constant-depth words preserve their repeated bridge
factors and adjacent coprimality. An actual source-one replay checks the
cross-endpoint congruences and every affine lattice form in the stated
height-60 box. These are finite realizers and congruence tests, not a
lower supplier for content along an infinite fixed-source orbit.

`moving_centers.py` checks the local fixed-point transport, full primitive
content bound and exact defect valuations at 4, 8, 16 and 32 resets of
the regular and burst words. It verifies 432 finite-lookahead identities,
the exact boundary-height inequality of L3783 on the stated rational
centers, its sharp cycle family through k=100, and the admissible zero
and signed controls. The universal inequalities have written arguments.

`center_search.py` exhausts every reduced rational with numerator absolute
value and denominator at most eight at each boundary of six specified
complete words. Positive centered banks are required; the full primitive
gcd, all coefficient prices and the residual clock are computed before
maximizing the exact rational charged ratio. The original eight-reset
source is kept for each ramp's four-reset prefix.

`mixed_centers.py` tests a constructive family from ternary rational
reconstruction, real continued fractions and backward word centers; it
is not an exhaustive search over its growing height box. Its 2357
nonzero pairs include the six main words and three positive-cycle
controls. Exact guards check the height and content inputs to L3784,
the canonical smooth point, the two-place approximation identity and
the continued-fraction charge. No guard assigns a numerical Evertse
constant. The same program checks 216 suffix/reconstruction identities,
four large structured-center controls and three exact cycle margins.

`period_centers.py` replays six twelve-period integer words through five
prefixes each, keeping the joining bank fixed. It checks the exact
valuation bound on repeats and all three admissible zero-center controls.
`bank_cancel_centers.py` extracts the full endpoint bank on both ramps
at 8, 16 and 32 resets and on the actual integer controls, using up to
six nearby positive rounding parameters each. It checks the remaining
primitive power remainder and the exact boundary price. Successful
content extraction is not a residual upper bound.

The proofs and exact failure scopes for these programs are in the
[cut inventory](../cut_inventory.md), [rational-center account](../rational_centers.md)
and [center constructions](../center_constructions.md). All fixtures,
candidate-generation rules and exact guards are retained in `util/`;
no numerical table depends on an unretained search or scratch file.

**Failure semantics.** All finite mathematical obligations use explicit
`Checker` guards that survive `python -O`. A failed equality, congruence,
valuation, stated inequality or parity letter raises a failure; a driver
exception or empty leg makes the entry point exit nonzero. Orbit generation
raises if its finite step cap is exhausted. Numerical diagnostics do not
decide a universal inequality or certify a floating-point optimum.

**Standing.** This is author-produced finite evidence for
[[theory/g1_tower/L3780_original_source_normal_form/_index|L3780]],
[[theory/g1_tower/L3781_cofinal_valuation_gap/_index|L3781]],
[[theory/g1_tower/L3782_general_toll_grouping_charge/_index|L3782]],
[[theory/g1_tower/L3783_rational_center_boundary_height/_index|L3783]],
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784]] and
[[theory/g1_tower/L3785_complete_cut_content_profile/_index|L3785]], and for
the exploratory [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint-clock
sketch]]. Their universal arguments remain author-recorded; no infinite
integer realizer, independent review, or growing-support loss bound is
certified by these finite programs.
