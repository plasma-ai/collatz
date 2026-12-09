---
name: research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence
desc: |
  Exact-integer evidence for the demand-law lead: the affine-square
  identity (conductor projection + lift invariance, every nonzero
  word to length nine, both signs); the band-greedy witness word
  from its stated rule; the seed cylinder by hop-by-hop lifting with
  per-step uniqueness; branch dictionary, parity selector, growth
  band, single-datum collapse; the conductor scan; the 3n-1 ALLOW
  and trivial-cycle witnesses; the lane-closure family with the
  all-ones certificate. Eight firing mutations.
tags: []
sources: []
created: 2026-07-30T12:00:00Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence

[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence/main.py|main.py]]: ...

***

`main.py` runs every family. The CARRY depth defaults to `--max-n 600` so the
leg is seconds long; the lead's filed measurements are at `--max-n 6000`, which
the same driver reproduces.

```sh
uv run --no-sync python wiki/research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence/main.py rerun-default --max-n 600
uv run --no-sync python wiki/research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence/main.py rerun-filed --max-n 6000
```

The mutations convicted (each must fail, or the leg exits nonzero):

1. reverse the sign of `δr` in the affine square — refuted at
   `(P,Q,C,r,s) = (9,4,5,3,8)`;
2. read the greedy comparison with the inequality reversed — the mutant word
   leaves the band `|ρ − τ| < 1`;
3. drop the endpoint-parity clause from the cylinder (divisibility modulo `Q`
   only, keeping both lifts) — the two lifts `r̄` and `r̄ + Q` have opposite
   endpoint parities, so the modulo-`Q` class does not encode the word;
4. use the sign-blind circular representative — it collapses to 1 at the
   `N = 74` seam;
5. assert a sign-blind universal exclusion of zero conductor residue — refuted
   by the 3n−1 17-cycle's genuine positive fixed point;
6. claim a seed-floor bound uniform over the gap-one depth-{1,2} alphabet —
   refuted by the trivial cycle's anchor word, whose floor is 1 at every depth;
7. drop the high-lift hypothesis from the odd-jump law (claim the `r̄` jump
   multiplier is odd at every index) — refuted at a low-lift index with an
   even jump;
8. extend the all-ones segment past the seam (claim `r̄_75 = Q_75 − 1`) —
   refuted by the exact certificate at `N = 75`.

At `--max-n 6000`, `report.json` writes the complete measurement payload used
by the lead: high-lift count, both digit histograms and their exact rational
chi-square values, the four `r_bar/Q` bins, the exact minimum ratio and its
index, and the terminal bit lengths. Thus the prose is reproducible from the
driver rather than a committed output. The finite calculation is computational
evidence only; it proves no asymptotic nonavoidance claim.
