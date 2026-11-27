---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence
desc: "Exact logarithm, population, closure, pair-spacing and zero-offset-tail certificates."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_certificates.py|_certificates.py]]: ...

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_pair_controls.py|_pair_controls.py]]: ...

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_two_arm.py|_two_arm.py]]: ...

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/_zero_tail.py|_zero_tail.py]]: ...

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/main.py
```

The default command runs every retained check, with no quick subset and
no output files. Dependencies are the Python standard library and
`tools.Checker`. Checks remain active under Python optimization.

- `_certificates.py` computes both capped trees through depth 800,
  encloses logarithms by 700 positive series terms and their geometric
  remainders, and checks every lower semiconvergent through each reported
  record. It certifies the explicit omitted reciprocal tail, the binary
  valley contradiction, and the finite parameter pair used by L10114.
  The same pair is retained as mathematical input in
  `assets/parameters.json`. Diagnostic floating values do not decide any
  of these inequalities. The weaker uncapped binary comparison is also
  replayed, without using its erroneous stronger floor as a premise.
- The q5, q13 and q47 controls are replayed in ordinary shifted
  coordinates. The six signature-versus-residue counterexamples read
  `closing_depth/evidence/assets/consumer_first_repeats.json`, relative
  to the parent research directory, and reconstruct both affine paths.
- `_pair_controls.py` verifies 3716 complete pair valuations on three
  exact closed words, the 40 overlap counts for lengths 1 through 8 and
  shifts 1 through 5, and changed-sign, multiplier-five and offset
  controls. These finite tests do not enumerate the enormous L10114
  sample space; its proof supplies the uniform existence argument.
- `_two_arm.py` reconstructs the three bounded-letter first tests with
  block counts (2,5), (11,29), (39,103), using the fixed binary stream
  seeds 611 and 612. It verifies exact closure, every depth-one CRT
  floor, and all pairs within 48 phases on either side of the minimum.
  Each word fails both proposed relaxations by exact rational
  comparisons. It makes no assertion about untested words or all pairs
  outside that neighborhood.
- `_zero_tail.py` checks levels 1,2,4,6,8,16; thirty actual ordinary
  paths at or above their tail thresholds; the denominator-13 reference
  word for 1,2,8,32 laps; and six complete closed controls. Modular
  exponentiation verifies the large-level prefixes without materializing
  their enormous reference integers.
- `assets/zero_offset_returns.json` retains the full input cylinders and
  both physical words for the two open interfaces reached from S(4,0)
  and S(6,0). The main checker replays every exact row, both occurrences
  of each signature and the affine return map. Both have first odd low
  exponent four. These are complete individual return domains; they
  are not asserted to cover every input or form a closed component.

The theorem proofs state the infinite implications and the exact open
links. This is author evidence, with no independent review or Lean
warrant. Expected runtime is below one minute and memory below 1 GiB.
