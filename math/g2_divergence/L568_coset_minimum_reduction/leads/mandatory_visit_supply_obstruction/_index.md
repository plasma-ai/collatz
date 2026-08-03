---
name: g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction
desc: |
  The finite-local mandatory-read supply lower bound is ZERO, exactly:
  in the exhaustive 2048-thread descending family over the rungs
  (19,12), (13,8), (12,7) at v = 6, exactly 100 threads are
  keyhole-admissible, 92 of them have zero reads at the three
  designated states, 83 at EVERY visit of their actual orbits to the
  required heights (the two quantifiers differ and both are produced by
  the battery), and explicit all-plus and all-twin witnesses are
  read-free at every required-height visit and terminate — so a
  positive supply theorem cannot be finite-local: L582 (proved, tier 2)
  realizes every finite nonzero parity word by a convergent orbit,
  hence no fixed finite parity/residue proxy implies divergent residual
  membership.  Tier-0 author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T22:34:59Z
updated: 2026-07-31T22:34:59Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/_index|evidence/]]: Five exit-bound legs: the exhaustive census over all 2048 threads
(the three full height-window censuses, the joint class/sheet/dip/read
tables, the thread sweep, the witnesses end-to-end), an independent
modular replay computing every aggregate a second way, five named
census mutation controls each of which must die, the all-visits
recount producing the 83 (with witness pins), and the recount's own
planted quantifier-collapse control.  main.py dispatches all five.

***

**Status: open.**  This lead prices the finite-local form of the supply
question that
[[g2_divergence/L568_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]
leaves open on this ladder: whether mandatory rung-scale visits can be
FORCED to read.  At the base-rung family the answer is no, exactly, with
the sharp bound zero under both visit quantifiers;
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
shows the zero is generic rather than a boundary artifact and carries the
growing-depth continuation.

**Coordinate.**  That of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]]
clauses 7, 9 and 10, used verbatim.  `T(n) = n/2` (n even), `(3n+1)/2`
(n odd).  Fix `v = 6` and the rungs `(19,12), (13,8), (12,7)`; at `(A,K)`
put `D = |2^A - 3^K|`.  For a height-`A` state `2^A <= m < 2^{A+1}` set
`R = m - 2^A`, `X = [D R]_{2^A}`, `b = [-X]_D`, `B_0 = b`,
`B_{h+1} = (B_h + (B_h mod 2) D)/2`.  With `H = <2> <= (Z/DZ)^*`, a base is
plus-sheet when `b in H`, twin-sheet when `b in -H` (merged when both).  An
endpoint `h` is a **dip** when `h >= 6`, `B_h` is odd and `2^6 B_h < D`
(strict), and a **read** when it is a dip and `m`'s tape block on `[h-6, h]`
is `0^6 1`.  Endpoints `0 <= h <= A` inclusive.  Only L568's
**unconditional** dictionary is used; refuted L419 is not used anywhere.

**The family.**  `F = {N = 2M : 2^19 <= M < 2^20, 2^8 | M}` — 2048
descending threads.  The three designated states of a thread are
`M, M/2^6, M/2^7`, at heights 19, 13, 12: actual orbit states joined by
actual halving, each with actual predecessor `2m` (no assertion that an
arbitrary even state has that predecessor).  A thread is
**keyhole-admissible** when all three designated bases lie on a plus or
twin principal sheet.  This is a finite local proxy; it makes no
divergence assumption.

**The finite result (exhaustive, exact).**

1. The three full height-window censuses retain 296 nonzero joint
   `(class, sheet, dip endpoints, read endpoints)` rows.
2. `|F| = 2048`; exactly **100** threads are keyhole-admissible; exactly
   **92** of these have zero reads at the **three designated states**.
   When **every** visit of each admissible orbit to the three required
   heights is counted, the zero-read count is **83/100**.  The two numbers
   answer different quantifiers and are not interchangeable; both are
   printed by the evidence battery (the all-visits recount produces the
   83, and its planted quantifier-collapse mutation must die).
3. The sharp universal mandatory-read lower bound is **zero under either
   quantifier**.  The all-plus seed `N_+ = 1090048` and all-twin seed
   `N_- = 3 · 2^19 = 1572864` have zero reads at **every** visit to the
   required heights and reach 1 (in 90 and 24 shortcut steps).
   `N_- = 2 · m_19(3072)`: the all-twin witness is the depth-3 instance of
   the universal boundary ray that
   [[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
   proves — the same object, not an independent finding.

**Nonlocality obstruction.**  L582 (live ledger: proved, tier 2) realizes
every finite nonzero parity word by a convergent positive orbit.  Hence
membership in any fixed finite parity proxy cannot imply membership in a
divergent residual class: the realization is a member of the proxy's set
and converges.  The displayed read-free witnesses are nondegenerate
principal-sheet examples and themselves converge.  Any positive all-scale
supply theorem must therefore use a genuinely nonlocal condition, prove
that condition independently nonvacuous, and not insert either
nontermination or the desired read conclusion.

**Lens.**  Completion pair: window continuity of `T` (clause 9 of
endpoint_height_reach) makes the height-`A` landings mandatory — the
archimedean side; the read law at those landings is the exact 2-adic
residue statement of clause 10.  Sign-site: the `+1` enters through the
exact carry/base `b = [-[DR]_{2^A}]_D` and through the separately computed
`H` and `-H` sheets; both sheets carry explicit read-free certificates, so
the conclusion does not arise from collapsing them.  Kill tests: the tape
block is read from an actual positive integer orbit — an L34
constant-stride ghost has no integer residue at a visit and cannot
instantiate any certificate here; nothing concludes a cycle kill, a
divergence statement, or an all-orbits-home claim; covariance has nothing
to scale, since the deciding data are an exact carry and an exact digit
block.

**What is not claimed.**  No divergent orbit, no asymptotic density, no
residual-class membership, no shell kill, no Collatz implication, no
all-rung supply theorem; nothing about rungs beyond the three enumerated
(the growing-depth continuation lives on
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]];
the finite-local zero also persists at near-critical rungs, by the
universal boundary ray of
[[g2_divergence/L568_coset_minimum_reduction/leads/near_critical_read_supply/_index|near_critical_read_supply]]
rather than this family).
The zero lower bound is a statement about this finite family's designated
and realized visits, not about the visits of any divergent orbit; the
local completion-reading relation is not L568's residual-orbit reading, as
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]]
records with an exact terminating witness.

## Adversarial standing and dependency classification

**Standing.**  This card (whole) has survived one independent blind
refutation cycle: an isolated fresh-context steward, charged to refute,
recomputed every count, filter, split, and witness on its own
exact-arithmetic engine — the 100/92/83 two-quantifier split, the nine-head
delta, the 296 joint rows, and both terminating witnesses walked
end-to-end — and the refutation failed on every component.  The steward's
harness is preserved runnable at `evidence/verify/` (four exit-bound legs,
covering this card and clauses 1–4 of
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]).
These are component verdicts under the charter, not tier assertions: the
card stays **tier 0** — one survived independent steward cycle is recorded
standing, and a tier move belongs only to the promotion machinery.

**Dependency classification (the steward's part-(e) finding, ruled at the
commissioning pen).**  The components consume the L568 coset dictionary and
reading-coordinate semantics at their live tier-0 standing.  The
classification of record: this conditionality rides in-statement on the
leads — the components' claims cite the dictionary at its filed standing
and no sentence asserts above it — so the verdicts stand as component
verdicts with the dependency noted here, and no card surgery is owed.
