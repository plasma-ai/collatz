---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/_proof
desc: |
  Proof of the shallow-chain kill: alpha != 0 dies by the L301
  slope rows; alpha = 0 dies by the L246 shallow ledger against
  the backward construction, whose correctness (legality, stage
  invariant, dichotomy, no-3-deep, X4 trick) is proved here.
created: 2026-07-24T02:37:50Z
updated: 2026-07-24T21:55:27Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/_proof

This class cannot work, because: the only two ways a horizon MARF
can pay for per-window decrease are the Archimedean atom and the
bounded 2-adic/congruence reads; the horizon's own family arithmetic
zeroes the first, and chain composition exhausts the second.

## Disposal of alpha != 0

The L301 slope rows are pure alpha rows: JUMP_X1 forces
alpha(L3 - 1) <= 0 and JUMP_X forces -alpha <= 0; since L3 > 1,
alpha = 0. No alpha != 0 candidate is delta-valid.

## The kill at alpha = 0

By the L246 shallow-boundary form, every delta-valid alpha = 0
candidate satisfies r*delta <= osc(gamma) against every hop chain
above n0 of length r with both ends == 2 mod 4. osc(gamma) is a
constant of the candidate; one such chain with r > osc(gamma)/delta
is a refutation. It remains to construct, for every (n0, r), such a
chain — this is the content below. Given the construction, no
alpha = 0 candidate is delta-valid above any n0, and with the
alpha != 0 disposal the class is empty.

## The backward construction

Work backward from a chosen chain end z >= n0 with z == 2 mod 4 and
z a unit mod 3.

**Backward steps.** T(2v) = v always: DOUBLING v -> 2v is always a
legal backward step. If v == 2 mod 3 then u = (2v - 1)/3 is an
integer with T(u) = (3u + 1)/2 = v; u is odd automatically
(2v - 1 == 1 mod 2 forces u odd since 3u odd), so ODD BACKSTEP
v -> u is legal exactly when v == 2 mod 3. Moreover u is a unit
mod 3 whenever v == 2 or 8 mod 9 (u == (2v - 1)/3 mod 3 works out
to a unit exactly on those classes), and 2 cycles the units mod 9
with order 6 — the orbit of any unit v under doubling meets
{2, 8} mod 9 within 3 steps. So from any unit-mod-3 head a legal
backstep with unit child is reachable in at most 3 doublings
(asserted live in the constructor).

**Stage invariant.** Let d := bitlen(v) - steps - 1, where steps
counts backward steps taken this stage. Doubling raises bitlen and
steps by 1 each: d is preserved. An odd backstep keeps steps' + 1
but bitlen((2v - 1)/3) is bitlen(v) or bitlen(v) - 1: d drops by
exactly 1 (shallow) or 2 (deep). A stage starting at head v0 begins
with d = bitlen(v0) - 1 > 0 and d moves only downward. When d = 0
is hit, the current value x satisfies bitlen(x) = steps + 1, i.e.
k(x) = steps, and the forward T-path of length steps from x is by
construction the reversed backward path: hop(x) = head EXACTLY. So
a landed stage produces a hop-preimage; iterating stages r times
produces a chain of length r ending at z.

**Deep/shallow dichotomy, doubling-invariant.** Whether the next
odd backstep is deep is a size comparison whose every form reduces
to v >= 3*2^(bitlen(v) - 2) + 1; doubling multiplies both sides'
scale identically, so the dichotomy of the NEXT backstep is
unchanged by interleaved doublings.

**No 3 consecutive deep steps.** A deep step at v needs
v <= 3*2^(b-2), b = bitlen(v). Applying the exact recursion
u = (2v - 1)/3 through the dichotomy twice more forces
v <= 27*2^(b-6) + 5/4, while every b-bit v satisfies
v >= 2^(b-1) = 32*2^(b-6): contradiction from 27 < 32 (b >= 6).
Hence at most two consecutive deep steps — asserted live inside
every constructor stage, so a violation cannot pass silently. (The
exact recursion is for undoubled backstep triples; interleaved
doublings perturb the comparison by O(2^-b) relative — fence F-a.)

**Landing.** d decreases by 1 or 2 per backstep; a deep step skips
exactly one landing level. If d = 1 is reached and the next
backstep is forced deep, the stage jams. The X4 TRICK repairs this:
hop(4^l x) = hop(x) exactly (4^l x prepends 2l halvings to the
parity word and k grows by exactly 2l), so a jammed stage is
retried from the 4^l-bumped head, shifting its landing target by
2l. Missed landing levels are isolated (one skip per deep step) and
never three-in-a-row two apart (that would need 3 consecutive deep
steps), so l in {0, 1, 2} lands whenever the bumped paths share
their deep/shallow itinerary; the itineraries can diverge only
within O(2^-bitlen) of a dichotomy boundary — margin events, the
F-a fence. The constructor escalates l and every committed instance
is verified forward unconditionally.

**Boundary classes.** The final stage doubles its odd landing value
once, making the chain start x_1 == 2 mod 4 while preserving d = 0
bookkeeping (k grows by 1 with the bitlen). The chain end z is
never bumped — its 2-mod-4 read is part of the kill statement. If
stage 1 jams at every l, the constructor advances a z-ladder that
preserves z == 2 mod 4 and z unit mod 3 while varying z's dyadic
position (the itinerary driver), and rebuilds.

**Floor.** Stages that land below n0 are rejected and escalated
like jams; every committed element is >= n0 = 2^60.

## Verification discipline

Every exhibited chain is verified FORWARD, hop by hop, by streaming
T-iteration: hop(x_i) = x_{i+1} exactly, every element >= n0, both
ends == 2 mod 4 with read vector (1, 0, 0, 0, 0). The construction
is only a search procedure; the exhibits stand on the forward
verification alone. For the committed m = 4 gamma table the r = 16
chain's response sum is +9/2 > 0 — for that gamma the validity
inequality fails with NO delta at all — and r*delta <= osc(gamma)
quantifies every other gamma.

## Why nothing re-arms the fixed-template kill (F-d)

The fixed-template LP closure (L167) and the chain ledger are
different mechanisms with different scopes: the first pins
single-window recession families through residue classes, which the
horizon absorbs (L301); the second spends composition, which fixed
windows never exposed (at alpha != 0 the Archimedean atom pays for
chains — see L246's delineation). The door needed to escape both
and escaped only the first.
