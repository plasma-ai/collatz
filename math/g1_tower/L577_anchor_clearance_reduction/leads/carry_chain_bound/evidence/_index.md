---
name: g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/evidence
desc: |
  Independent exact-integer audit over all odd seeds ≤ 100,000: the
  L577(C) recursion cross-checked 1,099,406 times, CP2 at s = 1
  checked 1,149,405 times, and the repaired display with both final
  bounds verified on all 90,777 maximal carried chains, with two
  mutation controls firing.
tags: []
sources: []
created: 2026-07-30T06:00:00Z
updated: 2026-07-30T06:00:00Z
---

# g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/evidence

[[g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/_index|..]]

[[g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/evidence/carry_chain_audit.py|carry_chain_audit.py]]: The independent audit: anchors, depths, exits and Q computed
directly from the attained-max definition, the L577(C) recursion
cross-validated, and every maximal carried chain tested against the
repaired display and both final bounds in exact integers, with
reset-only and CP2-constant-2 mutation controls.

[[g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/evidence/main.py|main.py]]: Driver at the audit's default (all odd seeds ≤ 100,000); exits
non-zero on any failure.

***

`main.py` (`python3 main.py`, under ten seconds) runs
`carry_chain_audit.py` at its default, all odd seeds `≤ 100,000`. The
audit shares no code with the front's other probes; every verdict is an
exact integer comparison (`2^a` against `3^b·(x+1)^3` forms — no floats
in any verdict). Executed counts, pinned:

- 1,149,405 CP2 (`s = 1`) exact checks, 0 fails; the constant-2 control
  (`2^Q ≤ (x+1)^2`) fires 4,558 times, so the harness can fail.
- 1,099,406 L577(C) recursion checks (direct-D3 bookkeeping against the
  recursion), 0 fails; the reset-only mutation control fires 78,374
  times.
- 90,777 maximal carried chains (max `M = 5`, witness seed 9,079; max
  in-chain landing depth 5): the repaired display, the repaired final
  `M ≤ (3u_0 − Q_0)/(8 − 3L3)`, and the weaker headline final
  `M ≤ (3u_0 − Q_0)/2` all at **0 violations**.
- The audit additionally books the census consistency of the
  superseded pre-repair intermediate form (closest approach about 5
  bits of slack, seed 2,425) — a recorded observation only; that form
  carries no claim and appears on no page.

Prints `"result": "PASS"` and exits 0 iff every check passes and both
controls fire. Scope: every enumerated orbit reaches 1, and the census
never approaches the bound (longest chain 5 blocks against a bound in
the hundreds) — the run confirms consistency only, and the parent
page's honesty block books it as non-discriminating; the claim rests on
its proof.
