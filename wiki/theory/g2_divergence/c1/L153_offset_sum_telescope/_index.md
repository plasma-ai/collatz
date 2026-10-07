---
name: theory/g2_divergence/c1/L153_offset_sum_telescope
desc: |
  L153 (offset sum telescope): along any backward chain of the
  3n + eps system the branch offsets telescope -- the product of
  (1 - eps 2^(-m)/u) equals 3^L u_end/(2^A u_start) -- so the
  offset sum is on the 2-3 lattice iff u_end = 3^a u_start: the
  chain is closed (a cycle) or ends in a 3-power tail. Explicit -1
  cycles (9/8, 2187/2048); a non-root closed +1 relation is
  equivalent to a nontrivial 3n+1 cycle. Proved; map: C backward
  chains, in-statement.
tags: []
sources: []
id: L153
statement: |
  Backward-chain conventions, named in-statement: fix a sign
  eps in {+1, -1}. A backward chain of the 3n + eps system is a
  sequence u_1, ..., u_{L+1} (L >= 1) of odd positive integers
  with u_{i+1} = (2^(m_i) u_i - eps)/3 for integers m_i >= 1
  (integrality required; the objects are x-free -- no window
  condition enters). Since u_i is odd, m_i is determined:
  m_i = v2(3 u_{i+1} + eps). Read backwards, chains are exactly
  the orbits of the forward odd map
  f_eps(w) = (3w + eps)/2^(v2(3w + eps)) on odd numbers; a chain
  is CLOSED iff u_{L+1} = u_1, and closed chains are exactly the
  cycles of f_eps. The offset of a branch (u, m) is
  theta_eps(u, m) = log2(1 - eps 2^(-m)/u), the offset sum of a
  chain is sum_{i=1..L} theta_eps(u_i, m_i), its height is
  A = sum_i m_i, and "on the 2-3 lattice" means membership in
  Z + Z log2 3. Claim: (a) (telescoping) along any backward
  chain, prod_{i=1..L} (1 - eps 2^(-m_i)/u_i) =
  3^L u_{L+1} / (2^A u_1); equivalently the offset sum equals
  L log2 3 - A + log2(u_{L+1}/u_1). (b) (lattice dichotomy) the
  offset sum is on the 2-3 lattice iff u_{L+1} = 3^a u_1 for an
  integer a >= 0 (necessarily a = v3(u_{L+1})). In particular, if
  the endpoint is fertile (3 does not divide u_{L+1},
  equivalently the chain is extendable), on-lattice iff CLOSED;
  and the non-closed on-lattice chains are exactly the 3-POWER
  TAILS u_{L+1} = 3^a u_1 with a >= 1, whose endpoint is sterile
  (divisible by 3) and terminates the chain -- no backward step
  leaves a multiple of 3. (c) (explicit -1 relations) in the
  eps = -1 family the root relation 1 -> 1 (m = 1) has offset
  log2 3 - 1, and there are non-root closed relations:
  5 -> 7 -> 5 (m = 2, 1; product exactly 9/8; offset sum
  2 log2 3 - 3) and the 17-cycle (odd members 17, 91, 61, 41, 55,
  37, 25; heights 4, 1, 1, 2, 1, 1, 1; product exactly 2187/2048;
  offset sum 7 log2 3 - 11). The +1 family has the mirror root
  relation 1 -> 1 (m = 2, offset log2 3 - 2). Lattice values do
  not separate closed relations from tails: 9/8 is also the
  product of the non-closed -1 tail 1 -> 3. (d) (the +1 side) a
  non-root closed relation in the eps = +1 family (closed chains
  are on-lattice by (b)) is EQUIVALENT to a nontrivial cycle of
  the 3n + 1 odd map f_{+1}. Scope: (d) proves the equivalence,
  not either side of it -- whether any non-root closed +1
  relation exists is exactly the no-nontrivial-3n+1-cycles
  conjecture, and the finite search box in the evidence is
  machine evidence only, never part of the claim. 3-power tails
  exist on both signs and carry no sign contrast.
  [map: C backward chains; 2-3 lattice]
status: proved
tier: 0
lean: Collatz.L153.claim
depends_on: [L152, L133, L25]
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T20:38:14Z
---

# theory/g2_divergence/c1/L153_offset_sum_telescope

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L153_offset_sum_telescope/_proof|_proof]]: Proof of L153 (offset sum telescope): backward chains and their
determined exponents (chains = reversed orbits of the forward odd
map), the one-line telescoping product, the 2-3 lattice dichotomy
(closed or 3-power tail) via exponentiation plus oddness and
fertility, the explicit -1 relations and both-sign tails in full
integer arithmetic, and the closed-nonroot <-> nontrivial-cycle
equivalence on the +1 side; remarks on value transport, sign
asymmetry, and the exact-cover reading.

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/_index|evidence/]]: Machine evidence for L153: the telescoping identity and the
on-lattice dichotomy verified on every enumerated backward chain
of both signs (8,448 chains in full mode), every explicit relation
and 3-power-tail counterexample re-built step by step with
integrality checks, and the cycle boxes for clause (d) -- the +1
search box with its -1 control returning exactly the known
cycles. Exact arithmetic only.

