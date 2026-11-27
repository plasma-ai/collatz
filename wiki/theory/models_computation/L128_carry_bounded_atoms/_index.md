---
name: theory/models_computation/L128_carry_bounded_atoms
desc: |
  L128 (carry-bounded atoms): the structure bundle of the fixed-C
  carry language W^(C) — live Nerode classes are unions of
  binding-endpoint atoms (the exactness converse stays a
  conjecture), the language is identical at b = +-1, a
  two-sided-margin indistinguishability depth bound, certified
  15/41-class Nerode lower bounds with complete pairwise
  separation matrices, and the periodic-word carry law pinning a
  cycle word's carry fixed point to its base element exactly.
  Proved; map: shortcut T.
tags: []
sources: []
id: L128
statement: |
  Fix a rig (m, b): m odd >= 3, b = +-1, under the shortcut map
  T(n) = n/2 for even n, (m n + b)/2 for odd n. Over LSB-first
  parity words p in {0,1}^* define integer carries rho_0 = 0 and,
  reading letter i (0-indexed): rho_{i+1} = rho_i on letter 0,
  m rho_i + b 2^i on letter 1; the normalized carry r_i =
  rho_i / 2^i evolves by f_0(r) = r/2, f_1(r) = (m r + b)/2 from
  r_0 = 0. For integer C >= 1, W^(C) = { p : |rho_i(p)| <= C 2^i
  for all i <= |p| } (prefix-closed). LEMMA BUNDLE: (A1,
  one-directional) live Nerode classes of W^(C) are unions of the
  atoms cut out of the reachable r-set by binding constraint
  endpoints, and if only finitely many binding endpoints have
  reachable values strictly on both sides then W^(C) is regular;
  the converse A1' (classes are EXACTLY the atoms) is a
  machine-corroborated conjecture, not proved. (A2) constraint
  endpoints are m-adic rationals, reachable values are dyadic with
  0 the only integer, and 0 is excluded from the endpoint closure,
  so no reachable value ever equals an endpoint. (B) W^(C) under
  (m, -b) is literally the same language as under (m, +b). (C,
  two-sided-margin form) if | |image_t(r)| - C | > (m/2)^t delta
  for all t <= k on every word prefix — live images below the
  bound and dead images above it by more than (m/2)^t delta — then
  no word of length <= k separates states at distance delta; the
  original one-sided form is FALSE. (D) machine-certified lower
  bounds: for each rig in {(3,+1), (3,-1), (5,+1)} and C in
  {1, 2, 4}, the live Nerode congruence of W^(C) has at least 15
  (C = 1) resp. 41 (C in {2, 4}) classes, by certified chains with
  complete pairwise separation matrices consuming only the proved
  direction of A1. (E) periodic-word carry law: for a nonempty
  period v of length k with h ones, the period map on carries is
  affine with ratio lambda = m^h / 2^k != 1 and fixed point
  r* = rho(v) / (2^k - m^h); if v is the coding word of a T-cycle
  through n0 then r* = n0 EXACTLY; positive cycles are
  carry-permanent at b = +1 (sup |r_i| = the maximum cycle
  element) and carry-transient at b = -1 (explicit exit level for
  every C). W^(C) regularity itself lies outside this bundle and is
  consumed nowhere in it: L114 decides W^(C) NOT regular for
  every rig with m in {3, 5} and every fixed C >= 1.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L128.claim
depends_on: []
created: 2026-07-23T18:30:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/models_computation/L128_carry_bounded_atoms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L128_carry_bounded_atoms/_proof|_proof]]: Proof of L128 (carry-bounded atoms): the interval structure of
liveness and the one-directional atom lemma A1, the endpoint
closure with the zero-exclusion A2, the one-line b-negation
identity B, the two-sided-margin depth bound C with the refuted
one-sided form recorded, the certificate semantics of the
Nerode lower bounds D, and the periodic-word carry law E with
the cycle-element identity and the sign-consumption dichotomy.

