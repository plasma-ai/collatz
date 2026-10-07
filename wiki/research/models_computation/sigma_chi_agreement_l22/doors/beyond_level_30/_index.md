---
name: research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30
desc: |
  Dormant door: past the chi <= 30 boundary. Two distinct
  continuations — raising the bound K (pure compute, about x2.5
  classes per dip level, the audit re-runs at any K) and the full
  coefficient stopping conjecture (open; per-class audits cannot
  reach it — infinitely many classes — and it would imply no
  nontrivial positive cycles but is not known to imply convergence).
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T21:11:07Z
---

# research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30

[[research/models_computation/sigma_chi_agreement_l22/doors/_index|..]]

***

**Dormant** (the bounded extension has no consumer; the
unbounded statement needs an idea no one has).

**Continuation 1: raise the bound.** The audit is re-runnable at
any K; the class count grows by roughly x2.5 per dip level (about
1.17 million at K = 30), so K = 40 means about 1.23 billion classes
over 26 dip levels, roughly a thousand times the K = 30 audit, and
each increment moves the statement boundary outward with zero new
mathematics. Worth doing only when a consumer needs the larger
range — e.g. a certificate-family design whose validity layer
wants thresholds pinned above level 30. Until then the exact
figure 1,166,059 at K = 30 is the recorded state.

**Continuation 2: the full conjecture.** The unbounded statement —
sigma(n) = chi(n) for every n > 1 with chi(n) defined — is the
coefficient stopping conjecture, open. The per-class method of
the claim cannot reach it: there are infinitely many first-dip
classes, and the audit's strength (exact margins at every class)
is precisely what fails to generalize — the per-level minimum
margins are large at high levels (24,159,191,040 at j = 29), though
not monotone in j, but no proof that they stay positive at ALL
levels is known, and a single
future class with rho_p >= n_min d_p would break the equality
there. What a proof needs is a lower bound on n_min d_p - rho_p
uniform in the class, which current technology does not give. The
conjecture would imply no nontrivial positive cycles and is not
known to imply convergence — it does not by itself exclude
divergent orbits. The per-level minimum margins the audit computes
at all 19 levels (four of them pinned in the claim's evidence) are
the natural calibration set for any candidate uniform bound.
