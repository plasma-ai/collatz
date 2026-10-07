---
name: research/models_computation/cousin_kill_rig_l42/doors/refute_the_rig
desc: |
  Walled door: the adversarial re-verification program against the
  rig — re-derive both segment inventories from the statement alone
  with an independent simulator, re-run composition and both cycles,
  sweep the bridge identity T'(n) = -T(-n) to 10^6 on both
  parities, and check the D-side convention (D computes the 3n+1
  shortcut on a^n). Walled by the exactness of the inventories
  (_proof.md (i)/(ii)): every word of every run is pinned in closed
  form, leaving no regime for a mismatch to hide in.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:09:24Z
---

# research/models_computation/cousin_kill_rig_l42/doors/refute_the_rig

[[research/models_computation/cousin_kill_rig_l42/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L42_cousin_kill_rig/_proof.md)
(i)/(ii): the inventories are exact closed forms for every word of
every segment run, so a refutation would need a word-level
counterexample, and none exists at any tested k).

**The attack design.** Refute the rig by independent re-derivation,
assuming nothing from the claim's own code. (i) Re-implement the tag
step from the statement's conventions alone and compare the full run
trace from a^k against the stated inventories word-for-word,
reporting the exact word and step index of any mismatch — the
inventories over-specify the claim, so any transcription slip in
either direction must surface. (ii) Re-run composition over a wide
start range with independent orbit code, checking the halting-word
bookkeeping (halting word E(2) = a for every halting start n >= 3)
and exact step counts. (iii) Re-verify both immortal cycles (E(5) at
period 20, E(17) at period 640) off halting lengths and through the
stated encodings. (iv) Sweep the bridge identity T'(n) = -T(-n) on
both parities to |n| = 10^6 — the number-level fact the rig's sign
reading rests on. (v) Convention sanity on the D side: the unflipped
system computes the 3n+1 shortcut on a^n, so the contrast between D
and D' on a shared seed is real and not an artifact of a shifted
convention.

**Why it is walled.** Every prong agrees with the claim: the
inventories are proved by induction with no boundary case left
implicit (the pivot and the final b-step, the two places a
transcription could plausibly slip, are pinned as single words), and
the claim's own evidence absorbs the program as permanent legs —
word-for-word inventory comparison to k = 400, composition on 632
starts, both cycles, the 10^6 bridge sweep, the D-side contrast —
plus mutation probes proving the comparison would catch a false rig
(the inventory check fails on D's a -> bc, and no period other than
20 is accepted for E(5)). Those legs run on the claim's own tag
code (evidence/util/cousin_rig.py), not on the independent
re-implementation the design calls for; the program's own code and
outputs are not retained, so this page is not a verification record
and warrants no tier. Reopening this door requires a genuinely new
failure mode outside the inventories — none is known.