[[theory/models_computation/L128_carry_bounded_atoms/evidence/_index|evidence/]]: Machine evidence for L128: the effective-endpoint tables, A/B
sandwich, certified Nerode chains, and periodic carry law
rebuilt from claim-local definitions (exact Fractions) and
verified by pure-integer carry walks — chain points
re-reached, all 105/820 pair separations re-decided by full-word
membership, the two-sided Lemma C implication and one-sided
counterexample, the b-negation identity, four cycle certificates
with exact exits and sups, and three mutation probes. Quick
~0.4 s, full ~23 s.

***

**Significance.** The structure layer under the non-regularity
capstone: everything the corpus knows about HOW the fixed-C
carry-bounded language W^(C) organizes its states. Lemma A turns
Nerode classification into interval geometry (atoms cut by binding
endpoints) and yields the one clean regularity criterion the layer
has (finitely many effective endpoints implies regular); Theorem D
converts that geometry into machine-certified lower bounds on the
Nerode index that are independent of any conjecture; Lemma E is
where the additive sign b is consumed — the carry walk of a cycle
word has the cycle's base element as its exact fixed point, so
carry-permanence reads off the sign of b for positive cycles. The
regularity question this page's tables point at is settled by
[[theory/models_computation/L114_carry_language_nonregular/_index|L114]]:
W^(C) is not regular at any fixed C, which retroactively upgrades
the coverage-DP block of [_proof.md](_proof.md) from "blocked on an
open gap" to a theorem-grade wall. L114 consumes nothing from this
page; the dependency runs the other way only as context.

**Conventions.** Words are abstract LSB-first parity words over
{0, 1} (1 = odd step), prefix-closed, no canonicity constraint —
the same alphabet convention as L114 and NOT the canonical base-2
integer encoding of the D_k automata
([[theory/models_computation/L20_dk_exactly_regular/_index|L20]], L129).
The bridge to orbit arithmetic is exact: by Terras coding a word w
of length i is the parity prefix of one residue class mod 2^i, the
level-i class map is T^i(n) = (m^{a_i} n + rho_i)/2^i on that
class, and r_i = rho_i / 2^i measures the deviation of the class
orbit from its linear model — p in W^(C) iff the class chain of p
stays within additive deviation C 2^i of linear at every level.
The class-level carry quantity M(c) satisfies M(c) <= C iff the
word of c lies in W^(C).

**Quantification form of coverage statements.** Coverage
quantities riding this family — covered(j, C), survivors(j, C),
and any coverage statement about W^(C)-carried certificate
families — are per-class FIRST-DIP data, indexed by integers n
through their residue classes mod 2^j. The intended consumption is
per-integer, by strong induction on n: each integer in a certified
class has some first descent absorbed at a smaller value, and each
n is consumed once, at its first descent. Nothing here tracks
trajectories through repeated window visits, and no closure under
a return map is consumed. In placement terms: the members of the
105 mod 128 first-return window family (L28) have first dips at
j = 2 with carry M = 1 (covered already at C = 1), while the
5-letter window word itself has carry profile rho = (1, 1, 7, 29,
103) with M = 4, inhabiting W^(C) as a prefix only for C >= 4 —
two different word families, both n-indexed, neither
occurrence-tracked.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the bounded-carry hierarchy this claim structures:
the atoms under the carry wall the area's decidability route
climbs]].

**How to verify.** `python3 evidence/main.py --quick` (~0.4 s
measured) or `python3 evidence/main.py` (full, ~23 s measured; the
full mode covers all nine (rig, C) cells at the recorded
horizons). The evidence rebuilds the reachable carry set, the
backward endpoint closure, the binding/effective-endpoint tables,
the certified Nerode chains, and the periodic-word instances from
this page's own definitions, then verifies every claim by
independent walks sharing no code with the builder: chain values
re-reached by pure-integer carry walks, every pairwise separation
re-decided by direct simulation, the effective-endpoint growth
tables matched exactly, the two-sided Lemma C margin and the
one-sided counterexample, the b-negation identity at the data
level, the A/B sandwich at its five feasible cells, and
mutation-falsifiability legs (corrupted certificates must be
rejected).