***

**Significance.** The affine offsets are the value-transport channel
of the backward tree: along any chain the deviations of the selector
cuts from their pure-lattice positions sum to exactly
L log2 3 - A + log2(u_end/u_start) -- the endpoint ratio measured
against the 2-3 lattice. This names what pure-lattice coarsenings
forget (deleting the offsets forgets u_end/u_start, which is why they
fail --
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]] proves
that failure at every depth) and gives the exact-cover program its
accidental-closure guard: along chains with fertile endpoints, cycles
are the ONLY on-lattice relations the one-generation cut family
admits, and the non-fertile exceptions are fully classified as
3-power tails, recognizable from the endpoint alone. Every on-lattice
certificate in exact-cover bookkeeping built on these offsets is
therefore a cycle certificate or a labeled tail -- the precise sense
in which the exact-cover endgame meets the cycle question. The sign
contrast is sharp: the -1 system exhibits explicit non-root closed
relations, while minting a +1 counterpart is exactly minting a
nontrivial 3n+1 cycle.

**Conventions.** The chains and offsets are defined in-statement and
are x-free: no window condition enters, so the objects live one level
below the node calculus of
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]
(whose +1 backward system the eps = +1 chains inhabit; the -1 system
is its sign mirror). The offset theta_eps(u, m) is the deviation of
the branch-(u, m) selector cut from its pure-lattice position in the
frac normal form of
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]] -- that
page proves every one-generation cut is a rational threshold on
2^frac, and this page computes what those thresholds' deviations
transport. Every load-bearing identity is proved inline in
[_proof.md](_proof.md); the dependencies scope the reading, not gaps in
the proof.

**Honesty.** Three points. First, the trap the statement is shaped
around: the naive strengthening "on-lattice iff closed" is FALSE.
Non-closed on-lattice chains exist on both signs -- on the +1 side
1 -> 5 -> 3 (product 27/32 = 3^3/2^5) and the root-free
5 -> 53 -> 35 -> 23 -> 15 = 3 * 5 (product 243/256 = 3^5/2^8), on
the -1 side 1 -> 3 (product 9/8) -- and the dichotomy of (b)
classifies them exactly: 3-power tails. The evidence pins each
counterexample and checks the dichotomy on every enumerated chain.
Second, (d) proves an equivalence, not an existence claim: whether
any non-root closed +1 relation exists IS the 3n+1 cycle conjecture.
The 10^6 search box in the evidence is a finite search with a
control -- the same box on the -1 side returns exactly the known
cycle member sets, so the search has teeth -- and the literature's
verified cycle-free ranges vastly exceed it without being
load-bearing here. Third, the sign-asymmetry reading: closed
relations are where the two signs provably differ in every verified
range (the -1 family has explicit non-root ones; the +1 family has
none in the box), and lattice VALUES carry no such contrast -- the
value 2 log2 3 - 3 arises on the -1 side both from the {5, 7} cycle
and from the non-closed tail 1 -> 3. Any chain-structure-preserving
identification of the two cut families modulo the lattice is
obstructed exactly by the cycle question, never by values.

