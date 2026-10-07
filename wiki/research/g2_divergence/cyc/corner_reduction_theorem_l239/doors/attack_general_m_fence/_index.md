---
name: research/g2_divergence/cyc/corner_reduction_theorem_l239/doors/attack_general_m_fence
desc: |
  Recorded audit angle on the general-m corollary (_proof.md Remark
  2): the form-(c) bit-80 fence is sharp at m = 107 (certified 107 <
  2^80 Lambda < 108), so a careless "the reduction runs for all m at
  bit 80" reading is FALSE for 108 <= m <= 127. The fence placement
  is proved and machine-checked; the door records the sharpness
  boundary as the place any generalization must respect. Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T21:06:25Z
---

# research/g2_divergence/cyc/corner_reduction_theorem_l239/doors/attack_general_m_fence

[[research/g2_divergence/cyc/corner_reduction_theorem_l239/doors/_index|..]]

***

**The angle.** Remark 2 of
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof|_proof.md]]
generalizes the reduction to the m-run word class at the same cell:
threshold at most p' + ceil(log2 m), hence at most p' + 7 for forms
(a)/(b)/(d) and Part II at any m <= 127. But form (c) -- the pure bit-pattern reading -- carries its
own fence: it phrases "x_+(V) mod 2^{p'+7} in (0, x_c(m))" as "bits 80
and up vanish", which requires x_c(m) = m/Lambda < 2^80. That holds
exactly for m <= 107 (certified bracket 107 < 2^80 Lambda < 108;
display 2^80 Lambda = 107.60), and FAILS for 108 <= m <= 127, where
the fence moves to bit 81. Two prongs for any future audit or
generalization: (i) check that no consumer of the general-m form uses
the bit-80 phrasing above m = 107; (ii) if a per-m family of these
reductions is ever minted as a claim, the fence boundary (and the
matching threshold ceil(log2 m) jump at powers of two) must be part of
its statement, not a footnote.

**Status: dormant.** The m = 92 headline instance is well inside the
fence; the boundary arithmetic is machine-checked in
`evidence/main.py` (the 2^80 Lambda bracket). Nothing is wrong; the
angle is recorded because the bit-fence is the one place where the
clean "same proof, slack log2 m" story has a discontinuity a
generalizer could trip over. The wedge's row-m liveness analysis
(which m matter at which cells) is out of this claim's area and is
deliberately not absorbed here.
