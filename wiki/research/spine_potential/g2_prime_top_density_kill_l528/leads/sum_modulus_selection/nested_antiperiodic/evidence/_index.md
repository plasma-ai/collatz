---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence
desc: |
  Exact replay of one literal two-channel window: integer order,
  actual jump, direct and recurrence ranks, full signed-run scan,
  first-stage label edges, corruption controls and proof constants.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:19:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/main.py|main.py]]: ...

***

This evidence belongs to
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|L773's
construction]] and its
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/_index|selection
sketch]]. It is author evidence, not an independent verification record.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/main.py
```

The default run is the full check, normally a few seconds. It uses
integer and rational arithmetic and python-flint over F_5, on one
thread, and writes no output files. The shared `tools.Checker`
reports failure through a nonzero exit, including under `python -O`.

The two sign strings in `assets/first_stage.json` are the complete
literal input. No random generator, private file or cached success
record is required. The driver reconstructs the entire 1314-sign
prefix and proves the integer coefficient equations for
`Q=1+X^196+X^242+X^438` throughout positions 439 through 1314.
It checks the two top cyclotomic gcds, the reduced denominator
degree 438, and the proper difference numerator.

For the actual jump from complexity 437 to 438 at input lengths
874 and 875, it also solves recurrence systems at the claimed
order and one order below. Their rank pairs are, respectively,
`(437,437)/(436,437)` and `(437,437)/(437,438)`. These provide
a separate minimality check from the Berlekamp--Massey profile.
At r=438, the actual matrix and its ones-row augmentation have
ranks 438 and 439.

The complete signed-run scan covers all lags `1<=k<1314`,
both signs, and all maximal intervals. Its 432095 runs have
maximum `1750R-231(i+k)=8918`, attained at
`(i,k,R,sigma)=(16,6,8,-1)`. The exact comparison
`243^250>2^1981` gives beta>231/250, so
`E_438<8918/250<438/10`.

All 647145 edges in the first-stage channel selection are
checked for distinct seed labels, and the maximum label
multiplicity is seven. This is a finite first-stage test; the
multiscale graph argument is the written proof. The driver also
checks the first three deterministic period pairs without
generating their later sign prefixes, the field-order anchors,
and the rational inequalities controlling the effective tails.

The finite helpers for the complexity profile, recurrence-system
ranks, window ranks and signed runs are imported read-only from
`primitive_order_basis/evidence/util/primitive.py`, inside
the parent `sum_modulus_selection/` collection. Their actual
path is resolved from the driver, independent of the current
working directory. They are author algorithms; no independent
standing follows from reuse.

Failure controls change mathematical inputs: flipping the last
source coefficient or removing a selector term must break the
order equations; the index immediately before the named jump
must fail the strict-jump test. Wrong seed lengths, signs,
recurrence ranks, gcds, score maxima or schedule values also
fail their corresponding checks.

The separate three-block application has an additional finite
check. Exact affine composition gives the translations 2348
and 1736 for 223 and 322. For every binary source prefix of
length one through seven, 254 prefixes in total, literal
shortcut parity-cylinder inversion agrees with the new seed
formula modulo `2^(10m)`. Reversing the source sign in the
formula is rejected in every case. The modulus units and
the exponential forcing margin are checked by exact integer
comparisons. The 222/322 calibration also checks the different
slopes and their common translation 217/128. This tests the new
constants and conventions;
the infinite forcing deduction is proved on the application
page.

The infinite almost-sure statement, all-scale bound, uncountability,
computability and irrationality are mathematical deductions in
L773's proof. The exhaustive effective seed search is not run.
This literal finite seed is not claimed to be its output.
