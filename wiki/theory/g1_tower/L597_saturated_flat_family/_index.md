---
name: theory/g1_tower/L597_saturated_flat_family
desc: |
  L597 (the saturated flat family): for every d >= 1 an explicit
  anchor hop of the shortcut map with gap g in {2,3,4}, cofactor law
  saturated (gcd(m, m') = 2^g - 1), score preserved (flat), local
  reset entry 5d unbounded, and m' < m — both factors of any
  cofactor-novelty-shaped payment exactly one. On the saturated coset
  no exit bar reads clearance size alone; the class-wide wall is
  refuted (the fixed-coset counterfamily forcing novelty 3 is
  recorded). A LOCAL family, chaining impossible. Map: T.
tags: []
sources: []
id: L597
statement: |
  THE SATURATED FLAT FAMILY — the wall against clearance-priced exit
  bars. For every `d >= 1` choose `g in {2,3,4}` with
  `d + g = 0 (mod 3)`, and put

      d' = (5d + 2g)/3,  A = d' + g = 5(d+g)/3,  s = 2^g - 1,
      b = the odd representative of 2^{-A} mod 3^d in [1, 2·3^d),
      a = (2^A b - 1)/3^d,  m = s·a,  m' = s·b.

  Then `(m, d) -> (m', d')` with gap `g` is a genuine anchor hop of the
  shortcut map (verified by replaying the actual orbit: exactly `d` odd
  steps, then exactly `g` halvings, landing on `2^{d'} m' - 1`), and:

  - `gcd(m, m') = s = 2^g - 1` (the cofactor law is SATURATED);
  - `m'·2^{d'+g} = 3^d·m + (2^g - 1)` exactly, with source depth `d`,
    gap `g` and landing depth `d'` all exact;
  - the hop is flat: `5d + 2g - 3d' = 0` — the score `3·v_2(x+1) - 2k`
    is preserved across it;
  - its local reset entry is `3d' - 2g = 5d`, unbounded;
  - `m' < m`, from `2^5 > 3^3`.

  Consequently both factors of any cofactor-novelty-shaped payment are
  exactly one: `(2^g - 1)/gcd(m,m') = 1` and `max(1, m'/m) = 1`.

  WHAT IT WALLS — NARROWED TO WHAT THE CONSTRUCTION PROVES. The family
  lives on the saturated coset `m = 0 (mod 2^g - 1)`, and on that coset
  no bar on exit payments can be extracted from clearance size alone:
  for every `d` there is a hop whose novelty is identically 1 at local
  reset entry `5d`, so any pointwise payment lower bound in local reset
  size, quantified over ALL local hops, dies on this family. NOTHING
  WIDER IS WALLED. The former class-wide clause — that no counting or
  equidistribution argument over finitely many adaptive cosets can force
  the novelty factor above 1 — is FALSE, and the refuting counterfamily
  is recorded here as the witness: for every `D >= 2` choose `t` with
  `9t + 3 = 2^{D-1} (mod 2^D)` (9 is invertible mod `2^D`) and put
  `d = 1`, `m = 24t + 7`; the genuine anchor hop from `(m, 1)` has gap
  exactly `g = 2`, lands at depth exactly `D` with `m' = (18t + 6)/2^D`,
  and `m = 1 (mod 3)` forces `gcd(m, m') = 1` (a common divisor divides
  `2^g - 1 = 3`, by THEOREM U), so its novelty factor is
  `(2^g - 1)/gcd(m, m') = 3` at unbounded local reset entry `3D - 4`;
  at `D = 2` the tuple is `(t, m, m') = (3, 79, 15)`. One fixed source
  coset `m = 7 (mod 24)` plus one finite adaptive landing-depth coset
  per `D` forces novelty exactly 3 — any wall against the full
  finite-adaptive-congruence class needs an additional global/transport
  premise this card does not carry.

  SCOPE, LOUD. This is a LOCAL anchor-hop family. It asserts neither
  global pd nor divergence, and naive chaining is impossible: `m' < m`
  strictly, so consecutive applications strictly decrease a positive
  integer. [map: T]
status: proved
tier: 0
depends_on: [L379]
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T21:00:58Z
---

# theory/g1_tower/L597_saturated_flat_family

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L597_saturated_flat_family/_proof|_proof]]: Proof of L597: the construction's verification — integrality and
parity of every slot, the exact THEOREM U identity by
substitution, gap and landing-depth exactness, gcd saturation from
gcd(a, b) = 1, score preservation, the reset-entry identity, and
m' < m from the certificate 2^5 > 3^3.

