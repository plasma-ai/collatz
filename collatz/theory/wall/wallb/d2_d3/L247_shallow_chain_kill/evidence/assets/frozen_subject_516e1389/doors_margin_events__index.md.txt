---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events
desc: |
  The F-a fence: the all-(n0, r) chain-existence clause rests on
  the landing analysis except within O(2^-bitlen) of a
  deep/shallow dichotomy boundary ("margin events"). None
  observed; every committed instance is unconditional. Closing
  the gap means either proving margin events cannot block all of
  l in {0, 1, 2} on every z-ladder rung, or exhibiting one.
status: open
created: 2026-07-24T02:37:50Z
updated: 2026-07-24T02:37:50Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events

[[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/_index|..]]

***

Open — the claim's one theory gap, a fence datum rather than a
non-existence datum.

**The approach.** The backward construction lands stages via the
isolated-miss + no-3-consecutive-deep + X4-shift analysis, which
covers bump levels l in {0, 1, 2} provided the 4^l-bumped heads
share their deep/shallow itinerary. The itineraries can diverge only
within O(2^-bitlen) of a dichotomy boundary — a margin event. The
all-(n0, r) existence clause is therefore proved modulo margin
events blocking every l on every rung of the z-ladder.

**The state of the gap.** No margin event has ever been observed:
every committed chain (r up to 16, elements to 28836 bits) and
every beyond-envelope probe by the independent confirmation pass
(r = 20 at n0 = 2^60 with start bitlen 135,495; r = 6 at
n0 = 2^300; r = 10 from a fresh z-ladder) landed unconditionally
and verified forward end to end. The no-3-deep lemma is asserted
live inside every constructor stage, so a silent violation cannot
pass. The z-ladder varies the head's dyadic position per rung,
giving each retry a fresh itinerary — heuristically, margin events
at ALL rungs would require the dichotomy boundary to track the
ladder, which nothing in the arithmetic suggests.

**What closing it needs.** Either a proof that the O(2^-bitlen)
divergence windows cannot cover {0, 1, 2} on every rung (a
quantitative equidistribution statement about (2v - 1)/3-orbits
near the boundary 3*2^(b-2)), or a constructed counterexample
z-ladder. Consumers of the all-threshold construction — including
[[wall/wallb/d2_d3/L248_growth_amortization/_index|L248]]'s
c = 1 amortized kill — inherit this fence verbatim where they invoke
unbounded chain length; every quantitative refutation with r <= 16
is unconditional.
