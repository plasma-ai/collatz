---
name: theory/g1_tower/L3736_complete_return_energy_overrun/evidence
desc: Exact quadratic-field products, a rational isolating interval and complete infinite-tail summation independently verify the normalized source-3 return overrun.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# theory/g1_tower/L3736_complete_return_energy_overrun/evidence

[[theory/g1_tower/L3736_complete_return_energy_overrun/_index|..]]

[[theory/g1_tower/L3736_complete_return_energy_overrun/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3736_complete_return_energy_overrun/evidence/main.py`.
The default and `--quick` have identical coverage. All source states,
polynomial coefficients and isolating endpoints are explicit in the driver.
It uses rational pairs in Q(beta), with beta^2=3beta-1, and the
repository Checker. It writes nothing and takes less than ten seconds
and 100 MiB. A failed obligation exits nonzero with or without `-O`.

The finite polynomial is multiplied against every row at cuts two and
five. Its full norms are compared with the displayed exact field values
and rationally enclosed on the correct side of the bare energies three
and six. A separate infinite-tail summation checks the formula at cuts
2,3,4,5,6,10,25,70, as well as the unique matching lag pair.
The proof of the formula for every M uses the explicit eventually
periodic trajectory; finite tests alone do not extend its quantifier.