**Standing.** Proved (see [_proof.md](_proof.md)): all lemmas (A1, A2, B, C in
two-sided form, D, E1-E3) are self-contained; every machine leg the bundle cites
re-ran green (prover and independent checker), and the claim-local evidence
program is green in both modes. Honesty ledger, kept explicitly: the A1'
converse (classes exactly the atoms) is a machine-corroborated CONJECTURE — the
[[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]]
door holds it, and nothing on this page or in L114 consumes it. Lemma C's
original one-sided form is REFUTED (counterexample m = 3, b = +1, C = 1,
r = 2/5, r' = 3/10, word "1") and only the two-sided form stands. The A/B
sandwich ran at 5 of 9 (rig, C) cells — all three rigs at C = 1 plus (5,+1) at
C = 2, 4; the m = 3 cells at C = 2, 4 exceed the check's state cap and are
honestly skipped. The effective-endpoint growth tables are finite-data
observations (a decision signal, never a criterion); the decision itself is
L114's theorem. A fresh-context refutation program against the bundle is
recorded walled at the
[[research/models_computation/carry_bounded_atoms_l128/doors/refute_the_atoms/_index|refute_the_atoms]]
door. Author-recorded at tier 0. An independent fresh-context verification
pass (exact arithmetic, checker frozen before any author surface was read) is
described here as having attacked the A1' converse itself with a clamped
survival-interval calculus that
enumerates binding endpoints directly — at sixteen (rig, C) cells, beyond the
committed grid and into composite m via (7, +1) and (9, +1), every cut between
adjacent reachable values is separated by an explicit suffix, zero
counterexample candidates, with the survivor-reporting path mutation-tested —
verified A2's dyadic-reachable and zero-only-integer facts at m in {3, 5, 7, 9}
for both signs with 0 never in the endpoint closure, ran the live-tree b = +1
versus b = -1 identity exhaustively (length 16 at m in {3, 5}, 14 at m in {7,
9}), attacked two-sided Lemma C with 3,356 constructed hypothesis-true pairs at
exact worst-margin deltas (zero violations) while proving the one-sided form
false independently, certified Nerode floors at least 27/720/974 at (3, +-1)
and 25/214/738 at (5, +-1) for C = 1/2/4, reproduced all six effective-endpoint
tables exactly by a
structurally different construction, and machine-verified all six cycles of
Lemma E at every rotation; no report, grade or verification record of that
pass is retained in this repository, so it warrants no tier, and the claim
stands as author-recorded until a record is filed under `evidence/verify/`. A
checker preserved under L114's `evidence/verify/` was written from the L114
statement text alone and certifies the floors named above, which imply the
part (D) bounds; it names L114 as its subject and is not a record for this
claim. The
coverage-DP deepening over a fixed-C automaton is walled by L114 (no such
automaton exists at any fixed C); per-level exact DP and budgets growing with
depth remain the live route (L114's open door). The declaration named in the
`lean:` field, `Collatz.L128.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
no `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.

## Roadmap

- [x] Bundle proved (A1 one-directional, A2, B, two-sided C, D, E)
  with the honesty ledger explicit — the refuted one-sided Lemma C
  recorded, the A/B sandwich honestly skipped at its four infeasible
  cells (the m = 3 cells at C = 2, 4, both signs).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject's
  paths and the review date, an independent fresh-context reviewer's report
  with its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (checker frozen
  before any author surface was read, sixteen (rig, C) cells including
  composite m) left none.
- [x] Evidence green in quick and full modes: certified Nerode
  chains with complete separation matrices, effective-endpoint
  tables, four cycle certificates, mutation probes.
- [x] Refutation program walled at
  [[research/models_computation/carry_bounded_atoms_l128/doors/refute_the_atoms/_index|refute_the_atoms]]
  (honest judgment: all eight prongs terminated in re-derivations).
- [ ] The A1' converse — live Nerode classes EXACTLY the binding-endpoint atoms
  — stays a machine-corroborated conjecture, consumed by nothing:
  [[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]].

**Next:**

1. Settle
   [[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]]:
   prove every effective endpoint genuinely separates or exhibit a splitting
   atom — the review's clamped survival-interval calculus (zero counterexample
   candidates at sixteen cells) is the natural starting machinery.
2. Pursue coverage laws only on the live route: per-level exact DP
   and budgets growing with depth (the fixed-C automaton route is
   walled by L114; see L114's open door).

## Research

Approaches and exploratory work concerning L128 are collected in
[[research/models_computation/carry_bounded_atoms_l128/_index|its research collection]].
