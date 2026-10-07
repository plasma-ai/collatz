---
name: research/wall/wallk/slack_frontier_law_l262/doors/spine_growth_residual
desc: |
  Open door of L262: the asymptotic fate of the failure frontier
  sigma_fail(r) turns on the growth of the cheapest INTO-u spines
  B_u(r) over the beater anchor sets, both signs, exactly so as far
  as the frontier law holds (proved for r <= 7 only). The executed
  increments wobble irregularly (c = -1: 3,2,2,2,2,1; c = +1:
  4,1,1,2,3,2, no period visible), a constructive floor
  B_u(r+1) >= B_u(r) + 1 holds on doubly-defined cells, and
  widening-vs-collapse is read off min_u[e_u + B_u(r)] - s r. No
  growth law, no mechanism.
tags: []
sources: []
status: open
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T22:38:36Z
---

# research/wall/wallk/slack_frontier_law_l262/doors/spine_growth_residual

[[research/wall/wallk/slack_frontier_law_l262/doors/_index|..]]

***

**The question.** What is the growth law of the cheapest INTO-u
spine tables B_u(r) -- equivalently, of the beater-entry minimum
min_u[e_u + B_u(r)] -- as r grows, for each sign? The frontier law
of [[theory/wall/wallk/L262_slack_frontier_law/_index|L262]] reduces the
asymptotic fate of the failure frontier to exactly this, as far as
the law itself extends (it is proved for depth pairs r <= 7 only):
since sigma_fail(r) = min_u[e_u + B_u(r)] - s(r + 1), the -1
frontier keeps widening iff its spine minimum minus r tends to
infinity, and the +1 frontier stays bounded iff its spine minimum is
2r + O(1). Average per-rung rates do not decide either case at the
boundary: a minimum growing at exactly one per rung on average can
still widen or not, depending on the lower-order term. The
widening-vs-collapse dichotomy between the two signs -- the entire
qualitative difference the refuted monotone stakes tried to
legislate -- is this comparison of spine growth with s, and nothing
in the window decides it.

**What is known.** The executed data bars every simple answer. The
per-rung increments of the unrestricted minimum are 3, 2, 2, 2, 2, 1
at c = -1 (over values 7, 10, 12, 14, 16, 18, 19) and
4, 1, 1, 2, 3, 2 at c = +1 (over 5, 9, 10, 11, 13, 16, 18): no
constant rate, no visible period through r = 7, and per-anchor
increments dB_u(r) wobble through {1, 2, 3, 4}. Two structural
facts constrain the answer: the constructive monotone floor
B_u(r + 1) >= B_u(r) + 1 on doubly-defined cells (each deeper
cheapest chain extends a depth-r chain by at least one letter), so
each sign's spine minimum grows at least one per rung; and the
achiever sets stabilize in-window (u = 11 dominant late at c = -1,
u = 5 from r = 2 at c = +1) while remaining non-unique in general --
the r = 4, c = -1 frontier is an exact entry tie, so any growth law
must be stated on values, never on achievers.

**Shape of an answer.** A closed form or asymptotic rate for
B_u(r) at the stabilized achievers (u = 11 and u = 43 at c = -1,
u = 5 at c = +1) would settle the dichotomy; short of that, any
proof that the c = -1 spine minimum minus r tends to infinity
(widening persists) or that the c = +1 minimum is 2r + O(1)
(collapse floor bounded), together with the frontier law at every
depth, would decide one side. The cheapest depth-r chain INTO a fixed u is
a shortest-vector-type question in the realized residue-class
structure of backward words, and the equal-slack loci at r = 1
([0, 2, 4] both signs, stable to E <= 30) suggest the ladder side
is rigid -- the volatility lives entirely in the spines.
