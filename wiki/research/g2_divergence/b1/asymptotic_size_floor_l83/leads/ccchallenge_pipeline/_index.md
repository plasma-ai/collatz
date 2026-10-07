---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline
desc: |
  Open lead: the Collatz Conjecture Challenge (ccchallenge.org) is
  mechanizing the Collatz literature in proof assistants --
  Krasikov-Lagarias 2003 and Terras 1976 in formalization, Eliahou
  1993 and Bernstein-Lagarias 1996 queued for audit. Downstream
  faces: this claim's exact-LP-certification need, L119's
  kernel-grade conditional ladder venue, L46's Eliahou-genre
  comparison. Tracking-site self-report, tier-0 context; landed
  artifacts re-run, never assumed. Not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:29:16Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline

[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/_index|..]]

***

**Status: open.** Author-recorded navigation; the pipeline facts are
a tracking site's self-report and carry tier-0 context weight only.
Nothing external is consumed, and nothing here asserts standing.

**Where it points.** The Collatz Conjecture Challenge
(ccchallenge.org) is mechanizing the Collatz literature in proof
assistants, and its queue lands exactly on this corpus's named
needs. Per the project's own tracking: Krasikov-Lagarias 2003 and
Terras 1976 are being formalized, and Eliahou 1993 and
Bernstein-Lagarias 1996 are listed ready to be audited. Three corpus
faces sit exactly downstream of that queue:

- **This claim's provenance flag, at kernel grade.**
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|The
  exact_lp_certification door]] names the need -- exact-arithmetic
  certification of a Krasikov-Lagarias LP feasible point -- and a
  completed K-L 2003 formalization that checks a feasible point IS
  that certification, kernel-grade, when it lands:
  feasibility is the door's own finite certificate (a single rational
  feasible point checked against finitely many linear inequalities),
  and a kernel-checked point, on a program reconciled with the
  printed index conflicts the door records, retires part (c)'s
  numeric-LP flag at a grade even the in-tree route does not reach.
  The in-tree route to the same certificate is
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/kl_certificate_nexus/_index|the
  sibling certificate-nexus lead, which prices the exact-rational
  simplex run this pipeline would make unnecessary]]; the two are
  complementary, not competing -- whichever certificate exists first
  pays the door.
- **L119's only visible external venue.**
  [[research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization/_index|L119's
  conditional_ladder_formalization door]] wants a kernel-grade
  conditional ladder theorem -- "(floor >= 2^71 - 1) -> no m-cycles
  with m <= 91" plus per-m floor-price conditionals -- and this
  pipeline is the only visible external venue producing kernel-grade
  Collatz cycle mathematics of the shape these faces need. That door
  already directs that existing public Lean claims be vetted first,
  the task possibly collapsing to an ingestion audit; the challenge's
  audit queue is where such claims will first exist in auditable
  form.
- **L46's comparison genre, mechanized.**
  [[theory/g0_cycles/L46_records_are_rungs/_index|L46 frames its bound as
  the ladder-exact form of the classical Eliahou-style cycle-length
  bounds, independently derived and certificate-backed, with the
  Eliahou comparison consistency-only -- no source on its proof
  path]]. The Eliahou genre entering audit gives that consistency
  comparison a mechanized reference point, at zero exposure: nothing
  on L46's proof path moves either way.

Examined and excluded from this list: collatz-lab.org's Lean 4 "no
nontrivial cycle" theorem is kernel-checked but conditional on an
unproven "BakerSeparation" conjecture, so it supplies none of the
three faces -- L119's named need is floor-only-conditional, and a
Baker-conditional exclusion is a different (and weaker) object.

**What it rests on.** The corpus side is the quoted door and
standing prose of the three endpoint cards as they stand, linked
above. The literature side is tier-0 context, full citations: I.
Krasikov and J. C. Lagarias, "Bounds for the 3x+1 problem using
difference inequalities", Acta Arith. 109 (2003) 237-258
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
held arXiv:math/0205002v1 preprint on the analytic shelf]]); R. Terras, "A stopping time
problem on the positive integers", Acta Arith. 30 (1976) 241-252
([[../library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|the
held source on the stochastic-models shelf]]); D. J. Bernstein and
J. C. Lagarias, "The 3x+1 conjugacy map", Canad. J. Math. 48 (1996)
1154-1169
([[../library/bernstein_lagarias_1996_conjugacy_map/bernstein_lagarias_1996_conjugacy_map.pdf|the
held 1996 author preprint on the analytic shelf]]); S. Eliahou, "The 3x+1 problem:
new lower bounds on nontrivial cycle lengths", Discrete Math. 118
(1993) 45-56 (no held copy; citation only). The pipeline's status
lines -- what is queued, what is in formalization -- are the
tracking site's self-report and warrant nothing beyond navigation.

**Chains toward.** G2' via this claim's x^0.84 B-floor branch: a
certified K-L feasible point closes the exact_lp_certification
door's named need, and on this ladder the corpus's
verify-by-re-running discipline currently stops exactly at the
numeric-LP-grade constants. G0 via kernel-grade footing for the
cycle-exclusion ladder that L119's door prices. Both shrink the
corpus's external-reliance ledger -- literature imports becoming
kernel-checked objects is strictly less reliance, never more.
Possibility, not standing: no artifact has landed, and the lead
asserts only where mechanized external inputs will first exist.

**What would upgrade it.** When an audit completes, evaluate the
formal artifact for import as a kernel-grade external object under
the corpus evidence contract -- re-run under the corpus toolchain,
never rely on the self-report; a K-L artifact that re-runs in-tree
and checks an LP feasible point (formalizing the paper's theorems
alone leaves the numerically computed k = 11 point uncertified)
promotes this lead to a route under the exact_lp_certification door,
and a vetted cycle-exclusion artifact does the same on L119's side.
Until then the lead is navigation for where mechanized external
inputs will first exist.

**Fences.** Navigation only: nothing consumed, no statement touched,
no probe run; the three-face reading rests on the quoted door and
standing prose of the endpoint cards as they stand, and every
pipeline fact is tier-0 context from the tracking site's
self-report.
