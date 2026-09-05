---
name: research/wall/wallb/d1/ra1_admission_bar_l194/doors/s1_bounded_scale_closure
desc: |
  Walled door: the s1 candidate class -- finite signed
  combinations of bounded-2-adic-scale shift data,
  R = alpha log2 x + sum_j c_j phi_{a_j}(x + b_j) with shifts in
  {-1, 0, +1} -- is bar-FAIL as a whole class, every instance,
  every delta, every threshold: bounded scales freeze at depth,
  the anchor-family response is slope-only, and delta-validity
  empties. The kill's mechanism is exactly why this claim's
  candidate reads the unbounded-scale +1-shift channel. Grade
  carried; recorded-only.
tags: []
sources: []
status: walled
created: 2026-07-24T15:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/d1/ra1_admission_bar_l194/doors/s1_bounded_scale_closure

[[research/wall/wallb/d1/ra1_admission_bar_l194/doors/_index|..]]

***

**Status: walled** (a whole-class kill by recorded exact
derivation, carried at author grade so the class is never
re-registered). The class: s1 = candidates
R(x) = alpha log2 x + F(x) with
F(x) = sum_j c_j phi_{a_j}(x + b_j), shifts b_j in {-1, 0, +1},
each phi_a any function of 2-adic data capped at scale a,
sign-dependent coefficients allowed, every alpha including 0.
Verdict: bar-FAIL for every instance, every delta > 0, every
starting threshold — the anchor-family response is slope-only
(the F-increments cancel exactly) and two families close the LP
with zero theory spent.

**The mechanism, four legs.** (i) *Residue collapse*: scale-a
data is a function of the mod-2^a ball and shifts respect
residues, so F(x) = gamma_F(x mod 2^A) at A = max a_j — the
whole class aggregates into one congruence coordinate, i.e.
congruence stacking, inside the already-killed fixed-modulus
linear class. (ii) *Shift exclusivity*: for odd x, v_2(x) = 0
and v_2(x + 1) >= 2 force v_2(x - 1) = 1 — at most one shift is
ever deep, so the climb is visible to s1 only through the +1
shift. (iii) *Climb saturation*: on deep families, once the
depth clears A every read saturates — the F-profile along the
window is periodic and frozen across the recession parameters,
restoring exactly the increment-vector constancy whose failure
is the door's named escape coordinate, with zero F-increment
over every whole period. (iv) *Closure*: descent windows
saturate the same way, so delta-validity forces alpha < 0 (climb
face) and simultaneously alpha > 0 (descent face) — empty; and
on the jump legs both jumped coordinates move unboundedly while
every s1 read stays frozen, so the class cannot break the jump
checks either.

**What a replacement must read** — unbounded-scale +1-shift
data: shift exclusivity pins the other shifts, climb saturation
kills every bounded truncation. This claim's candidate channel
D3(x) = max_{k>=0} (3 v_2(T^k(x)+1) - 2k) is exactly that read
at all scales; the s1 kill is the negative half of the
admission story.

**Reopens if** a bounded-scale instance is exhibited whose
increment vector is non-constant on a recession family — which
the residue-collapse leg makes a contradiction, so in practice:
never; the class is closed, and new candidates route to the
validity face this claim leaves open.
