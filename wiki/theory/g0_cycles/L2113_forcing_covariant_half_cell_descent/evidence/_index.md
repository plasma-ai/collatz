---
name: theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence
desc: "Exact source lists, coupled equations and complete minimum-bounded iteration certify two empty half cells despite integral unit differences."
tags: []
sources: []
created: 2026-10-26T12:54:00Z
updated: 2026-10-26T13:26:54Z
---

# theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence

[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|..]]

[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/main.py
```

The [inputs](assets/controls.json) are the exact integer values and exponents
of the 3x+125 and 3x+251 source cycles, their target parameters, integer
minimum bounds and complete expected return lists. They were obtained by
finite orbit discovery. Discovery cutoffs have no role in the retained
proof: the source lists are replayed exactly and every possible target
minimum is checked by the [entry point](main.py).

The check establishes least source periods by distinct values, verifies
every exact valuation and inverse equality, computes both normalized
coordinates and their coupled unit equations, and checks the positive
word and antiperiodic boundary conditions. It verifies the small seeds
of the first source and primality of the second forcing.

For each target cell the exact power inequality on the owning proof page
is checked first. The verifier then iterates every positive odd start
strictly below its bound for exactly t steps, without early exit or
trajectory-size cutoff. It compares the complete return list and rejects
every return with the required exponent total. This is an exhaustive
certificate of the two empty cells, not a claim that a sampled search
found no cycles. All arithmetic is integral or rational; no logarithm
estimate, external convergence result or floating point computation is
consumed.

Known sign and multiplier cycles and the forcing-59 normalization
distinction are checked separately. A [forcing-47 comparison](assets/natural47.json)
retains a primitive source with an occupied half cell, but no integral
target among its normalized alpha, beta and adjusted-window candidates.
The check enumerates all 1716 ordered half words, verifies the 20 integral
targets, and rejects all eight cyclic classes of natural candidates.
This is a separate selection failure, not another empty-cell witness and
not a source satisfying the stronger minimum hypothesis of L2113.
The code remains active under Python
optimization. Passing it does not establish the literal forcing-one
selector or an independent verification tier.
