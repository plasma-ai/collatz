---
name: theory/g1_tower/L594_exit_regime_r1_r2
desc: |
  L594 (R-1/R-2, the near-critical exit regime — one card, two
  parts): R-1, cofactor vacuity at g = 1 — consecutive mantissas
  across a gap-1 hop are coprime, so cofactor-conditioned local laws
  hold vacuously there and repair nothing; R-2, divergent-side
  self-termination, an explicit conditional on L579(iv): the
  near-critical gap-1 non-increasing-bank regime cannot persist as a
  tail on a divergent orbit, which leaves it infinitely often. Exit
  density is not claimed. Map: T.
tags: []
sources: []
id: L594
statement: |
  R-1/R-2 — THE NEAR-CRITICAL EXIT REGIME (one card, two parts). Setting:
  L577's anchor vocabulary; THEOREM U (L379, tier 1, fenced):
  m′·2^{d′+g} = 3^d·m + (2^g − 1), g = v₂(3^d·m − 1) ≥ 1. The
  near-critical regime of the rank-1 door: g = 1 ∧ m′ ≤ m.
  (R-1) COFACTOR VACUITY AT g = 1 (proved statement). At every anchor hop
  with g = 1 the Mersenne carry is 2^1 − 1 = 1, so the cofactor law
  gcd(m, m′) | 2^g − 1 forces gcd(m, m′) = 1: CONSECUTIVE MANTISSAS ACROSS
  A GAP-1 HOP ARE COPRIME. Consequently every consequence of the cofactor
  law is satisfied VACUOUSLY on gap-1 hops, and no cofactor-conditioned
  local law can price the near-critical regime — read exactly as the
  colon clause that follows, which is all this sentence quantifies:
  adjoining gcd(m, m′) | 2^g − 1 as a per-window or per-stretch
  hypothesis repairs nothing there (the door's refuting witness families
  have g = 1 on every window and satisfy it verbatim). Census fact beside
  the statement (computational evidence, exact integers, regenerated in
  full by the committed evidence at its default census bounds — no census
  fact beyond what that run reproduces is asserted): the cofactor
  identity holds with zero violations on 1,888,645 anchor hops, and the
  mutation control gcd | 2^g + 1 fires.
  (R-2) DIVERGENT-SIDE SELF-TERMINATION (explicitly conditional
  statement; composition of surviving fragments). Conditional on L579(iv)
  (read live at its row): along the door's refuting witness families (the
  per-window family and the iterated near-critical staircase) the bank
  strictly decreases (m_{i+1} < m_i, exact bracket m_1 < m_0 < 4·m_1 per
  hop), so an infinite tail of such hops on any orbit would have g_n ≤ 1
  and m_n ≤ m_N — a bounded-(g, m) anchor tail, which L579(iv) excludes
  on every divergent orbit — hence, under that conditional and nothing
  stronger, THE CONFIGURATION THAT KILLS EVERY UNCONDITIONAL COST LAW
  CANNOT PERSIST ON THE DIVERGENT SIDE: A DIVERGENT ORBIT LEAVES THE
  NEAR-CRITICAL GAP-1 NON-INCREASING-BANK REGIME INFINITELY OFTEN.
  (Exit DENSITY is not claimed: L579(iv) yields
  exits infinitely often; arbitrarily long finite near-critical stretches
  remain possible on divergent orbits.) [map: T]
status: proved
tier: 0
depends_on: [L379, L577, L579, L428]
created: 2026-07-30T02:55:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L594_exit_regime_r1_r2

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L594_exit_regime_r1_r2/_proof|_proof]]: Proof of L594: R-1 by one substitution (g = 1 into the carry) on
the cofactor law's one-line derivation from THEOREM U; R-2 by the
witness bracket m′ < m from the near-critical landing
2^{d′−1} < 3^d ≤ 2^{d′}, the eventual constancy of a non-increasing
positive-integer tail, and L579(iv).

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/_index|evidence/]]: The witness family and the exit census, carried from the rank-1
door: bar_currency_witness.py (the near-critical family's exact
bracket and pd flags) and exit_price_probe.py (THEOREM U and the
cofactor identity on every census anchor hop, the regime/exit
classification, schedules, mutations), with the entry point pinning
R-1's full-corpus census counts.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the exit-price
program whose near-critical regime this claim closes as a tail]].

**Dependency roles.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor
vocabulary]] supplies the statement's anchor setting.

## Significance

The two structural facts of the rank-1 door's near-critical regime
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]],
whose repaired clause 1 and refuting-mechanism blocks this card records as
claims): R-1 says the regime is invisible to the cofactor lane — the
cofactor law ([[theory/g1_tower/L428_shared_break_ledger/_index|L428]]'s
`cofactor_divides_carry` lead, cited as machinery) is satisfied vacuously
at `g = 1`, so no cofactor-conditioned LOCAL law can price the regime, and
the cofactor lane's live use is cross-hop arithmetic only; R-2 says the
regime self-terminates on the divergent side — the configuration that
kills every unconditional cost law cannot persist as a tail
([[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](iv)), so the
door's sharpened question is the EXIT price, not the regime's interior.
Exit density is not claimed and remains the open supply side.

## How to verify

[_proof.md](_proof.md) is short: R-1 is one substitution plus the cofactor
law's one-line derivation from THEOREM U
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 0,
author-recorded, fenced); R-2 is the witness bracket, a non-increasing
positive-integer tail, and L579(iv). `evidence/main.py` runs the two probes
carried from the door — `bar_currency_witness.py` (the witness family's exact
bracket and pd flags, exact-integer certificates printed per row) and
`exit_price_probe.py` at its default census bounds — and requires R-1's
full-corpus census counts to reproduce exactly (1,888,645 anchor hops, zero
violations, the exit classification, a firing wrong-divisor mutation). The
statement's census clause asserts exactly what this run regenerates and nothing
beyond it.

