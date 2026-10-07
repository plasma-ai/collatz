---
name: research/models_computation/bounded_excess_fragments_l115/doors/sup_e_uniform_anti_coverage
desc: |
  Open door: sup_E of the certified fragment rates versus the full
  family's rate, and the uniform-in-E anti-coverage form blocked at
  the E0 = 12 crossing. A stronger certified full-family lower
  constant would reopen the mechanism; effective Diophantine
  control on the driving Sturmian slope (L328) is the input shape
  the failure analysis names as missing. A probe at L = 1024 by a
  verification pass with no retained record blocks the window
  mechanism below 19/10 for every E >= 8, leaving E = 7 the only
  genuinely undecided value; it carries no standing.
tags: []
sources: []
status: open
created: 2026-07-23T19:40:00Z
updated: 2026-10-07T20:51:20Z
---

# research/models_computation/bounded_excess_fragments_l115/doors/sup_e_uniform_anti_coverage

[[research/models_computation/bounded_excess_fragments_l115/doors/_index|..]]

***

**Open.**

**The question.** Does sup_E (certified fragment lower rate)
strictly undercut the full family's true growth rate, or do the
fragment rates exhaust it? The anti-coverage mechanism of part
(iii) needs a fragment's certified upper rate strictly below the
full family's certified lower rate; at E0 = 12 the fragment
already carries the certified 19/10, so the mechanism is
unavailable for E >= 12 against the current constant. Three
concrete reopenings:

- **A stronger full-family lower constant.** Any certified
  full-family lower rate strictly above sup_E of the fragment
  rates reopens the uniform-in-E form at once — the share bound's
  decay condition becomes available at every E. The current 19/10
  at L = 512 is a window artifact, not a known optimum.
- **The undecided value E = 7.** At L = 1024 the E = 8 lower
  certificate passes the 19/10 frontier, so by the certified-set
  nesting the window mechanism can never place any E >= 8 below
  19/10; E = 7 is the only genuinely undecided value (its exact
  bracket still straddles 19/10 at L = 1024). This probe is the
  claim card's description of an independent verification pass
  whose report, grade and record are not retained in this
  repository, so it carries no standing; at the shipped L = 512
  the undecided zone is E in {7, ..., 11}. Larger L may decide
  E = 7 — the computation is mechanical but the window products
  grow with L.
- **Diophantine input.** The failure analysis for pushing the
  window mechanism (and the related unproven window-monotonicity
  advisory) names a missing input shape: effective control on the
  continued-fraction growth of the driving Sturmian slope.
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
  supplies such control for log2 3 (an effective bound
  q_{k+1} < 360 q_k^{13.3} on its convergent denominators); the
  m = 3 driving slope is its reciprocal, an elementary transfer,
  and the m = 5 slope is not covered. It could make window-length
  choices effective instead of exploratory. Whether it closes any
  of the open forms here is unassessed — the note records the
  input's existence, not a route.

**What would NOT count.** The all-dip uniform statement is FALSE
outright (balanced-ray witness, part (iv)); no reopening can
target it. The blockage at E0 = 12 binds this window mechanism
against the current certified constant only — it is not a
theorem that uniform anti-coverage is unprovable.

**Why it matters.** Uniform-in-E anti-coverage would say the
bounded-excess hierarchy sees a vanishing share of every death
generation — the sharpest possible "fragments miss the mechanism"
statement, and the natural rate-side complement to the absolute
coverage failure of the all-ones spine.
