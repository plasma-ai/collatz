---
name: theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_proof
desc: |
  Proof of the shallow-chain kill: alpha != 0 dies by L558's
  qualified slope rows; alpha = 0 dies by L559's shallow ledger against
  the backward construction, whose correctness (legality, stage
  invariant, dichotomy, no-3-deep, X4 trick) is proved here.
tags: []
sources: []
created: 2026-07-24T02:37:50Z
updated: 2026-10-19T19:53:44Z
---

# theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_proof

***

This class cannot work if H_Fa holds, because: the only two ways a
horizon MARF can pay for per-window decrease are the Archimedean atom
and the bounded 2-adic/congruence reads; the horizon's own family
arithmetic zeroes the first, and chain composition, given the H_Fa
chain supply, exhausts the second.

## Disposal of alpha != 0

L558's qualified rows suffice. On the fixed infinite class
`t == 3 mod 4`, JUMP_X1 has constant full read vector and forces
alpha(L3 - 1) <= 0; the odd-`t` JUMP_X family forces -alpha <= 0.
Since L3 > 1, alpha = 0. No alpha != 0 candidate is delta-valid.

## The kill at alpha = 0

By L559's shallow-boundary form, every delta-valid alpha = 0
candidate satisfies r*delta <= osc(gamma) against every hop chain
above n0 of length r with both ends == 2 mod 4. osc(gamma) is a
constant of the candidate; one such chain with r > osc(gamma)/delta
is a refutation. Put H_Fa for the assertion that such a chain exists
for every (n0, r). Given H_Fa, no alpha = 0 candidate is delta-valid
above any n0, and with the alpha != 0 disposal the class is empty.
The construction below proves its step algebra and a conditional
landing lemma, but it does not prove H_Fa: bumped-itinerary divergence
and z-ladder termination remain the F-a obligation.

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
steps by 1 each: d is preserved. An odd backstep raises steps by 1
while bitlen((2v - 1)/3) is bitlen(v) or bitlen(v) - 1: d drops by
exactly 1 (shallow) or 2 (deep). A stage starting at head v0 begins
with d = bitlen(v0) - 1 > 0 and d moves only downward. When d = 0
is hit, the current value x satisfies bitlen(x) = steps + 1, i.e.
k(x) = steps, and the forward T-path of length steps from x is by
construction the reversed backward path: hop(x) = head EXACTLY. So
a landed stage produces a hop-preimage; iterating stages r times
produces a chain of length r ending at z.

**Deep/shallow dichotomy, doubling-invariant.** If b = bitlen(v),
the next odd backstep is deep (its output has bit length b - 1)
exactly when
`v <= 3*2^(b-2)`; it is shallow (output bit length b) exactly when
`v >= 3*2^(b-2) + 1`. Doubling multiplies v and the threshold's
scale by the same power of two, so the dichotomy of the NEXT
backstep is unchanged by the constructor's interleaved steering
doublings.

**No 3 consecutive deep steps, including steering doublings.** Put
mu(v) = v/2^(b-1) in [1,2), where b = bitlen(v). If
a in {0, 1, 2, 3} steering doublings precede a deep odd backstep,
direct substitution gives

mu(u) = (4/3)mu(v) - 4/(3*2^(a+b)).

Suppose three successive odd backsteps were deep, with steering gaps
a0,a1. The third being deep means mu_2 <= 3/2. Solving the two displayed
recurrences backward gives

mu_0 <= 27/32 + 2^(-a0-b) + 3*2^(-a0-a1-b-1)
     <= 27/32 + 5/2^(b+1).

For b >= 5 the right side is < 1, contrary to mu_0 >= 1. At b <= 4 the
conclusion genuinely fails, and the failure is exactly one state wide:
1 -> 2 -> 1 is a legal unit-child backstep whose bit length drops from 2
to 1 — a deep step — and it repeats forever, so deep runs of every
length exist there. Exhausting every b <= 4 start against all four
steering gaps at each of three successive unit-child steps yields six
deep triples, and every one of them passes through the state v = 1; the
largest value any of them touches is 20. Since every state the
constructor visits satisfies v >= n0 = 2^60, hence b >= 61, the
exception is unreachable: at most two consecutive deep steps for the
constructor, including its interleaved steering doublings.

**Landing.** d decreases by 1 or 2 per backstep; a deep step skips
exactly one landing level. If d = 1 is reached and the next
backstep is forced deep, the stage jams. The X4 TRICK repairs this:
hop(4^l x) = hop(x) exactly (4^l x prepends 2l halvings to the
parity word and k grows by exactly 2l), so a jammed stage is
retried from the 4^l-bumped head, shifting its landing target by
2l. Missed landing levels are isolated (one skip per deep step) and
never three-in-a-row two apart (that would need 3 consecutive deep
steps), so l in {0, 1, 2} lands whenever the bumped paths share
their deep/shallow itinerary. In detail: the bumped head starts its
stage at d raised by 2l, and d moves only at backsteps, by an amount
fixed by their deep/shallow type; so on a shared itinerary the
l-bumped path lands exactly when the unbumped d sequence, continued
along that itinerary, visits -2l. If l = 0, 1, 2 all fail, the
levels 0, -2 and -4 are all skipped. A skipped level j is crossed
by a deep step j + 1 -> j - 1, so the backsteps leaving levels 1,
-1 and -3 are all deep: three consecutive deep odd backsteps with
only doublings between them. On the l = 2 path they leave levels 5,
3 and 1, the first at bit length at least 6, which the no-3-deep
lemma above forbids. The proof does not establish that
hypothesis: its estimates do not rule out itinerary divergence near
a dichotomy boundary. Nor do they prove that the z-ladder below
eventually escapes every unresolved boundary event. Those two points
are precisely H_Fa/F-a. The
constructor escalates l and every committed instance is verified
forward unconditionally.

**Boundary classes.** The final stage doubles its odd landing value
once, making the chain start x_1 == 2 mod 4 while preserving d = 0
bookkeeping (k grows by 1 with the bitlen). The chain end z is
never bumped — its 2-mod-4 read is part of the kill statement. If
stage 1 jams at every l, the search advances a z-ladder that preserves
z == 2 mod 4 and z unit mod 3 while varying z's dyadic position and
rebuilds. No termination theorem for this search is asserted.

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
horizon absorbs in L558's scoped non-closure; the second spends
composition, which fixed windows never exposed (when alpha != 0 the
endpoint logarithm remains uncontrolled, as L559 delineates). The door needed to escape both
and escaped only the first.
