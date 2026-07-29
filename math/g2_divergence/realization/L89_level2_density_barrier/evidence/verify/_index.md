---
name: g2_divergence/realization/L89_level2_density_barrier/evidence/verify
desc: |
  Second-route check for L89 from the fresh-context adversarial
  round: a two-sided Collatz-Wielandt bracket on the live-block
  restriction (confirming the 191/250 slack), the exact 3-way
  minimizer-tie structure verified by live-block identity, strict
  trace certificates separating the remaining 24 schedules;
  census_legs.py is the cleaned companion with the cap-constant,
  census-margin, deep-rigidity, and minimum-element-size legs. Exit
  0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T03:39:31Z
---

# g2_divergence/realization/L89_level2_density_barrier/evidence/verify

[[g2_divergence/realization/L89_level2_density_barrier/evidence/_index|..]]

[[g2_divergence/realization/L89_level2_density_barrier/evidence/verify/census_legs.py|census_legs.py]]:
The verifier's cleaned census-legs companion, standalone: an upper
Collatz-Wielandt certificate from its own implementation, an independent
cap-constant recompute (must be <= 907), census-margin stability at y in {907,
5000, 20000}, rigidity at k = 6, 7 -- beyond the primary's k <= 5 -- both signs
with independently recomputed integer-power decimals, and the
minimum-element-size structure leg (no census element below 1211/3).

[[g2_divergence/realization/L89_level2_density_barrier/evidence/verify/main.py|main.py]]:
The verifier's final fixed legs: a two-sided Collatz-Wielandt bracket on the
live-block restriction of sigma*, confirming the slack under the pinned
191/250; the exact 3-way minimizer tie made explicit by live-block identity
(dead-block routing cannot move the Perron root); and exact trace certificates
strictly separating the remaining 24 schedules -- no floating-point estimates
anywhere.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the realization band during L89's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier's final fixed version; its earlier drafts used
a schedule-separation bound too weak to certify minimality and were
not filed). `census_legs.py` is the verifier's cleaned census-legs
companion, delivered on its confirmation pass and filed alongside:
an upper Collatz-Wielandt certificate from its own implementation,
an independent cap-constant recompute (must be <= 907),
census-margin stability at three depths, rigidity at k = 6, 7
(beyond the primary's k <= 5) both signs with independent
integer-power decimals, and the minimum-element-size structure leg
(no census element below 1211/3). Both legs re-run at the
ceremonies that touch this claim; `census_legs.py` is standalone,
never invoked by `main.py`.

**What it closes.** The primary evidence's minimizer check passes
only because enumeration order yields the first member of an exact
3-way tie; this route makes the tie explicit (dead-block routing
cannot move the Perron root — the live blocks are identical) and is
STRONGER than an upper-bounds-only sweep: the 24 non-tied schedules
are separated by exact trace certificates, not floating-point
estimates, and the Perron root itself gets a two-sided bracket.

**Runtime.** <1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
