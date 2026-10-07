---
name: research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary
desc: |
  Open door: the below-floor boundary. No pullback or
  union-of-pullbacks countermodel exists for anchors below
  3^k - 1, so the derivability question there is genuinely open,
  on three fronts: synthetic below-floor models at k >= 2, the
  dilation band A in [2, 3^k - 1), and k = 1, where pullbacks
  witness every A >= 2 but polylog-count witnesses stop at A = 8.
  Status: open.
tags: []
sources: []
status: open
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T22:31:16Z
---

# research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/_index|..]]

***

Below the floor (some cited anchor A_k < 3^k - 1) the claim's
machinery provably stops: Lemma 3 applies to each part of any
union, so no pullback or union-of-pullbacks countermodel exists.
Whether co-completeness becomes derivable there -- or whether a
DIFFERENT countermodel family blocks it -- is open, on three
distinct fronts (the third also asks for polylog-count witnesses on
the k = 1 band A in [2, 8), which lies above the k = 1 floor 2).

**Front 1: synthetic below-floor models at k >= 2.** The k = 1
synthetic shunt-ray model (L88, sibling claim) shows that
hand-built models can value-pin with far less counting mass than
pullbacks (Theta((log x)^2) count at every A >= 8), though not
below the level-1 floor 2. No synthetic below-floor construction
exists in this corpus at any level k >= 2; building one below the
floor at any level k >= 2 would extend the barrier below 3^k - 1,
and proving none exists would make the floor a genuine
derivability boundary rather than a technique boundary.

**Front 2: the dilation band A in [2, 3^k - 1).** Lemma 8 kills
dilated pullbacks at thresholds A < 2 unconditionally; in the band
[2, 3^k - 1) with lambda <= m_1/2 the dilated data does satisfy
the anchor, and killing the cap there needs source-growth
information (more than x tree elements below m_1 x / A for some x)
that is unavailable unconditionally. Deciding the band either way
-- a growth bound that closes it, or a dilated witness that
survives it -- moves the boundary.

**Front 3: k = 1, polylog-count witnesses below 8.** At level 1 the floor is
2 (pullbacks witness the barrier at every A >= 2), and the
shunt-ray model witnesses polylog value-pinning at every A >= 8
(its spine root has class 1 and size 8) -- so value-pinning at
level 1 certifies nothing polynomial for A >= 8. Below 8 no
synthetic polylog witness is known, on the band [2, 8) or below
the floor: the eps = -1 rescale of the shunt-ray construction is
provably impossible (the Lemma 8 mechanism -- a root of class 1
forces a second sub-2-scale element), and an eps = +1 rescale with
root size in [7/4, 2) is unproved. A construction covering A < 8,
or a proof that none exists, closes the level-1 case; until then
k = 1 is open exactly like every other level.

A resolution of any front feeds the missing-ingredient program
(L151/L162, sibling claims): B1-v2 says an exact cover must
consume, per the pullback technique boundary, an anchor of the
class of 1 below 3^k - 1, and this door is where the mathematical
status of such anchors gets decided.
