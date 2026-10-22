---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/drift_records
desc: |
  Exact word, positive-completion and periodic-height controls for
  global drift records. Includes a complete finite power census and
  every mandatory positive, signed and large-halo input.
tags: []
sources: []
created: 2026-10-21T14:17:20Z
updated: 2026-10-21T14:17:20Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/drift_records

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/drift_records/main.py|main.py]]: ...

***

The author checks support the finite assertions in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/drift_records|drift-record
supplier tests]]. The infinite word and nonrealization arguments are
proved on that page. The code certifies neither a divergent orbit nor
an infinite-word positive integer realization.

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/drift_records/main.py
```

The driver uses exact stdlib integer and rational arithmetic and the
shared Checker. It writes nothing, normally takes seconds to tens of
seconds, and has identical default and quick coverage. Checks remain
active under Python -O. The parent evidence driver runs the same checks.

The exact inputs and small reading pins are in `assets/cases.json`.
The inherited actual-event parameters are read from
`../assets/control_cases.json`. Neither a private file nor a success
transcript is an input. The formulas generate the full witnesses;
the binary-length and census pins check their specified finite scope.

- The first 64 fast blocks have length 23349; the first 64 coded
  blocks have length 5449. Every named checkpoint's complete finite
  suffix score is checked. Every prefix of all 128 blocks has
  nonnegative drift, their whole drifts lie strictly between zero
  and one, and the longest factors avoiding both 111 and 00 have
  lengths five and eight, respectively.
- Exact integer powers check the fractional-part separation used in
  the infinite NT proof and the drift lower bound at coded indices
  4,8,16,32,64. Independently composed carries check the fast
  blocks' additive term and its bound by four. Every coded deep
  marker is decoded back to its unique positive index.
- Six fast prefixes with 1,2,4,8,12,16 blocks and seven coded
  prefixes with 1,2,4,8,16,32,64 blocks give 13 actual positive
  completions and 170 whole-future pd checkpoints. The branch guards,
  positive endpoint and universal endpoint-tail inequality are checked,
  as are the fast family's seed lower bound and periodic divisibility.
  These are different seeds; no common divergent orbit is inferred.
- All starts and periods in the 5449-bit coded prefix are inspected
  by exact longest-common-prefix comparisons. Its 13499 start/period
  pairs give 34975 repeated powers, counting every repetition at least
  two. Every one satisfies the marker bound. Reusing one code 32 times
  fails that bound, as the uniqueness hypothesis requires. This is
  finite-complete coverage of this prefix, not of the infinite word.
- Every pair of factor starts in that prefix is also checked, without
  requiring the match to reach the time lag. All obey the marker bound;
  the first maximum in the declared displacement order has starts
  5119 and 5214 and matching length 93. Thus the finite check includes
  nonconsecutive equal factors, not just powers.
- All 17 inherited small positive 11010 events, ten maximal lift-one
  events and six unbounded-lift examples retain their actual power and
  original signed lift. All six signed mechanical-parent events do too.
  The original finite-event height inequality and actual multiplicative
  correction identity are checked on every input.
- Finite suffix records use the 256 steps after each old event. On the
  33 positive controls there are 29 successive record pairs, ten with
  equal next parity blocks. On the six signed controls the counts are
  five and one. Matching blocks here may have zero lift or small period;
  none is asserted to meet the DEEP consumer's complete hypotheses.
- The L886 input has A=1054, K=665, r=3, halo H=131, and old
  absolute lift greater than one. Its exact range inequality is checked.
  Records start at 3425, strictly beyond the right halo endpoint 3424.
  Its finite record counts are nine pairs and seven parity matches.

The finite-horizon suffix records on convergent controls are not
whole-future multiplicative minima. Their identities check the proposed
operation's finite arithmetic, not global NT or common cofinality.
No source constant, changing address, bounded repetition theorem or
orbit-dependent common lift ceiling is certified by these counts.
