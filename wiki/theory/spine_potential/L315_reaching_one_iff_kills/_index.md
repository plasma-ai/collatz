---
name: theory/spine_potential/L315_reaching_one_iff_kills
desc: |
  L315 (reaching-one iff): the charter conjecture is equivalent to
  the conjunction of the three kills -- G0 (no nontrivial T-cycles,
  L526), G1 (tower kill, L527), and G2' (top-density kill, L528).
  The program's three-front decomposition as one claim; the
  equivalence is kernel-proved (`Collatz.L315.claim`, tier 2: the
  whole-statement fidelity audit and its grade are filed under
  evidence/verify/) while all four component targets stay open.
  Proved; map: C/T.
tags: []
sources: []
id: L315
statement: |
  Every positive C-orbit reaches 1 if and only if all three kills
  hold: (G0) every positive T-periodic point is 1 or 2 (the L526
  statement); (G1) no divergent positive T-orbit has its checkpoint
  depths tending to infinity along pd times (the L527 statement);
  and (G2') no divergent positive T-orbit has a bounded-depth pd
  subsequence (the L528 statement). [map: C/T]
status: proved
tier: 2
lean: Collatz.L315.claim
depends_on: [L526, L527, L528, L529, L25]
created: 2026-07-23T20:35:00Z
updated: 2026-10-22T04:56:13Z
---

# theory/spine_potential/L315_reaching_one_iff_kills

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/_index|evidence/]]: Evidence lane for L315, whose proof is the kernel declaration
`Collatz.L315.claim` checked by the Lean gate: no author harness of its
own; verify/ holds the independent whole-statement fidelity audit
record that, with the kernel proof and the clean-checkout gate,
warrants the card's tier 2.

***

**Significance.** This is the program's mission decomposition stated as a
single claim: the charter conjecture (Core's `CollatzConjectureC`) is
equivalent to killing the three ways it could fail -- a nontrivial cycle
([[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]), a divergent
orbit realizing the tower horn
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]), or a divergent orbit
realizing the top-density horn
([[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]). The
Lean statement is literally the iff between `CollatzConjectureC` and the
conjunction of the three sibling statement shells, so proving the three
kills -- or refuting one -- moves the target itself. The problem the
reduction splits is tracked at
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture's problem
page, which names the two weak forms as problems of their own and records
the results claimed about it from outside the project]].

**Route to a proof.** The forward direction is elementary: if every
C-orbit reaches 1, the
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] bridges carry
reaching-1 to the T-side, where the orbit is trapped in the trivial cycle
{1, 2} -- killing nontrivial cycles and divergence at once (the horn kills
follow since divergence has no witness at all). The backward direction is
an orbit pigeonhole: an orbit that does not tend to infinity repeats a
value, hence contains a periodic point; by G0 that point is 1 or 2, so the
orbit reaches 1, and G1 + G2' exhaust divergence because the horns
partition classically (H1 is literally not-H2; the partition is
kernel-proved as `Collatz.L527.h1_iff_not_h2`) -- the divergence
notion they exhaust is
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529's shared
no-divergent-orbit shell, which the kernel assembly consumes as the
face the two horn kills conjoin to]]. The full assembly is
kernel-proved as `Collatz.L315.claim` in this claim's proof module: the
two orbit atoms it needs (the cycle through 1; the orbit pigeonhole
dichotomy) live in the claim's namespace, and no amortization apparatus
is consumed -- the equivalence layer is anchor-free.