**How to verify.** [_proof.md](_proof.md) is self-contained: the chain
identity is a one-line telescoping product, the dichotomy is
exponentiation plus oddness and a fertility argument, and the
explicit relations are finite integer computations displayed in
full. `evidence/main.py` re-checks everything in exact arithmetic:
the identity and the dichotomy on every enumerated chain (both
signs), every explicit relation and tail counterexample step by
step, and the cycle boxes for (d) (the +1 box with its -1 control).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L153 as the value-transport channel of its backward-tree lane: the
telescoped offset sum whose lattice dichotomy makes every on-lattice
exact-cover certificate a cycle certificate or a labeled 3-power
tail]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), machine-checked on enumerated chains by the
evidence, and kernel-checked and author-recorded (tier 0): the declaration
named in the `lean:` field, `Collatz.L153.claim`, is kernel-proved and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide), and its independent whole-statement fidelity audit is
retained under
[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]],
but the grade's tier-2 acceptance is out of force.
As of 2026-09-17T18:18:48Z the reviewer (fresh-context session, Claude
Fable 5.1; `report.md`) audited `Collatz.L153.statement` against this
statement field with its in-statement conventions and returned
**refutation-failed**: the declaration renders clauses (a), (b) with its
dichotomy, fertile case, tail case and sterile termination, (c) with all
five displayed relations and their exact value pins, (d) as the
equivalence against the core map, and the closing both-signs tails
sentence, with matching conventions and no strengthened hypothesis or
weakened conclusion; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) graded the report **PASS** and asserted tier
2 for L153 at that revision on conditions that included the non-author
clean-checkout Lean gate, which ran at filing on 2026-09-17
(`bash scripts/gate.sh --clean` on the filing tree of 2026-09-17T20:31:07Z,
exit 0, its `lean/` subtree identical to that of 2026-09-17T18:18:48Z), and
L25 reading proved, tier 2, with no stale mark, when
the record was filed. L25 read tier 0 at filing and reads tier 1 in the live ledger, so
under the contract the acceptance is out of force: a grade written
conditional on a premise's tier is governed by its condition, only a
grader can waive a grader's condition, and the decision filed with the
record that the condition does not bind it applies no grader's accepted
judgment and is neither a grader's nor a decider's assertion. Tier 2 waits
on L25 reaching tier 2, or a fresh grade of the retained report that
resolves the L25 condition, together with a fresh non-author clean gate of
the then-current tree. Three sentences of the statement field are not
conjuncts of the named declaration, disclosed as
the grade requires: (1) the (b) annotation "(necessarily a = v3(u_{L+1}))"
is delivered by the sibling kernel theorem
`Collatz.IsBackwardChain.tail_exponent_eq_padicValNat` with
`three_not_dvd_head`, pinned in `Fidelity.lean`; (2) the gloss
"equivalently the chain is extendable" on fertile is rendered one-way only
(extendable implies fertile, `sterileEndpoint`), the converse true by the
four residue cases in the report; (3) the convention sentences before
"Claim:" -- m_i is determined, chains are exactly the orbits of f_eps,
closed chains are exactly the cycles of f_eps -- are not rendered. Adding
them as conjuncts would be a new subject. The statement text is unchanged
since the reviewed revision; the lowering change of 2026-09-17T20:31:07Z
changed only standing prose. On 2026-09-19 the axiom audit program
(`lean/Audit/Main.lean`) began admitting compiler axioms of the
`native_decide` shape under the rule of `docs/compiler_trust.md`, recording
them in `lean/Manifest.json`; this declaration reaches the kernel through
the three classical axioms only, so the audit's result for it is unchanged.
Dependency reading at filing: L25, whose reaching-one
bridges the kernel proof closure consumes
([[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]],
`L25.syracuse_odd` imported by `Proof.lean`, not by the Lean statement),
read proved, tier 0 at filing (lowered on 2026-09-17T20:31:07Z for want of
its own retained fidelity record, where the grade's recheck condition
expected tier 2) and reads proved, tier 1 in the live ledger on its filed
refutation review, its own fidelity record still owed; the same gate
kernel-checks that declaration, and the kernel proof and the fidelity
audit stand, but the grade's condition on L25's card tier governs the
acceptance. L133 and L152 read
proved, tier 1, at filing and scope the reading only; both read tier 0 in
the live ledger (they read tier 1 as of 2026-09-17T23:05:53Z and were
lowered later for want of a retained record of their own), consumed at
the standing on their own cards and outside the Lean statement and
closure. The earlier
fresh-context refutation review this card described -- the
clause-for-clause match with the historical trap (the refuted naive
"on-lattice iff closed") carried and all three counterexample tails
pinned, the by-hand re-derivations, the 4/4 mutation battery, and the
original attacks (a fresh a = 2 tail witness, a 3.5x independent
enumeration, a method-independent cycle census at 5x the step budget) that
failed to refute the claim -- left only its harness, retained verbatim
under
[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier. The
fidelity reviewer disclosed that printing the card showed its body sections
(Significance, Conventions, Honesty, How to verify, Area frame, Standing,
Roadmap) beyond the `statement:` field, the front matter then reading
`tier: 2` and this Standing paragraph then asserting that the declaration
"renders the whole statement faithfully" on an unretained audit; the grader
ruled the overrun non-contaminating -- "this is the committed body of the
frozen subject page, not material on the contract's exclusion list", the
Standing assertion "is verification content about the subject; the report
shows no deference to it: findings 1-3 record exactly the sentences the
named declaration omits, which the Standing prose denies exist. Nothing in
the mapping table, ProbeB, or the findings could only have come from the
body sections" -- and the record's filing page states the ruling. The
search box in the evidence is machine evidence, not part of the packaged
claim. On 2026-10-07 the proof's remark (S2) was completed: it asserted
that a chain is extendable iff its endpoint is fertile but argued only
that a sterile endpoint has no successor, and it now argues the converse
by the residue of the endpoint mod 3 (the four cases rechecked in
section 4 of `evidence/verify/statement_fidelity/grade.md`); the
statement is unchanged.

## Roadmap

Nothing mathematical is open; (d)'s existence side is the
nontrivial-3n+1-cycle conjecture itself, deliberately outside this
page's claim.

- [ ] Tier 2: L25 at tier 2, or a fresh grade of the retained report that
  resolves the L25 condition, with a non-author clean gate of the
  then-current tree. Beside the kernel proof `Collatz.L153.claim`, the
  independent whole-statement fidelity audit as of 2026-09-17T18:18:48Z
  -- the reviewer's report (refutation-failed), the separate
  grader's grade (PASS, tier 2 asserted on conditions) and the non-author
  clean-checkout Lean gate at filing -- is retained under
  `evidence/verify/statement_fidelity/`; the earlier reviewer
  harness under `evidence/verify/` remains a leg, not a report.
