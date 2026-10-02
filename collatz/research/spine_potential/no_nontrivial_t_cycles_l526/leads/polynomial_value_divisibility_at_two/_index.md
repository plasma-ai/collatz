---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/polynomial_value_divisibility_at_two
desc: |
  Open lead (reformulation, equivalent, trivial bridge): with
  f(x) = x^A - (x+1)^K and F_w(x) = sum_j (x+1)^(K-j) x^(q_j), the
  corner closure demand is exactly "f(2) | F_w(2) for some admissible
  w" — divisibility of one polynomial value by another at the single
  point x = 2, the +1 being the substitution 3 = 2 + 1 itself. No
  published theorem forces structure from divisibility at one point;
  filed as the clean frame and natural home for any future
  polynomial-abc-at-a-point progress.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/polynomial_value_divisibility_at_two

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: open.** Tier-0 throughout; a reformulation entry under the
anatomy contract, with its implication direction and bridge obligation
stated here.

## The statement, and its bridge

Set f(x) = x^A - (x+1)^K and, for a positive word w with odd-step
positions q_j, F_w(x) = sum_{j=1}^{K} (x+1)^{K-j} x^{q_j}. Then via L2
(tier 0, read live from `collatz/lemmas.md`) the corner closure demand is
EXACTLY: f(2) | F_w(2) for some admissible w. Implication direction:
equivalent. Bridge obligation: zero — the identity is the cycle
equation itself evaluated at x = 2, with 3 = 2 + 1 carrying the +1 as
the substitution. Since gcd(A, K) = 1 (a convergent pair at the
corner), f is genuinely non-factorable exponential-form data.

## What it opens, honestly

The vocabulary of value-versus-polynomial divisibility at a point.
The survey record behind this entry found NO published theorem forcing
structure from divisibility at one point — known results need
divisibility at many points — and reduction mod f blows coefficients
up, so no size collapse is available; Mason-Stothers reaches only the
syntactic (polynomial-identity) branch. The frame is filed because it
is clean, previously unstated in-tree, and the natural home for any
future "polynomial abc at a point" progress: a theorem of that shape
would consume this entry directly.

## Lens, twin, fences

Sign-site: the +1 is the substitution x + 1 at x = 2 — the frame keeps
it literal rather than dissolving it. Twin: replacing (x+1)^K's sign
data transports the frame to the 3n-1 twin, where the divisibility is
REALIZED by the inhabited small cycles — any instrument built on this
frame must fail there for a nameable reason before it is credited. Names no
divisor of f(2) = 2^A - 3^K = Delta (fixed-conductor respected); no
expected count; no real relaxation (L5/L118/L167 respected, tier 0
read live).
