---
name: research/wall/wallb/d4_d5/valuation_windows_l303/doors/full_union_density
desc: |
  Open door: the natural density of the full liminf validity set
  O_theta (the increasing union of onset layers). Proven: every
  layer has upper density <= 1/2, with exact census shares ~p^-j at
  computed depths. Undecided in both directions: per-layer bounds
  below 1 do not transfer to an increasing union, and no lower
  bound is known either. The bar verdict does not depend on it.
tags: []
sources: []
status: open
created: 2026-07-24T03:35:00Z
updated: 2026-10-07T20:05:00Z
---

# research/wall/wallb/d4_d5/valuation_windows_l303/doors/full_union_density

[[research/wall/wallb/d4_d5/valuation_windows_l303/doors/_index|..]]

***

Open: an honest gap in knowledge that the kill does not need
closed, recorded so the per-depth verdict is never mistaken for a
liminf-form verdict.

**The question.** Fix an odd prime p and theta > 0. The liminf form
of the candidate conditions on the increasing union
O_theta = union over M of O_{theta,M}, where the onset layer
O_{theta,M} demands v_p(c_w(word_m(x))) >= theta m for ALL m >= M.
What is the natural density of O_theta?

**What is proved.** (L303 is proved, tier 0, stale: its verification
is marked stale through refuted L204.) Each layer sits inside V_theta(m) for
every m >= M, so by the pairing bound upper density(O_{theta,M}) <= 1/2
uniformly in M; and the exact census pins layer shares at computed
depths (for theta >= 1/22, every layer with M <= 44 has upper
density <= 703693093818/2^44 at (p, j) = (5, 2), q = 3 -- the exact
share at the p^-j heuristic).

**What is not.** Neither direction of d(O_theta) is decided:
per-layer upper bounds c < 1 do not transfer to an increasing union
(only density-1 limits transfer for free), and no positive lower
bound for the union is known. The census shares suggest the union
is small -- the validity side is the small side wherever anything
is computable -- but suggestion is not a theorem in either
direction.

**Why the verdict is safe either way.** The bar's burden was the
candidate's exhibit d(E) -> 0, i.e. d(O_theta) = 1; every provable
bound points the opposite way, and the fixed-depth form is killed
outright at every depth. Closing this door would sharpen the
post-mortem (a proof d(O_theta) = 0 would make the liminf recast a
literal duty-1 fail as well) but cannot reopen the shape: even
d(O_theta) undecided leaves the candidate with no exhibit.
