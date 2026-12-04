---
name: theory/g0_cycles/L2379_complete_word_residue_interval_obstruction
desc: "An exact residue-and-interval obstruction for complete word switches, with full conductor tests and endpoint repairs."
tags: []
sources: []
id: L2379
statement: |
  For positive odd f and a complete plus-pair word with X>Y and
  P(R)-P(L)=k(X+Y), put
  U=P(L)+kX and q=(X-Y)/gcd(X-Y,f(B+1)). Independent actual word
  switches retaining their interval clocks, sign parities and the plus-pair
  identity for every choice give additive increments u_j in U. Assume
  at least one u_j is nonzero. Let g=gcd(u_j), Umin=U0+sum min(0,u_j),
  and Umax=U0+sum max(0,u_j). The ordinary sum condition requires
  an integer m in [ceil(Umin/q),floor(Umax/q)] with qm congruent to
  U0 modulo g. For the exact H4 primitive source and switches specified
  in the proof, 2396745 of the 2^24 complete words are ordinary at the
  original changed forcing; the specified mask183 strictly lowers original
  rank. At forcing one no such word clears even the unsigned conductor.
  The same unsigned exclusion holds for the complete enlarged endpoint
  grammar in the proof, with 4025 prefix pairs,723 tail pairs and22
  middle switches. These statements assert no forcing-one source supplier
  or E_min exclusion.
status: proved
tier: 0
depends_on: [L2372, L2373]
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:45:35Z
---

# theory/g0_cycles/L2379_complete_word_residue_interval_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2379_complete_word_residue_interval_obstruction/_proof|_proof]]: Exact argument and limitations for L2379.

***

**Dependency roles.**
[[theory/g0_cycles/L2372_word_realized_plus_factor_transport/_index|L2372 supplies the exact plus-pair identity and full residual conditions]], while
[[theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_index|L2373 specifies the ordinary primitive source and its unchanged forcing]].

The residue test is a necessary condition, not a word-realization theorem.
The finite checks use actual positive words, transported flags and the
original conductors. Their control source is ordinary only at changed
forcing. A complete source-conditioned repair is still required.

**Standing.** Author-recorded, tier 0. No independent verification or
exclusion of E_min is asserted.

**How to verify.** Read the argument in `_proof.md`, then run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/main.py
```

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/evidence/_index|The evidence contract specifies all retained inputs and exact checks]].

## Roadmap

The stated result has no remaining mathematical obligation. The complete
actual-source implication remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/_index|the source-conditioned spacing and word-transport continuation]].
