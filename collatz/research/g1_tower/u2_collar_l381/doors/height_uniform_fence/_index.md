---
name: research/g1_tower/u2_collar_l381/doors/height_uniform_fence
desc: |
  The height-uniform fence approach — one exception-free floor
  D_u(O) >= f(O) over all ratio heights at once — is walled by
  THEOREM B: Dirichlet manufactures odd coprime ratios of height
  ~2H+1 within c/(q'H) of the rotation orbit at EVERY O and EVERY
  H, so inf over heights of D_u(O) = 0 at every O. No accumulation
  of CF/Ostrowski data yields a height-uniform floor; the honest
  residue of the wall is the exceptional fiber PW-2 localizes.
tags: []
sources: []
status: walled
created: 2026-07-23T23:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/u2_collar_l381/doors/height_uniform_fence

[[research/g1_tower/u2_collar_l381/doors/_index|..]]

***

**The approach.** Extend the u = 1 fence argument to the u != 1
face by producing one floor ||O L3 - beta_u|| >= f(O) > 0 valid
uniformly over all ratio heights — the direct analogue of the
homogeneous fenced measure, which would kill the whole face below
the fence with no exceptional set.

**Why it cannot work.** THEOREM B
([[theory/g1_tower/L381_u2_collar/_proof|_proof]] sec 7.6): for every O >= 1
and every height budget H >= 3, Dirichlet applied to
3^O / 2^{floor(O L3)} in [1, 2) manufactures an odd coprime ratio
of height <= 2H + 1 within c/(q' H) of the rotation point — so
inf over heights of D_u(O) = 0 at EVERY O, and no floor of the
displayed form exists for ANY f. The failure is structural, not
empirical: the face's height spectrum is unbounded, and the u = 1
lane never met this wall only because it has exactly one ratio.
The measured census decay (minimum D over height <= H falling with
local exponents between H^-1 and H^-2.6 at every tested O) is the
same fact seen numerically.

**The honest residue.** The wall does not say "the fence dies
above u = 1" — THEOREM PW-2 restores the fence at every height, at
constant 114 through q_217, off a fiber of at most one scale per
CF level per ratio. What the wall does say is that the fiber
cannot be emptied by approximation input: every O is SOME ratio's
exceptional scale, with THEOREM B manufacturing the ratio at
height about the square root of the scale. The surviving opening
is exactly
[[research/g1_tower/u2_collar_l381/doors/fiber_threading/_index|doors/fiber_threading]];
any attempt to reopen this door should route there.