**Standing.** Proved, holding at tier 2: the declaration named in the
`lean:` field, `Collatz.L315.claim`, is kernel-proved, type-checks against
its statement shell, and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). Its kernel statement is literally
`CollatzConjectureC <-> (L526.statement /\ L527.statement /\
L528.statement)`: the equivalence between the charter conjecture and the
conjunction of the L526, L527 and L528 statement shells. The independent
whole-statement fidelity audit of that declaration is retained under
[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]]:
as of 2026-09-17T18:18:48Z the reviewer (fresh-context session, Claude Fable
5.1; `report.md`) audited the declaration's type against this statement field
with its `[map: C/T]` convention and the L526, L527 and L528 statement fields
it names, and returned **refutation-failed** -- "each of those four Lean
statements renders its card statement faithfully under the `[map: C/T]` and
`[map: T]` conventions with the corpus's C and T"; the grader (separately
spawned fresh-context session, Claude Fable 5.1; `grade.md`) graded the
report **PASS** and asserted tier 2 for L315 at that revision. The audit
covered declaration types only; proof bodies rest on the kernel and the axiom
audit. The reviewer read this card's front matter (then `tier: 2`) and the
L315 ledger rows as commissioned, not the card body, and disclosed two
read-set expansions — the L529 `statement:` field, and one-line grep
fragments of card bodies, one of them the opener of this Standing paragraph
as it then read, "Proved, holding at tier 2: the declaration named in the",
the other a half-sentence of the L527 body; the grader weighed both as "Not a
contamination": the L529 text "also appears in the L529 ledger row already in
the set, so it added nothing", the Standing opener names "tier 2, which the
front matter and ledger already state", and "Neither fragment carries a
verdict, a review, or content the report relies on"; the record's filing page
states the ruling. The non-author clean-checkout Lean gate ran at filing
(`bash scripts/gate.sh --clean` on the filing tree of 2026-09-17T20:31:07Z,
exit 0, its `lean/` subtree identical to that of 2026-09-17T18:18:48Z), and a
non-author ran a confirming clean gate on 2026-10-04 over the default branch's
Lean tree as it stood on 2026-10-04T22:49:57Z; both trees were on
Lean v4.32.0-rc1. The warrant is bound to the non-author clean gate of
2026-10-13 (receipt
`wiki/theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/clean_gate/clean_gate.json`,
with the captured log `clean_gate_log.txt` beside it), run from
2026-10-13T20:24:59Z to 2026-10-13T20:34:43Z over a fresh archive of the whole
`lean/` tree of the change that moved the project to Lean v4.34.1, as committed
at 2026-10-13T20:18:11Z, exit 0, which built the claim's modules, reported
`AUDIT PASS` with 0 compiler axioms over 32 claims and matched the committed
self-test stamp. Only the toolchain pins changed for this claim: its row of
`lean/Manifest.json` is identical to its row on the earlier bound tree, its
surface included, so no grade decision is needed. The warrant is keyed to the
build inputs under `lean/`. Under the carry-forward rule
(`docs/verification.md` "Exact subjects and durable evidence"), which overrides
the grade's own wording about later changes, the warrant carries forward over
every later change to the build inputs while (a) the ordinary gate passes and
(b) the claim's statement is unchanged in meaning: its declaration
`Collatz.L315.statement`, every definition it reaches, its manifest row over
every field both rows carry except `module`, and the `statement:` field above.
A later change under `lean/` does not lower this card; only a change that ends
coverage is listed here, with what it touched, until the claim is re-graded,
and none is listed. The carry-forward check last ran on 2026-10-22, over that
day's tree, and found the statement unchanged in meaning. The statement text is
unchanged since the reviewed revision; the change that lowered the row changed
only standing prose.
Dependency reading at filing: L25, consumed only through its kernel
declaration `Collatz.L25.claim` in the proof, read proved, tier 0 at
filing (for want of its own retained fidelity
record) and reads proved, tier 1 in the live ledger on its filed refutation
review, its own fidelity record still owed; the same gate kernel-checks that
declaration, and the tier-2 tree rests on the kernel proof and the fidelity
audit, not on L25's card tier.
The four component targets it relates -- the charter conjecture and the
three kills -- all remain open; the tier is the equivalence's, never
theirs.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the program's three-front decomposition: the
kernel-proved equivalence binding the charter conjecture to the
chapter's three kill shells, which stay open by design]].

## Roadmap

- [x] The equivalence proved: `Collatz.L315.claim` is kernel-proved and
  passes the axiom audit.
- [x] Tier 2: the independent whole-statement fidelity audit of
  `Collatz.L315.claim` as of 2026-09-17T18:18:48Z -- the reviewer's
  report (refutation-failed), the separate grader's grade (PASS, tier 2
  asserted) and the non-author clean-checkout Lean gate at filing -- is
  filed under `evidence/verify/statement_fidelity/`.
- [x] Re-bound to the Lean v4.34.1 tree: the non-author clean gate of
  2026-10-13, under `evidence/verify/clean_gate/`, ran from
  2026-10-13T20:24:59Z to 20:34:43Z over the `lean/` tree of the change that
  moved the project to Lean v4.34.1, as committed at 2026-10-13T20:18:11Z,
  exit 0; only the toolchain pins changed for this claim. The earlier
  non-author clean gates checked the trees of 2026-09-17T20:31:07Z and
  2026-10-04T22:49:57Z, on Lean v4.32.0-rc1.
- [x] Closed by the carry-forward rule (`docs/verification.md` "Exact
  subjects and durable evidence"): no fresh non-author clean gate is owed
  after a later change under `lean/`; the warrant carries forward while the
  ordinary gate passes and the statement is unchanged in meaning, checked by
  `scripts/claim_carry_forward.py`, and a change to the statement's meaning
  ends coverage of the new tree until the claim is re-graded.
- [x] The assembly is anchor-free: the
  [[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] bridges
  forward, the orbit pigeonhole plus the kernel-proved horn partition
  (`Collatz.L527.h1_iff_not_h2`) backward.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/top_density_front/_index|top_density_front]]
  (G2', first by board rank) -- ways in on L528's doors.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/cycle_front/_index|cycle_front]]
  (G0) -- ways in on L526's doors.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/tower_front/_index|tower_front]]
  (G1) -- ways in on L527's doors.

**Next:**

1. Push the fronts in board order -- top-density, cycle, tower -- each
   through its shell's own ranked doors; proving the three kills, or
   refuting one, moves the target itself.

## Research

Approaches and exploratory work concerning L315 are collected in
[[research/spine_potential/reaching_one_iff_kills_l315/_index|its research collection]].
