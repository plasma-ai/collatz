---
name: research/g2_divergence/cyc/corner_both_signs_duty_l236/doors/attack_fence_sharpness
desc: |
  Recorded attack angle on L236: probe the m >= 2 fence -- is the
  restriction to at least two blocks genuinely necessary, and is
  the l_b >= 0 weakening sound for cycle words? Both prongs close:
  the m = 1 all-upper single block realizes the failure, and
  l_b >= 0 covers the cycle-word case l_b >= 1 a fortiori. Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T21:06:25Z
---

# research/g2_divergence/cyc/corner_both_signs_duty_l236/doors/attack_fence_sharpness

[[research/g2_divergence/cyc/corner_both_signs_duty_l236/doors/_index|..]]

***

**The angle.** Two ways the fence could have been mis-set. (i) Is
m >= 2 doing real work, or is it an artifact of the proof? Real work:
at m = 1 the single block (q_43, p_43 - q_43) is all-upper, so the
duty is false there, and on the twin side the mirror corner cells are
REALIZED by m = 1 all-lower words -- the fence sits exactly on the
boundary of the false statements. (ii) Is stating the composition
domain as l_b >= 0 (rather than the cycle word's l_b >= 1) a silent
strengthening that could break? No: enlarging the composition domain
only strengthens the claim over cycle words -- every cycle-word
decomposition (l_b >= 1) is in particular an l_b >= 0 composition, so
the duty transfers a fortiori.

**Status: dormant.** Prong (i) is closed in _proof.md sec 4 and prong
(ii) by the a-fortiori argument above (the statement is posed on the
l_b >= 0 domain); both are exercised by `evidence/main.py` (the m = 1
exhibit, the twin walk at the mirror cells, and the exhaustive
toy-cell battery whose enumeration uses exactly the l_b >= 0 domain). The angle is recorded
because fence placement is where a hostile read of L236 should push.
