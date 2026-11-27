---
name: research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30
desc: |
  Dormant door: past the chi <= 30 boundary. Two distinct
  continuations — a larger bounded range (published to chi <= 2592
  by Terras 1976, proved to 5754 at author standing by L6003;
  raising this audit's K adds a per-class certificate, not range)
  and Terras's coefficient stopping conjecture (open; per-class
  audits cannot reach it — infinitely many classes — and it would
  imply no nontrivial positive cycles but is not known to imply
  convergence).
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-10-31T22:10:48Z
---

# research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30

[[research/models_computation/sigma_chi_agreement_l22/doors/_index|..]]

***

**Dormant** (the bounded range already passes K = 30 in the
literature and in L6003, and no consumer needs this audit's
per-class certificate beyond it; the unbounded statement needs an
idea no one has).

**Continuation 1: a larger bounded range.**
[[../library/terras_1976_stopping_time_problem/_index|Terras 1976
concludes sigma = chi for every n >= 2 with chi(n) <= 2592 (the
paragraph after his Table C, notation swapped)]], from his Mini-Max
theorem's per-level thresholds (one extremal class per level:
Theorem 2.6, Corollary 2.8, Theorem 2.10, Table C) and the machine
tabulation of 3 <= n <= 250,000 that his paper reports.
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003
proves the agreement through chi <= 5754 at author standing from
L6002's maximal first-dip carry]]. The claim's audit re-runs at any
K, but its class count grows by roughly x2.5 per dip level (about
1.17 million at K = 30; about 1.23 billion over 26 dip levels at
K = 40, roughly a thousand times the K = 30 audit). That is the cost
of this per-class method, not of the range, which the extremal-class
method reaches with one class per level. Raising K here would add an
exact, retained, re-runnable per-class certificate for a range that
the literature supports with 1970s computation and L6003 supports at
author standing. An independent review of L6003 is the route to a
reviewed larger range. Until a consumer needs the per-class
certificate, the exact figure 1,166,059 at K = 30 is the recorded
state.

**Continuation 2: the full conjecture.** The unbounded statement —
sigma(n) = chi(n) for every n > 1 with chi(n) defined — is
Terras's coefficient stopping conjecture (his Conjecture 2.9), open.
The per-class method of the claim cannot reach it: there are
infinitely many first-dip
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
