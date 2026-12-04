---
name: theory/g0_cycles/L2378_finite_ordinary_high_event_paths
desc: "Finite ordinary paths with actual height denominators and closely spaced high letters, without full source closure."
tags: []
sources: []
id: L2378
statement: |
  At H=40 there is a finite positive odd forcing-one path with normalized
  word (41,41), both letters reversed, and actual reduced difference
  denominator d=366503875925 dividing 2^40-1 at all three phases.
  Its final normalized difference numerator z satisfies 3z>=d.
  At H=7 the fixed 35-letter word in the proof admits infinitely many
  finite positive odd forcing-one paths starting at crossing seed W0=31,
  with actual difference denominator 127 and sum denominator 43 at every
  phase. Its two high letters have weight 37 between their outputs, while
  the sum at the intervening cut is unbounded. All these paths satisfy
  the finite band in the proof. The negative difference loop has positive
  sum fixed point 129/127, hence does not close an ordinary source.
  Neither family asserts an odd-twist primitive source or an E_min cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:45:35Z
---

# theory/g0_cycles/L2378_finite_ordinary_high_event_paths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2378_finite_ordinary_high_event_paths/_proof|_proof]]: Exact argument and limitations for L2378.

***

These paths refute high-letter regrowth or spacing deduced only from
finite ordinary grids and actual height divisibility. The H7 family also
retains seed reachability and both displayed local denominators. Its
high outputs have magnitude1 and are not eligible outputs of L2017.
The H40 path has a large final output but no asserted seed reachability.
Neither combines every hypothesis of a complete E_min source.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/normal_forms|The band and high-letter clock comparison requires the same complete source]].

**Standing.** Author-recorded, tier 0. No independent verification or
exclusion of E_min is asserted.

**How to verify.** Read the argument in `_proof.md`, then run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/main.py
```

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/_index|The evidence contract specifies all retained inputs and exact checks]].

## Roadmap

The stated result has no remaining mathematical obligation. The complete
actual-source implication remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/_index|the source-conditioned spacing and word-transport continuation]].