## Current standing

Proved as repaired, author-recorded at tier 0. Two whole-claim
verification reports exist for this claim, both only in git history,
neither filed under this claim's `evidence/verify/` and neither reading
the repaired statement above, with no grade of either retained in this
repository: the first-cycle verifier's tracked `memory/report.md` at
commit a101d8fd7 (the sections headed L594), verdict refutation-failed on
the pre-repair statement (a same-chain pass); and the second-cycle
verifier's tracked `REPORT.md` at commit ace906ea9 (the L594 section),
verdict refuted-as-stated on the pre-repair card. Both were removed from
the tree at commit c38df5acb. No record covers the repaired statement, so
no tier is warranted; the statement above is the repaired statement, and
the refuted verdict attaches to the pre-repair statement only. The
statement's gloss "L379, tier 1" records the ledger as it stood when the
statement was filed; L379 is consumed at the standing on its own card. The
second cycle (structurally disjoint from the first) refuted the pre-repair
card AS PRINTED on two defects, graded in the commissioning chain, not by
the author: (1) R-2's proof consumes L579(iv) load-bearing at tier 0 while
the pre-repair card labeled the result `proved` — the composition is valid
but the result is CONDITIONAL until L579(iv) survives an independent pass
(and L579 is itself refuted-as-stated in the owner's adjudication, so the
condition is live); (2) the exact wild-subcorpus census is not
reproducible from the frozen artifact (its generator is absent — an
unauditable whole-statement clause; the count was not numerically
contradicted). R-1 SURVIVES both cycles outright (the cofactor law
`s(b·2^{d′+g} − a·3^d) = 2^g − 1`, coprimality at `g = 1` immediate).
Repair falls to the owner: restate R-2 as an explicit conditional (or
prove the bounded-tail exclusion in place), and commit the census
generator with pinned counts or delete the census sentence. The repair
executes exactly that shape, on the conservative branch of both
disjunctions: R-2 is restated in the statement as an explicit conditional
on L579(iv) (read live at its row) and asserts nothing outright; the
unreproducible wild-subcorpus census sentence is deleted, the statement
keeping exactly the counts the committed evidence regenerates (the
full-corpus identity census and the firing mutation control), labeled as
such. The gate recorded with that repair — L579's repaired card surviving
a verification pass — has since cleared: L579 survived the post-repair
verification's isolated blind pass refutation-failed and holds tier 1
(read live); that gate concerns the premise, not this claim's own record.
The paragraph below records the FIRST cycle's result, kept for the record.

First cycle: authored and verified same-chain (a non-author pass
within the authoring chain). The pinned statement survived an
independent fresh-context adversarial verification charged to refute it,
reading only bytes at pin `70354aa19b6aa4987e52373e1a79f5f6dce4df49`:
R-1 is proved outright under that pass (the substitution
`s(b·2^{d′+g} − a·3^d) = 2^g − 1` re-derived, coprimality at `g = 1`
immediate); R-2 is a valid composition conditional on L579(iv) — the
pass's strongest counterattacks (the orbit-dependent choice `M = m_N`;
the infinitely-often quantifier) failed — and the census totals
reproduced on a disjoint direct-anchor route. The two premise legs a
tier assertion would need are met (the batch dependency-ordered pass
adjudicated L577 refutation-failed, and L579's repaired card survived
the post-repair verification's isolated blind pass refutation-failed;
both ledger rows hold tier 1), but that first-cycle pass was
same-chain, read the pre-repair statement, and left no report, legs or
grader judgment under this claim's `evidence/verify/`; its findings
survive only in this card's prose and in the history-only report named
above. The row therefore stays author-recorded until a fresh-context
review of the repaired statement is filed and graded under
`evidence/verify/`. The two dependency legs read L577's and L579's
live ledger rows; those claims retain their independent verification
harnesses under their own `evidence/verify/`. The consequence sentence
is pinned to its colon clause's narrow reading in the statement. Row
citations read live tiers: L379 author-recorded at tier 0 (fenced to
hop identities), L577 and L579 tier 1, L428 open (machinery citation).

## Roadmap

- [x] Statement (both parts, with the census fact's rung named inside),
  proof, and runnable evidence with pinned census counts filed; the
  rank-1 door's clause-1 repair and refuting-mechanism blocks point here.
- [x] Statement repair per the second-cycle verdict (by the owner): R-2
  explicitly conditional on L579(iv); the unreproducible wild-subcorpus
  census sentence deleted, the reproducible counts kept and labeled.
- [x] Same-chain adversarial verification of the pre-repair statement (run
  at the pin above; survived — R-1 outright, R-2 conditional on L579(iv);
  the broad consequence sentence pinned to its colon clause's narrow
  reading); its report survives only in git history at commit a101d8fd7,
  with no grade retained, and is not a record for the repaired statement.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths of the repaired statement, an independent fresh-context
  reviewer's report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer. The premise legs (L577
  refutation-failed under the batch dependency-ordered pass; L579's repaired
  card refutation-failed under the post-repair verification's isolated blind
  pass) are met; the claim's own record is what is missing.

**Next:**

1. Consumers: the door's exit-price pose (what does the exit hop pay, in
   which currency) composes against this card's regime facts.
