---
name: theory/g0_cycles/L11658_guarded_offset_failure_and_repair
desc: "A high-minimum native source rejects all fixed-block offset targets but admits a nonlocal internal-word repair."
tags: []
sources: []
id: L11658
statement: |
  There exist five positive words u_j with common counts (h,B)=(5906,9360), all letters 1 or 2 and final letter 1, such that S=u_0[0]u_1[0]u_2[0]u_3[0]u_4[4] has primitive period K=29530, total A=46804, native forcing d=(2^46804-3^29530)/83 and minimum greater than 218d. Of all 70 nonnegative five-offset vectors summing to 4, only (0,0,0,0,4) admits an integer target at d when the u_j are held fixed. Nevertheless replacing u_0 by another word of the same counts and using offsets (0,1,0,1,2) gives a positive literal target with the same full native conductor, primitive period K and smaller maximum. Its 2863 changed exponent positions have shortest cyclic containing interval of length 17719>K/2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11658_guarded_offset_failure_and_repair

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_proof|_proof]]: Exact argument and scope of L11658.

***

**Statement.** There exist five positive words u_j with common counts (h,B)=(5906,9360), all letters 1 or 2 and final letter 1, such that S=u_0[0]u_1[0]u_2[0]u_3[0]u_4[4] has primitive period K=29530, total A=46804, native forcing d=(2^46804-3^29530)/83 and minimum greater than 218d. Of all 70 nonnegative five-offset vectors summing to 4, only (0,0,0,0,4) admits an integer target at d when the u_j are held fixed. Nevertheless replacing u_0 by another word of the same counts and using offsets (0,1,0,1,2) gives a positive literal target with the same full native conductor, primitive period K and smaller maximum. Its 2863 changed exponent positions have shortest cyclic containing interval of length 17719>K/2.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
