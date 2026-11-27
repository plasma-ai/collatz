---
name: research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure
desc: |
  Open approach: close the consecutive germ face at depth thresholds
  w >= 3 for all mantissas (F_W-FIXED-POINT-FREE). The face reduces
  to a one-variable fixed-point question F_w(m) = m; certified empty
  for m < 2^31 at w in {3, 4} and m < 2^20 at w = 5 in the earlier
  record (re-run in this tree for odd m < 2^16), open beyond.
tags: []
sources: []
status: open
created: 2026-07-23T20:10:00Z
updated: 2026-11-25T07:28:20Z
---

# research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure

[[research/g1_tower/consecutive_germ_empty_l378/doors/_index|..]]

***

**The question.** L378 empties the consecutive germ face at depth
threshold 2: both endpoints deep (v >= 2), interior all depth 1. At
threshold w >= 3 — both endpoints of depth >= w, interior allowed to
contain points of depth 2 through w - 1 — the corridor argument does
not close: the interior is no longer a strictly decreasing = 1 mod 4
walk, and the theorem says nothing.

**The reduction.** Consecutive pairs at threshold w split exactly as
at w = 2: a start of depth d > w lands adjacently at (d - 1, 3m) —
never a germ return — and a start at depth exactly w determines its
successor mantissa as a one-variable function F_w(m) (follow the
orbit from x0 = 2^w m - 1 until depth >= w recurs; every step is
forced). The threshold-w consecutive germ face is therefore empty iff
F_w has no odd fixed point: the named question is
**F_W-FIXED-POINT-FREE**. At w = 2 the fixed-point freeness is L378's
theorem, giving the reduction a proved base case and a
zero-shared-code corroboration route.

**Status: open** — the earlier record certifies the face empty by
exhaustive scan for m < 2^31 at w in {3, 4} (start values through
2^35) and for m < 2^20 at w = 5, and finds no consecutive-deep germ
return at v >= 5 with window length s <= 34 for any m. This tree
carries those figures as history, as L378's standing does (the last
with no evidence here), and re-runs the scan only at the bounds the
machine leg below states. All-m closure at any single w >= 3
is the open problem; nothing known obstructs it, but no mechanism of
the w = 2 proof survives the interior depth-2 points.
[[theory/g1_tower/L427_recycling_funnel/_index|The recycling funnel tracks
this closure as a named open gap of its germ leg]]. A known
alternative route through multiplicative-order floors is
Artin-genre — conditional on order lower bounds outside this corpus'
evidence discipline — and is not pursued here.

**Machine leg.** This door has no evidence folder of its own: check 8
of [[theory/g1_tower/L378_consecutive_germ_empty/_index|L378]]'s
`evidence/main.py` re-runs the fixed-point scan for w in {3, 4, 5} and
odd m < 2^16 (m < 2^12 with `--quick`) directly from the orbit
definition of F_w — no closed form consumed — and confirms zero fixed
points in range.

**Background note.** The Artin-genre order-floor route
named above was set aside as conditional on multiplicative-order lower
bounds outside this corpus's evidence discipline. The release preprint
[[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]]
removes one conditionality in that genre: unconditionally (an unrefereed
manuscript; claims checked, proof not verified), every large open dyadic
interval (x, 2x) holds at least c x/(log x)^2 primes p with
ord_p(2) = p - 1. That is a thin supply of primes at which 2 has maximal
order, not a lower bound on ord_m(2) at the moduli a route through F_w
would meet, and the route's needed statement is not yet specified; so the
route stays unpursued and the door's status is unchanged. The genre's
model conditional result, Hooley's 1967 theorem on Artin's conjecture,
assumes the Riemann hypothesis for the Dedekind zeta functions of the
Kummer fields Q(zeta_n, 2^(1/n)) with n squarefree. The Riemann hypothesis
for Dirichlet L-functions is a theorem
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development whose theorems the corpus takes on the public verification record]]),
but it gives that hypothesis only for n = 1, 2: for n with an odd prime
factor l the field is not abelian over Q, and within the classes
p = 1 (mod l) no residue class of p decides whether 2 is an l-th power
residue, as
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|the conditional-routes market's source notes show for Hooley's hypothesis]].
The route's conditionality is therefore unchanged.
