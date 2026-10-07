---
name: research/g2_divergence/c1/child_count_identity_l36/doors/full_window_waypoints
desc: |
  Open door: build the exact-cover endgame on the lossless skeleton
  the identity names -- the full-window sub-recursion (r = 0, zero
  boundary), with the r != 0 boundary carried as first-class state
  instead of bounded away. Status: open.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T21:02:06Z
---

# research/g2_divergence/c1/child_count_identity_l36/doors/full_window_waypoints

[[research/g2_divergence/c1/child_count_identity_l36/doors/_index|..]]

***

**Status: open.**

**The way in.** Clause (III) names the exactly regular part of the tree:
summed over any 3^h consecutive children the bookkeeping is an identity
with zero boundary. The door is to build equality-grade waypoints there --
a sub-recursion restricted to full windows at every node -- and to track
the r != 0 boundary data (c_0, r) explicitly as first-class state, rather
than replacing B by 0 or 1 the way difference-inequality systems must.

**What is known along this direction.** The full-window subtree was
developed downstream of this identity (L87 in the ledger): it is an exact
stationary subsystem -- full window at every node, exact type counts,
strict expansion, an exact counting recursion -- but with a certified
exponent bracket theta(W_1) in [3/20, 2/5] placing fixed-window
exactness strictly below density at h = 1 (no bracket is certified for
h >= 2), and with the pairing obstruction intact: level-j window maps
still need u mod 3^{j+1}, so full windows kill the boundary indicator B
but not the tower. The door therefore does not close with the h = 1
fixed window; the live question is whether a deeper fixed window, a
growing-window or a mixed schedule can keep equality grade while
escaping the sub-density cap.

**What would close it.** A full-window (or boundary-explicit) recursion
of positive density (opens the exact-cover endgame), or a theorem that
every stationary window schedule is sub-density (walls this door and
promotes the obstruction). The sub-density certificate at h = 1 is a cap
on the simplest schedule, not yet a wall for the door.