[[theory/g1_tower/L597_saturated_flat_family/evidence/_index|evidence/]]: Aggregating entry point over the family's two drivers on the
break_ledger_rate door — the attack driver (d to 300, two
mutations fire) and the independent control (d to 400, actual
orbits replayed, score preservation, payment 1 against a
saturated prior-carry lcm) — exit 0 iff both runs end GREEN.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the exit-price
program this wall shapes]].

## Significance

The wall brick of the rank-1 door's exit question: the family exhibits, at
every source depth `d`, a genuine anchor hop whose cofactor-novelty-shaped
payment is identically one at local reset entry `5d` — so no exit-price bar
can read clearance size alone over all local hops. The wall stops there:
the statement's recorded counterfamily forces novelty 3 from one fixed
source coset plus one finite adaptive landing-depth coset per depth, so
the finite-adaptive-congruence class is NOT dead as a class, and any
global wall needs a transport premise this card does not carry. The
obstruction record leans on the narrow wall: CGN's death on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
break_ledger_rate door]] cites this family as the algebraic core of its
refutation. The construction consumes
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U (tier 1)
and the cofactor law of
[[theory/g1_tower/L428_shared_break_ledger/_index|L428]] (an open row cited
by name only, not a dependency; the one fact used, `gcd(m, m') | 2^g - 1`,
is a single substitution in THEOREM U, so no open premise enters the
proof), plus the certificate
`2^5 > 3^3`; the scope fence is part of the claim — a LOCAL family, no
global pd, no divergence, no chaining.

## How to verify

[_proof.md](_proof.md) verifies the construction property by property —
a few lines each from the displayed slots. `evidence/main.py` is the
aggregating entry point over the family's two drivers, which live with
the door's evidence
(wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/):
`saturated_flat_family.py --d-max 300` (exact integers; two planted
mutations must fire) and the independent control
`independent_flat_family_control.py --d-max 400` (replays the actual
shortcut-T orbit per `d`, verifies score preservation, recomputes the
payment as 1 against a saturated prior-carry lcm). Exit 0 iff both runs
end GREEN with zero failures.

## Current standing

Proved, tier 0 — author-recorded; the proof was walked line by line by a
non-author fresh-context pass within the authoring chain — not tier 1, the
pass is same-chain. An outside fresh-context adversarial pass, charged to
refute and reading only bytes at the pin of 2026-07-30, re-derived the
construction on a structurally disjoint route (extended Euclid plus
backward odd-run reconstruction, `d` through 500) and confirmed all five
bullets, both payment factors, the unbounded reset entry, and the strict
bank drop; it refuted the former class-wide wall clause with the
fixed-coset counterfamily the statement now records as its witness
(checked through `D = 500`; at `D = 2`, `(t, m, m') = (3, 79, 15)`). The
wall clause is narrowed accordingly; the construction bullets stand
verbatim. No report of either pass is retained in this tree, so the
standing rests on the proof and evidence named here. Tier stays 0. On
2026-10-07 the proof page gained the verification of the statement's
recorded counterfamily (gap 2, landing depth `D`, gcd 1, novelty 3 at
reset entry `3D - 4`, and the `D = 2` tuple), which it had lacked and
which neither evidence driver checks. On 2026-10-07 L428 was dropped from
`depends_on`: the proof cites it only as the name of the cofactor law and
derives the one fact it uses, `gcd(m, m') | 2^g - 1`, from THEOREM U.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the door's wall block
  points here.
- [x] Independent fresh-context adversarial pass (run at the pin above;
  the construction survived whole; the class-wide wall clause refuted by
  the recorded counterfamily and narrowed in place).
- [ ] Re-verification of the repaired statement.

**Next:**

1. Re-verification of the repaired statement; consumers read only the
   narrowed wall (clearance size alone, over all local hops) — any
   class-wide use is dead.
