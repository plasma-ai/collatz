---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/evidence
title: "Exact positive-approximation and scalar checks"
desc: "Recomputes the approximants, same-power certificates, actual controls, selection counterexamples, filter costs and exact cylinder-height repair."
tags: []
sources: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T07:38:17Z
---

# Exact positive-approximation and scalar checks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/evidence/main.py
```

The full deterministic check normally takes under a minute and has no
partial mode. Every obligation uses explicit Checker checks or exceptions,
including under python -O. It writes only disposable output/results.json,
which is ignored and never read as evidence. No network, new dependency
or private working path is used. Integers and fractions decide all
mathematical checks; floating logarithms only display diagnostics.

## Inputs and checked scope

The exact words, powers, polynomials and periodic parameters are in
main.py and util/. The two ordinary nonpower witnesses are read by
repository-relative path from the existing
terminal_bank/evidence/assets/weak_fake.json and strong_fake.json
under bounded_depth_returns. Paths resolve from the script, independent
of the caller's current directory. No cached output is a premise.

- **Scalar limits:** the fixed-source 23/32 discrepancy at N=122420;
  nonanalytic repetition differences at N=5334230 for k=1,...,12;
  three primitive slopes at k=16,24,32; four separately labelled
  ordinary sources approaching one fixed two-adic root.
- **Minimum height:** five exact counterexamples to the coefficient-box
  comparator; the repaired minimum compared with every smaller odd
  denominator for all 189 words of times six through 24; the census
  through time 44; all prefixes of the three fixed source fixtures.
- **Filters:** all 1022 binary words of lengths one through nine,
  named longer recurrences, three dyadic multiplier families through
  m=256, and (1-X)^r for r=1,...,8 on three named codes. The costs
  include original source and initial coefficients and the actual
  common refund. These are construction tests, not global optima.
- **Literal transport:** N=122420 and 5334230, two mixed power words,
  seven periodic endpoints with unchanged n,C and literal first failure,
  both nonpowers and the literal quinary prefix. Every accepted cut
  is replayed, and filtered valuations pay their source multiplier.
- **Approximants:** exact finite error 3th, positive value, odd reduced
  denominator and the sharper denominator bound for h=2,4,8,16,32
  in each of the three ternary alphabets and the quinary 23/32 pair.
  Ordinary-power realizers of lengths 8,16,32 are replayed. For each
  alphabet, the length-32 source is held unchanged for h=2,4,8.
- **Selection:** the anchored degree failure, the unique negative
  approximant, both positive repairs, and the original powers shared
  by each failure and repair. A bounded coefficient search for the
  six named codes records its finite scope. The positive-cone lattice
  counterexample is explicitly not a claimed macro history.
- **Native controls:** the positive signed cycle x=5,7,10,5 and its
  zero centre; the full quinary prefix from 14743768 to 214550063188;
  both actual nonpower source heights. Required power and periodic
  fixtures lacking the Thue-Morse guard are not treated as exclusions.

The infinite proof of
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|the scoped Thue-Morse exclusion]]
is the stated author argument, not a consequence of these finite tests.
No independent verification tier is awarded. These checks do not prove
the imported Bugeaud-Laurent theorem, a uniform positive-selection
theorem, W6/D12, a full boundary/count consumer or unrestricted H2.
