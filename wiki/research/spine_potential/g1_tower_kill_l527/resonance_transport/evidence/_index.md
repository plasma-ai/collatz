---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence
desc: |
  Exact finite checks of a wrapped survivor, signed pole progressions,
  general-argument ladder forms, single defects, charged dense corrections,
  and actual finite integer realizers. No truncated global inference.
tags: []
sources: []
created: 2026-10-26T18:11:00Z
updated: 2026-10-26T18:20:42Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence/main.py
```

The entry point uses Python integers and exact fractions, the standard
library, and `tools.Checker`. It needs no external files, cached outputs,
or private paths. Its finite scope is:

- The actual M=329 to M'=93 wrapped survivor, including the failed raw
  strength and the surviving canonical record.
- Signed pole resets at d=2, increases h=2,4,6,10 and decreases h=2,6,10;
  twelve consecutive resonant exponents at each bank, with exact affine
  pullbacks and centered offsets. No maximum over untested exponents is
  asserted.
- General-z ladder forms for (d_0,c)=(3,1),(20,1),(3,2) and
  n=8,16,24,32, with m=floor(3n/5). It verifies integrality, odd B,
  the exact form valuation, and four single-defect positions per form.
- Actual finite realizers of 20,40,80 resets at d_0=3,20, including
  their full reset chains, terminal oddness, and the bank-height cost.
- The dense correction at d_0=3,n=8,16,24,32, including its reduced
  denominator, exact valuation, and failed height inequality; and a
  constant-depth control outside the ladder family.

The general theorems and aggregate asymptotics are arguments in the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/signed_aggregates|signed
aggregate page]] and
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ladder_deviations|ladder
deviation page]], not conclusions from this finite grid. Packet examples,
all their subsums, and the cyclic signed controls are checked separately
by
[[theory/g1_tower/L3531_clock_bounded_signed_packets/evidence/_index|L3531's
evidence]]. No independent mathematical verification or L527 proof is
claimed. Expected runtime: seconds to about a minute, depending on the host.
