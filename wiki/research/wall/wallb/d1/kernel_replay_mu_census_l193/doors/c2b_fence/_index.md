---
name: research/wall/wallb/d1/kernel_replay_mu_census_l193/doors/c2b_fence
desc: |
  Open door: C2'b — beyond this census's reach at r >= 4 (proved
  separately for r <= 6 in L224). Its residue shift 3^(r-1) = 27
  exits every exponent range this census can enumerate, so the
  complete-in-range table can neither support nor refute it. Any
  consumer of C2'b must bring its own verification; this row's
  completeness is exactly E <= 20.
tags: []
sources: []
status: open
created: 2026-07-24T02:20:00Z
updated: 2026-10-07T21:10:59Z
---

# research/wall/wallb/d1/kernel_replay_mu_census_l193/doors/c2b_fence

[[research/wall/wallb/d1/kernel_replay_mu_census_l193/doors/_index|..]]

***

The row's one honest gap. C2'a is proved upstream and rides through
this census as checked bookkeeping — every enumerated chain satisfies
rho == c 2^E (mod 3^r) because that is the margin identity read
modulo 3^r. C2'b is a different animal: it is pair-claimed (a
statement about paired classes under a residue shift of 3^(r-1)), and
at r = 4 the shift is 27, so any exponent window in which the pairing
could be observed lies beyond E = 20 — outside everything this row
enumerates. C2'b is proved for every r <= 6 at q = 3, both
directions
([[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]], proved,
tier 0); that proof is separate work, not verification inherited from
this census, and r >= 7 stays open. The fence is stated loud because
the census is complete in range and completeness invites
over-reading: a reader who sees every cell verified may assume every
adjacent claim inherited the verification. It did not.

What would close this door: consuming L224's theorem, which covers
every r <= 4 of this census, as bookkeeping like C2'a; or a census at
r = 4 pushed to exponent ranges that realize the 27-shift pairing (a
computation, but not a small one — the word space grows with E and
the pairing needs both sides realized), which would be a census check
of L224's identity rather than a test of it. No class pair at r <= 6
can refute C2'b while L224 stands; a refuting pair could exist only at
r >= 7, beyond this census. Nothing on this row moves in any of these
directions; the row exists to make sure nothing pretends to.
