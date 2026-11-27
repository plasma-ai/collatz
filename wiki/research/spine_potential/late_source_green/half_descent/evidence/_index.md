---
name: research/spine_potential/late_source_green/half_descent/evidence
desc: "Exact finite carries, half-descent boundaries, complete even-tail constants and actual integer row witnesses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:26:00Z
---

# research/spine_potential/late_source_green/half_descent/evidence

[[research/spine_potential/late_source_green/half_descent/_index|..]]

[[research/spine_potential/late_source_green/half_descent/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/half_descent/evidence/main.py
```

The default check is complete at its declared finite scope, takes under a
minute, and uses under 1 GiB. Python's standard library and the repository
tools package are its only dependencies. All failed obligations produce a
nonzero exit, including under Python -O. No cached output is read.

The parameters in `assets/parameters.json` retain the exact displayed first
half descents and coasting witness. The larger coasting witness is constructed
from (A,B,J)=(41,65,60), its unique finite parity residue and the positive
modulus lift defined in `util/closures.py`. Its 3901 actual steps are replayed;
its ultimate future is not assumed to terminate. The new-center family uses
J=3,35,67,99,131; its seven steps and each intervening first-half guard are
checked. The upper bound on its complete even resolvent is analytic in
[[theory/spine_potential/L8954_even_resolvent_domination/_refutation|the infinite-tail argument]];
the checker verifies its exact constants and finite low-valuation instances.

The ordinary control panel is 1,2,3,13,20,27,31,703,63728127,
193750432677795965819, the moving sources 2^J-1 for
J=8,16,32,64,96,128, and 3^J-1 for J=8,16,32,64. It checks their complete
distinct prefixes, carry identities, odd-run guards, completed half descents,
band movements, and the known cycle tails where used. This finite termination
check says nothing about untested sources. The symbolic inventories use
(original source, ordinary time, odd count), so equality is exact without
rounding fourth roots. The additional paid-window inventory retains the
original head threshold, including resets exactly at the finite horizon.

The un-killed incoming measure from sources at most 4096 is a floating point
diagnostic only. It includes each source's full known cycle tail; neither its
mass nor its numerical head cost is an infinite norm certificate. The native
minus cycle coefficient 9/8 and the native-five fractional-moment loss are
checked exactly. The complete band [16,32) at time 11 has exactly the surviving
head sources 27 and 31, at 91 and 103, proving the recorded one-step expansion.

The [[theory/spine_potential/L8953_half_descent_green_identity/_proof|identity and source-moment proof]]
and [[theory/spine_potential/L8956_paid_half_descent_windows/_proof|paid-window proof]]
carry their universal quantifiers. The
[[theory/spine_potential/L8957_late_head_summability/_index|late-head sum remains open]].
All evidence here is author-recorded; no independent or Lean standing is claimed.
