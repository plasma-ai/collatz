---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/evidence
desc: |
  Canonical words check one-bit anticipatory paths, their finite-window
  projection, a signed path bound, the depth-one calibration and the
  full carry-one boundaries. The uniform obstruction consumes L958.
tags: []
sources: []
created: 2026-10-21T22:03:33Z
updated: 2026-10-21T22:03:33Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/evidence/main.py
```

For every positive integer below 4096 the driver constructs the selected
path with one future bit, checks all triangular-support transitions,
and compares its exact edge features with the initial/triple/terminal
formula. Every repeated three-bit profile and low residue must retain
the same selected features. This is a finite test of the projection;
the all-window argument is written on the parent page.

An explicit signed rational family checks that selected weights do not
exceed an independently evaluated max-plus row product. A second family
has exact rank `2 bitlength(n)-1`: it passes the support test but fails
`3 -> 5`. With unit entries the constant-state-two selector instead
gives length plus parity and passes every allowed depth-one step in
the declared input range. Inputs or outputs at the one-bit boundary
are included.

The 128 carry-one controls have a constant zero or one tail of length
one through 64, then a canonical most significant one. Their output
is compared with the actual shortcut value after the complete carry
flush. A negative input is rejected.

The all-window obstruction depends on L958 at author tier 0 and its
disclosed L957 premise. Its separate exact finite witness is replayed
with:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence/main.py
```

No source game theorem or solver result is a premise. Both local
modes have the same scope and write no files. Arithmetic is integral
or rational with the standard library and `tools`; the expected
runtime is a few seconds. Failure propagates under optimized Python.
The controls provide no depth-two certificate or SAT exclusion.
