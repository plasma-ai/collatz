---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/evidence
desc: |
  Fresh machine leg for the shallow-chain kill: backward-step
  arithmetic (legality, unit classes, ord_9(2) = 6), dichotomy
  invariance, the 27 < 32 no-3-deep recursion, the X4 trick, and
  the kill exhibits rebuilt fresh (start bitlens match the
  committed envelope; r = 12/16 starts reproduce the committed
  sha256 digests; live no-3-deep assertion; osc/r ceilings).
  Quick ~0.1 s (r <= 5); full ~0.8 s (r <= 16 + digests + the
  m = 4 +9/2 datum). Exit 0 = green.
created: 2026-07-24T02:37:50Z
updated: 2026-07-27T23:32:12Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/evidence

[[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|..]]

[[wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green): backward-step arithmetic (backstep
legality, unit-child classes, ord_9(2) = 6), doubling invariance of the
deep/shallow dichotomy with the 27 < 32 no-3-consecutive-deep recursion
on a sweep, the X4 trick hop(4^l x) = hop(x), the kill exhibits rebuilt
fresh by the vendored backward constructor and forward-verified hop by
hop (start bitlens matching the committed envelope; full mode
reproduces the r = 12/16 committed sha256 digests), and the kill
arithmetic -- osc/r ceilings strictly decreasing, with the m = 4 chain
response sum +9/2 > 0 in full mode. Integers and Fractions only.

[[wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/_index|verify/]]: Adopted keeper harnesses from two fresh-context whole-row
verifications of L247, both charged to refute, both
refutation-failed. Historical-pin legs: author-route rerun, a
disjoint forward-affine route, adversarial backward-lemma attacks.
Gate B legs at the repaired bytes: backward algebra, exhibit
fixtures by an affine primitive, the T/C fence, gamma orientation
with the +1 sign-site mutation, a disjoint forward route. Exit
0 = all legs green.

***

**Gate-A provenance fence.** The keeper dir holds two generations: the
historical-pin audit and the Gate B legs at the repaired bytes. The
200/2001/20011-bit forward starts named on the card are independently
re-executed by L559's full evidence, which is the live provenance the Gate B
verification read rather than silently importing refuted L246.

The single `main.py` vendors the trimmed backward constructor
(doubling / odd backstep, stage invariant, X4 escalation, z-ladder)
as a fresh re-derivation per the evidence self-containment ruling.
Every chain stands on its FORWARD hop-by-hop verification; the
constructor is only the search procedure. The no-3-consecutive-deep
lemma is asserted live inside every stage, so a margin-event
violation (fence F-a) cannot pass silently.
