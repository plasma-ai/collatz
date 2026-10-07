---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/semantic_depth
desc: |
  Open door: the verification program for the claim's semantic
  coverage boundary. The class sweep against the actual maps is
  finite; levels beyond it rest on the proved recursion plus
  cross-DP agreement. Holds the adversarial designs that deepen
  the semantic pinning: independent from-definitions DPs, raw-map
  sweeps at higher k, the (5,-1) corner, and per-level g_j(0)
  pinning at pre-jump levels.
tags: []
sources: []
status: open
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T21:13:19Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/semantic_depth

[[research/models_computation/survival_sturmian_cocycle_l47/doors/_index|..]]

***

**Open** (a live way in for any further verification pass; nothing
here doubts the claim). The graded fresh-context refutation review
behind
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]'s
tier 1 (as of 2026-09-18) ran three of the designs below -- the third
implementation, the off-by-one hunt and the (5,-1) corner at
k <= 18 -- and did not reach raw-map sweeps above k = 18 or direct
per-level g_j(0) pinning, which remain open here. On 2026-10-07 this
page's tier and scrutiny sentences, written before that review, were
brought to the card.

**The boundary.** The claim's evidence pins the construction against
the actual maps by exhaustive class sweep up to a finite level
(k <= 18 full mode), and against an independent second DP through
k = 40. Beyond the sweep, the counts rest on the proved recursion --
a theorem whose lift, injectivity and jump characterization the
independent reviewer re-derived by hand, and whose M_0/M_1 case
analysis and encoding bridge its grader re-derived. The honest
statement of what a semantic sweep at level k can buy: every clause
of (iii) and every count N_m(j), j <= k, checked with no shared code
path against the definition of T_{m,b} itself. The evidence's leg D
as written certifies the counts, not the class -> word bijection of
(iii) (the review's Finding 2).

**Adversarial designs worth running** (each has refuted nothing;
each is the design a refuter would run first):

- **Third implementation.** A from-definitions DP carrying
  (level, ones-count) with the survival constraint applied per level
  and no excess coordinate -- structurally different from both the
  cocycle and the class sweep. Agreement at all levels through
  k = 40 for m in {3, 5} triangulates the recursion. (The evidence's
  leg C is exactly this shape; an independent verifier should
  rewrite it from the statement, not read it.)
- **Off-by-one hunt.** The boundary "a_i >= nu_m(i) iff
  m^{a_i} > 2^i" and the jump-level list are where an off-by-one
  would hide. Attack: re-derive nu_m by direct power loops, check
  the two-sided certificate at every level, and compare the jump
  set {j : s_j = 1} against an independently computed
  floor(j log_m 2) first-difference list.
- **The (5,-1) corner.** Sweeps naturally cover (3,+1), (3,-1),
  (5,+1); the fourth rig is the one a lazy battery skips. The
  evidence's leg D sweeps all four; any deeper pass should too.
- **Boundary-mass pinning.** The per-level shed mass g_j(0) is
  semantically observable at pre-jump levels (the difference
  2 N(j) - N(j+1) at a jump); pinning the g_j(0) column directly
  from sweeps, rather than through the recursion, closes the one
  quantity the sum identities leave indirect.

**What would move the tier.** Nothing on this page. The claim stands
at tier 1 on the graded refutation review filed under its
`evidence/verify/`; tier 2 needs a Lean declaration passing the axiom
audit and an independent whole-statement fidelity audit, per the
corpus law. The designs here deepen coverage; they move no tier.
