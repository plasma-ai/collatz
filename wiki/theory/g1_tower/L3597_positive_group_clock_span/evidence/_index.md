---
name: theory/g1_tower/L3597_positive_group_clock_span/evidence
desc: Exact exhaustive partitions of fifteen finite integer reset chains retain source absorption, clock spans and full primitive gcd costs.
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T11:22:17Z
---

# theory/g1_tower/L3597_positive_group_clock_span/evidence

[[theory/g1_tower/L3597_positive_group_clock_span/_index|..]]

[[theory/g1_tower/L3597_positive_group_clock_span/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L3597_positive_group_clock_span/evidence/main.py
```

The same command with `python -O` retains all checks. The driver uses only
the installed shared harness and Python exact integers and fractions. It
takes a few seconds, with hardware-dependent timing, and writes disposable
data to ignored `output/` or the explicit `--outdir`.

For each seed in

```text
2, 6, 8, 14, 26, 54, 94, 27, 7, 31, 127, 2047, 32767,
2147483647, 9223372036854775807
```

the program follows the actual orbit to an even state, then composes eight
complete even-gap/odd-run resets. It forms the full integer source and
tolls, merges adjacent inverted ternary phases by exact addition, and
absorbs the finite high-phase initial prefix into the source. It checks
the exact reset identities and all prefix valuations; no pd status or
infinite H1 continuation is claimed.

Every partition into at least two nonempty groups of each resulting row is
tested, 75847 in total. Checks cover the common prime powers, proof-only
source-prefix replacement, unique group extrema, positive span cost,
interval coverage, full primitive H/W formula, the general and singleton
span bounds, and the late-source comparison when the source group contains
the final toll. Every partition also checks the exact remaining-source-phase
identity. Every source-last case checks both divisibilities that reduce the
bound to Z/t_0, with no common-gcd exception. Of the tested partitions, 121 have nonunit common outside
content. The named seed-31 two-group example is recomputed from the orbit,
not loaded from a success log.

The exact signed pair (9,-8) detects loss of positivity. The free-coefficient
triple (99,6,44) detects a false consecutive-partition restriction; it is
not asserted to be an actual reset row. A separate three-reset actual
prefix from seed three gives primitive relation (-4,3,1) with an
earlier-ending source group: its gain four exceeds its full carry ratio
256/81. This checks the necessary final-toll hypothesis in the zero-phase
ceiling. The theorem's arbitrary-order
warrant is the [written proof](../_proof.md), not the finite domain.
No root-exclusion, H1 mesh selection, universal gcd bound or higher tier
is certified by this replay.
