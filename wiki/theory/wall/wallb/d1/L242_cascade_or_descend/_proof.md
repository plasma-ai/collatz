---
name: theory/wall/wallb/d1/L242_cascade_or_descend/_proof
title: Proof of L242 (cascade-or-descend)
desc: |
  Proof of L242 (cascade-or-descend): the (a)/(b) dichotomy from
  OL3's certified-descent and forced-ledger legs, horn (1) from
  the density legs, horn (2) by rearranging the funded display
  under a density cap with the OL1 non-vacuity floor, horn (3)
  by telescoping funded windows over consecutive-pd hops and
  sorting every positive hop with OL7 (escalation constant OL4).
tags: []
sources: []
created: 2026-07-24T00:39:32Z
updated: 2026-10-07T20:09:06Z
---

# Proof of L242 (cascade-or-descend)

***

All lemma labels are [[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s;
window notation as in the statement (off-base pd window from s to
s + N, O odd steps, Delta v the checkpoint depth change).

**The dichotomy (a)/(b).** Delta R_A1 < 0 and Delta R_A1 >= 0 are
exclusive and exhaustive, so exactly one case holds; the content is
the two attached certificates. If 10^{24O} 2^{15 Delta v} <
3^{24O} 2^{24N} then Delta R_A1 < 0 by OL3(i) — descent in case (a)
is certified by an integer power comparison. If Delta R_A1 >= 0 then
OL3(ii) gives 10^{24O} 2^{15 Delta v} >= 3^{24O} 2^{24N}, whose real
form is 8 O log2(10/3) + 5 Delta v >= 8N, and OL1 bounds the same
window by 3 Delta v <= 2N unconditionally — case (b)'s two displays.

**Horn (1).** A funded window with Delta v <= 0 satisfies
10^{24O} >= 10^{24O} 2^{15 Delta v} >= 3^{24O} 2^{24N}, i.e.
O log2(10/3) >= N, which is O/N >= delta*_3 = 1/log2(10/3) — OL3(iv)'s
first leg. When the window's odd points are >= 41, OL3(iv)'s sharper
payment certificate gives 124^O >= 41^O 2^N, i.e. O/N >= delta*_41 =
1/log2(124/41). The ladder 4/7 < delta*_3 < delta*_41 < 1/L3 is
integer-certified (10^4 < 3^4 2^7, 372 < 410, 123 < 124; L241's
constant ladder).

**Horn (2).** Funding from s to s + N_i gives
8 O_i log2(10/3) + 5 (v_i - v_s) >= 8 N_i by (b), where v denotes
v_2(x + 1) at the checkpoints. With O_i <= delta N_i and
delta log2(10/3) < 1, rearrange:
5 (v_i - v_s) >= 8 N_i - 8 O_i log2(10/3) >= 8 (1 - delta
log2(10/3)) N_i, which is the display. For non-vacuity, combine (b)
with OL1's cap 15 Delta v <= 10 N_i: 24 O_i log2(10/3) >=
24 N_i - 15 Delta v >= 14 N_i, so O_i/N_i >= 7/(12 log2(10/3)) —
funded windows cannot exist below that density floor (this restates
OL3(iii) from the depth side). Equality throughout forces OL1's
saturation structure: every step a boundary tie
D3(x_j) = D3(x_{j+1}) - 2, by OL1's equality analysis.

**Horn (3).** Suppose R_A1 fails to descend persistently across pd
checkpoints at densities bounded by delta < delta*_3. Every window of
the failing family is case (b), so horn (2) pins its depth growth
below by (8/5)(1 - delta log2(10/3)) per step, and OL1 pins it above
by 2/3 per step — the linear rate window. The checkpoint depths
v_2(x_{t_i}+1) therefore diverge linearly: the orbit enters
arbitrarily deep germ(-1) congruence classes at linear frequency.

For the channel split, telescope any funded window over its
consecutive-pd hops: since Delta R_A1 >= 0 over the window and the
response adds over hops, some hop has response >= 0. A hop from x to
y with zero response has 24 log2(y/x) + 15 Delta v = 0, so the
rational y/x has rational log2 and y = 2^j x for an integer j. If
j >= 0, y halves to x in j steps (or y = x), so x recurs; if j < 0,
x halves to y in |j| steps, and either the hop is those |j| even
steps (O = 0, response < 0 by OL1, as in OL7's O = 0 case) or y
recurs. Either way the orbit is eventually periodic, its checkpoint
depths are bounded, and it carries no tower; on the tower every hop
has nonzero response, so some hop has positive response. Every
positive hop whose points are all >= 41 is sorted by OL7 into exactly
one of tail-loud (contains a tail-loud odd step) or ladder mode
(O <= 1 and Delta v >= +1) — and both horns are realized, so neither
channel is removable. On the tail-loud channel the dominant-entry
depth escalates at ratio >= 5/3 + 2/(3t) per stage by OL4; on the
ladder channel a strictly-pd start funds a one-deeper arrival
(witness 121 -> 182 -> 91, value-decreasing). Both channels deposit
arrival depth at the germ(-1) coordinate; the tower is thereby an
object of the named gap e2_8(iii) with the stated constants. QED

**What the proof does not do.** No step above constructs or excludes
the tower: the argument is a forced-shape localization. The >= 41
floor in the channel split cannot be dropped — the funded hop 3 -> 5
has no tail-loud step and Delta v = -1, breaking both horns — and the
off-base hypothesis excludes exactly the trivial cycle's arithmetic.
