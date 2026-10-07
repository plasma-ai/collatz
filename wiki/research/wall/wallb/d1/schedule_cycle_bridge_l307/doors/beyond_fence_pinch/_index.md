---
name: research/wall/wallb/d1/schedule_cycle_bridge_l307/doors/beyond_fence_pinch
desc: |
  Open door: the subcritical pinch beyond the N <= 45 census
  fence. The tight ladder is killed at its every subcritical cell
  O-uniformly, but non-tight subcritical funded cells beyond the
  fence are unenumerated and unkilled -- the corridor's
  supercritical-only verdict is fenced on its non-tight branch.
tags: []
sources: []
status: open
created: 2026-07-24T02:10:00Z
updated: 2026-10-07T22:38:08Z
---

# research/wall/wallb/d1/schedule_cycle_bridge_l307/doors/beyond_fence_pinch

[[research/wall/wallb/d1/schedule_cycle_bridge_l307/doors/_index|..]]

***

BR-K's corollary -- the realized funded M = 2 corridor is
supercritical only -- holds within L298's N <= 45 census fence,
because the non-tight branch of the kill runs the per-word pinch over
enumerated word sets. Beyond the fence, cells that are both funded
and subcritical exist as arithmetic cells (their slopes N/O lie
between log2 3 and log2(124/41), a band holding lattice points at
every large O, for instance (32, 51) at ramp slack 3); whether they
are ramp-admissible is unexamined, and they are neither enumerated
nor killed. The tight branch needs no such work: tight cells at odd
O <= 15 are subcritical but unfunded, the funded tight ladder starts
at O = 17, and its one subcritical cell over all odd O is (17, 27), by
the monotone compare 9^O > 8^(O+1) iff O >= 18; BR-K kills it.

Two routes in. Computational: extend the census and run the pinch
per word -- mechanical, with the enumeration cost growing at the
census's own rate, and each new cell dying (or not) by an exact
integer compare; the near-fence margins (16711986441890037760 at
(22, 35), 231190447133024445267968 at (27, 43)) suggest the deaths
are not close. Structural: an O-uniform pinch for non-tight cells --
a lower bound on every admissible word's cylinder floor at slack s,
paired with an upper bound on c_w / (2^N - 3^O) -- would close the
branch without enumeration, the way BR0 + BR-C close the tight
branch. The obstruction is that non-tight cells carry many words with
different affine constants, so the squeeze needs a worst-case pair
rather than one forced word's exact arithmetic. A slack-s word
characterization (the open structural question on L298's census door)
would feed this directly.
