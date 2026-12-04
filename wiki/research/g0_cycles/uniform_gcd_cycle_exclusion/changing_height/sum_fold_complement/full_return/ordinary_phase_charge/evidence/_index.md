---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence
desc: "Exact replay contract for the ordinary phase-charge claims and their controls."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py|main.py]]: ...

***

Run from the repository environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/main.py
```

The default checks the full retained inputs; there is no quick mode. It uses
exact Python integers and fractions, the existing literal source constructor
in `sum_fold_complement/evidence/util/exact_tools.py`, and the maintained
native/H49 functions in `exchange_families/evidence/util/one_defect.py`.
It also compiles and runs `util/h31_delay.c` with `cc -O2 -Wall -Wextra`;
a C compiler with 128-bit integer support is required. Missing tools, wrong
paths, exhausted finite tests, overflow and failed obligations exit nonzero.
Checks remain active under Python `-O`.

The default takes a few seconds to tens of seconds on an ordinary workstation
and stays below 2 GiB. `--samples` additionally repeats the deterministic
5982-source identity test (5931 nonidentity reversal proposals) and the 3500-source rational-return sample. Those
bounded samples are exploratory checks; no universal conclusion uses their
counts. Large runs may use the repository memory wrapper.

## Inputs and checked clauses

- `assets/return_graph.json` retains every edge of the fixed H3,d1163 head,
  expanding loop and tail. The checker verifies exact valuations, signs,
  all first-seed conditions, fixed peak and eligible outputs, and regenerates
  three complete primitive positive rational sources from their words.
- `assets/mixed_source.json` specifies the full H8 sum root, flags and group
  cuts. All original phases, forcing, both full conductors, pair clocks,
  common losses and terminal gains are freshly reconstructed. The input's
  auxiliary mean numbers are compared with the reconstruction, not accepted
  as a success receipt.
- `assets/identity_failures.json` gives exact word and flag inputs for three
  failed conductor symmetries. Both old and new denominators are recomputed.
- The local families are generated from the congruences in L2377, at the four
  stated heights and the separate H37 denominator. All inverse grids, physical
  exponents, terminal clocks and actual denominators are checked. The 12 escape
  examples also check distinctness of every listed physical phase.
- All 254 finite power-gap cases and both exact tail-induction comparisons
  are checked. The infinite tail uses the qualified L328 premise; this program
  does not verify Rhin's published proof.
- Both H31 loops are replayed without expanding a huge full-source numerator;
  their exact clocks and modular guard computations justify the compressed
  construction. The seven native sign/multiplier cycles, local (213,35) path,
  six actual-height resets and complete H49 one-defect certificate are replayed.

Outputs and the compiled C executable go only to ignored `output/`.
No cached result is an input. The infinite arguments are on the claim pages;
finite tests do not certify them. No result asserts an ordinary forcing-one
cycle, seed reachability for a local lift, or an E_min exclusion.

`assets/README.md` and `util/README.md` describe the files in those
folders.
