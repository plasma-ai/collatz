---
name: research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence
desc: "Exact affine rows, localization comparisons, conductor witnesses, descent words and forcing-dependent certificate checks."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:45:02Z
---

# research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/main.py
```

The full run takes a few seconds. `--quick` runs the same twelve checks;
there is no reduced domain. All decisions use integer or Fraction
arithmetic. The shared Checker propagates failure, also under Python
optimization. These are author checks, not an independent examination.

## Inputs and scope

`assets/root_guards.json` contains the sixteen context-root descent
words and all fifteen small-minimum descents. Every exact exponent and
endpoint is replayed; an affine composition checks each context-root
endpoint independently. `assets/modified_cycle.json` holds the entire
306-row word with the two specified adjacent transfers.
`assets/interior_witnesses.json` holds the literal forcing-19 and
forcing-181 words. These inputs were constructed from the displayed
affine formulas and ordinary trajectories; the checker validates them
rather than consuming a discovery log.

The original L2171 word is read from its committed asset by path.
No private path, temporary output, file hash, or cached success is used.

The declared finite domains are 340 exponent words of lengths one
through four over {1,2,3,4}; 10000 ordinary odd starts below 20001 with
five frozen continuation steps; every localization gap 1<=j<=12000;
288 mechanical words with K<=160 and the three stated adjacent totals;
all phase pairs of the two short rational words, the length-17 word
and L2171; the offset-cycle domain c<400, minimum<4000, period<=4000;
5840 parameterized mixed products; 23000 moving-context rows and
137512 positive bounded-shift rows; 128 factorial fixed-divisor
calculations; and the four delayed-root constructions R=1,8,32,128.
The relevant proofs give the precise restrictions inside those domains.

General statements are proved in the mathematical pages. In particular
the infinite localization comparison retains its L2921 premise, and
the root guards do not supply a uniform cover. No finite test is a
proof of L526. Native 3x-1, negative 3x+1, 5x+1, and offset clearings
retain their own sign, multiplier and forcing.
