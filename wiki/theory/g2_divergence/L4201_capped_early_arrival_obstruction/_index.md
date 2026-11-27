---
name: theory/g2_divergence/L4201_capped_early_arrival_obstruction
title: A depth-two orbit with no smaller ancestor before descent
desc: |
  L4201: the entire shortcut orbit of 23547 has depth at most two, with
  thirteen true pd times before its first descent at step 18; none of
  those earlier endpoints has any ordinary positive ancestor below 23547.
tags: []
sources: []
id: L4201
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x,
  and d(x)=v2(x+1). Put n=23547 and y_k=T^k(n). Then d(y_k)<=2 for
  every k>=0. The least k with y_k<n is 18, with y_18=15914.
  For every 0<=k<18, m<n and a>=0 with m>=1, T^a(m) differs from y_k.
  The indices k<18 satisfying 3d(y_(k+i))-2i<=3d(y_k) for every i>=0
  are exactly {0,1,3,4,6,7,9,11,12,14,15,16,17}.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# A depth-two orbit with no smaller ancestor before descent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_proof|_proof]]: Complete forward forests certify the early-arrival and true-pd assertions for 23547.

[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence/_index|evidence/]]: Rerunnable complete-orbit certificate for the depth-two early-arrival obstruction.

***

**Standing.** Author-recorded finite exhaustive proof by Plasma AI, tier 0.
The [proof](_proof.md) reduces each infinite quantifier to a completed
finite forward orbit; the executable evidence recomputes those orbits.
No independent examination or Lean warrant is claimed.

This is a convergent control. It refutes an endpoint rule demanding arrival
before first descent for every globally depth-two orbit, even when the
endpoint can be any of thirteen actual shallow pd times. It does not refute
a divergence-specific arrival theorem or a rule allowed to wait until
descent. The
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/_index|inverse-descent sketch]]
keeps that missing divergence-specific supplier explicit.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence/main.py
```

The checker uses the shared forest helper documented in its
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/evidence/_index|evidence page]].
An unfinished orbit raises an error; a search cutoff never proves absence.

**Roadmap.** The stated finite obstruction is complete at author standing.
No whole bounded-depth divergent class is excluded.
