---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/evidence
desc: |
  Replays canonical integer joins, two- and three-event carry identities,
  the complete 81-class gain boundary, signed return families, full
  monodromy, and the stated original-seed and forcing-five controls.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T19:30:53Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/evidence/main.py|main.py]]: ...

***

The deterministic [main.py](main.py) uses exact integers and fractions and
the repository's shared `Checker`. From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/evidence/main.py
```

The full check takes a few seconds, writes no files, and has no reduced mode.
Its literals and declared finite ranges are all its inputs. Failures return
nonzero under ordinary and optimized Python.

The eight groups cover the following mathematics.

- All 2047 odd sources from 3 through 4095: the complete local word,
  invariance within its odd run, normalized affine carry, resonance
  condition, and the single-zero non-connection criterion.
- The two-event carry identity at \(1\le a,b\le10\), \(1\le c\le20\),
  with the gain direction on each checked parameter choice.
- The third-event carry identity at every positive triple with
  \(3\le a+b+c\le12\), and \(f=1,2,7\). All 81 residue classes at
  total count 10 or 11 are checked exhaustively. Together with the
  stated affine monotonicity, this finite part proves those two
  uniform gain cases; the other infinite cases have written proofs.
- The complete joining paths \(1903\to903\), the failed candidate
  \(61167\to65319\), and its later repair \(61167\to55113\),
  including the original-seed comparisons and source prefixes.
- The arbitrarily signed return family's first 63 parameters
  \(2\le Q\le64\), and the expanding single-zero prefix family at
  \(1\le r\le32\). These are checks of the written general formulas,
  not proofs of their universal scope.
- Full affine monodromy on actual multi-run paths, and 360 algebraic
  closed-decoration controls with one or two runs, \(1\le d,e\le3\),
  and four initial valuation decorations. The latter are explicitly
  algebraic controls, not asserted actual cycles. Original-gcd
  retention is recomputed after clearing every denominator.
- The complete futures from 1 through 26 and the first 59 steps from
  27. This proves that no smaller positive seed joins an earlier
  endpoint of that displayed prefix, and checks all five local seeds.
- The actual forcing-five cycle and every start below its basin
  minimum 23, together with its normalized affine cycle and its
  nonintegral unit-forcing conductor.

These are author checks. They supply no independent tier and no uniform
adaptive supplier on nontrivial unit-forcing cycle basins.
