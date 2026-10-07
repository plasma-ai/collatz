---
name: research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger
desc: |
  Pin-deficit ledger route on gap g1: the seed-free 3-adic mantissa
  pin composed with the exact drift identity certifies per-word
  seed floors; telescoped, the floor is par minus the deficit, and
  the deficit dictionary compresses the horn's gap-1 face to one
  scalar sequence's growth. The lift recurrence is solved in closed
  form; the deficit dichotomy plus chain-lift pruning reduce the
  open sub-problem to the single-branch exit problem (deficit
  rigidity in steering-capacity form). Lead language.
tags: []
sources: []
status: open
created: 2026-07-30T15:35:00Z
updated: 2026-10-07T20:37:44Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/evidence/_index|evidence/]]: The exact-arithmetic pack behind the route: the independent
cone-certificate dynamic program (uniform floors, par-deflation
checks, both mutations firing), the two bounded adaptive deficit
hunts with their JSON records, the exact cocycle form of the open
obstruction, the increment-law and chain-lift probes with their
records, the exact borrowing witness, and the 31.4M-state
window-tree starvation exhaust.

[[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/obstruction_form|obstruction_form]]: The exact shrinking-target formulation of adaptive pin deficits and the
deterministic rigidity obligation left open by bounded searches.

***

**Status: open. Tier 0, author-recorded throughout; nothing here bounds a
divergent orbit. This is a route in the sense of `docs/anatomy.md` — a
posed attack on gap g1 of the map of record
([[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|clearance_rate_path]],
link 5), constructive counterpart of the demand law's named missing
resource. H2-OVERLAP FLAG, loud: the pin ledger reads any word — it
consumes neither the TENDING quantifier nor pd structure; as a bare
instrument it registers on the shared-ledger side
([[theory/g1_tower/L428_shared_break_ledger/_index|L428]]), and any
L527-specific consumer must compose it with the terrain fence and check
the weakened-hypothesis break.**

Vocabulary: the pd-block chain dictionary
([[research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary/_index|undercut_clearance_dictionary]],
tier 0; the dictionary carries a verifier-filed, ungraded
refuted-as-stated record in which clauses (i)–(v) survived), L601's
cylinder machinery (`2^N x_N = 3^{O_N} n + C_N`, `ν(w) = lim R_N`),
THEOREM U and the run law on
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1).

## The chain

1. **HELD —
   [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1, read
   live).** THEOREM U's per-hop identity and the run law: the hop
   arithmetic behind the pin and the drift; the parity word is a complete
   coordinate on Z₂ (L30(ii), tier 1), so a schedule of block depths and
   gaps IS a word and every word is realized by a unique 2-adic seed.

2. **HELD — L601's cylinder identity and the tape-infinitude form
   ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], tier 0,
   read live; door lens on
   [[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]).**
   The horn is equivalent to TIF*: every DIV*∧H1 word has
   non-terminating 2-adic seed — the seed is the one non-positional
   input, so a construction against the horn lives at word level first
   and pays in seed.

3. **CANDIDATE LEMMA (this route's first new link; machine face green,
   owes a one-page adversarial walk).** **The 3-adic mantissa pin.** At
   any run anchor N = r_u of any positive orbit, with
   `x_N + 1 = 2^{d_u} m_u`: from the cylinder identity,

   ```
   2^{N + d_u}·m_u = 3^{O_N}·n + C_N + 2^N
   ⟹  m_u ≡ (C_N + 2^N)·2^{−(N + d_u)}   (mod 3^{O_N}),
   ```

   seed-free: the mantissa's residue at the full odd-mass modulus is a
   word functional. Per-hop specialization (THEOREM U mod 3^d):
   `m_{u+1} ≡ (2^g − 1)·2^{−(g + d_{u+1})} (mod 3^{d_u})`. An integer
   rider's mantissa is a positive member of its pin class, so
   `m_u ≥ minrep(class)`; composing with the exact drift identity
   `log2 m_u = H_0 + Σ_{i<u}(L3·d_i − d_{i+1} − g_i) + Σκ` gives
   certified per-schedule seed floors, one modular inverse per hop.
   Verified exactly at every anchor of realized orbits 27, 703, 26623
   (60+ anchors) and on realized scheduled lifts; the carry-sign and
   dropped-`2^N` mutation controls fire everywhere. The `+1` site is
   explicit: the accumulated positive carry `C_N` (per-hop `2^g − 1`)
   sits in the pin's numerator — erase it and the pin degenerates to the
   bare 2-power class, losing the word-adaptivity that makes each hop's
   class fresh. Sign posture, recorded loud: the pin transports verbatim
   to 3x−1 — it is carry-MAGNITUDE-consuming, not sign-consuming; lawful
   for divergence-side certificates (judged on the ghost, which lacks
   the class entirely), never alone a sign-consuming mechanism.

4. **CANDIDATE (the deficit dictionary; the route's center).** The
   telescoped pin floor collapses by exact identity to

   ```
   H_0 floor(u) = (letters consumed) − d_0 − δ_u − O(1),
   δ_3(u) := L3·O_N − log2(pin_u),   δ_2(ℓ) := ℓ − bitlen(R_ℓ),
   δ_3 = δ_2 + O(1) along every word,
   ```

   i.e. the telescoped certificate IS the 2-adic coset-minimum floor
   (L596 vocabulary; the exact residual named on
   [[research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|sustainable_class_residue_floor]])
   reached independently through the mantissa's 3-adic coordinate — an
   honest deflation, stated first. What survives as new: the deficit is
   ONE scalar sequence carrying the whole integer-vs-designed
   distinction. Designed gap-1 schedule words run `δ ≈ 0–4` bits
   indefinitely (measured to `3^2364` moduli across four families,
   including schedules no filed wall touches); genuine integers run
   full-par deficits `δ ≈ ℓ − log2 n`. **The horn in deficit form
   (restatement of TIF* on this class, never a new reduction): a gap-1
   DIV*∧H1 word admits an integer seed iff its own pin deficit grows at
   full par along its entire tail.** Adaptive falsification hunts
   (evidence: two bounded beam searches totaling 901,632 exact
   transitions, eleven and thirteen complete beam levels with partial
   twelfth and fourteenth levels; thresholds pre-registered at 32 bits
   over 8 consecutive anchors with odd-mass ≥ 500) found no enemy — maximum
   isolated deficit 19 bits — so the 0–4-bit reading is NOT uniform over
   designed schedules, and no eight-hit run was found; a beam survival
   is computational evidence only, never a tail bound.

5. **CANDIDATE LEMMA CLUSTER (the increment law and the borrowing
   dichotomy — the gap's asked-for first object, delivered; machine
   faces green, owes a one-page adversarial walk of the five short
   proofs).** The setting is the cocycle display (full derivation at
   [[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/obstruction_form|obstruction_form.md]]):
   at a fixed prefix with `M = 3^O` and `q = (C_N + 2^N)·2^{−N} mod M`,
   the next-block pins are `p_d = q·2^{−d} mod M`, and after the block
   both modulus and target lift by `O⁺ = O + d`,
   `C⁺ = 3^d C + 2^N(3^d − 2^d)`. What the lift recurrence actually is,
   in closed form (derived twice independently, in two coordinate
   systems that agree exactly; `evidence/util/probe_increment_law.py`,
   389 random general-gap transitions + all 83 realized-orbit blocks of
   27/703/26623 + a 46-block ramp to a 2,012-bit modulus, carry-sign
   and dropped-`2^N` mutations firing everywhere):

   ```
   q⁺ ≡ 3^d·2^{−(d+g)}·q + (1 − 2^{−g})     (mod 3^{O+d})
      ≡ (3^d·q + 2^d)·2^{−(d+1)}  at g = 1  —  THEOREM U at address level:
   ```

   the map `(q, O) → (q⁺, O + d)` is an AFFINE skew product over the
   schedule with universal additive constant; no fresh arithmetic
   enters the address recursion, and all non-algebraic content sits in
   the canonical representative's size (the deficit) and 2-adic digits.
   Structure delivered with it, each exactly checked: the **one-stream
   law** (a window's pins are nested truncations of ONE 2-adic stream
   `−q⁺·3^{−(O+d)}`, so the designer's per-block steering capacity is
   `≤ log₂|window|` bits and correlated — never `|window|` independent
   samples); the **deficit dichotomy** (any reset caps the next deficit
   at the fresh ceiling `d' + 1`; above it the pin is an exact integer
   quotient and the deficit splits; super-ceiling entry forces the
   `−3^{−d}` coset family — L596's minus-side classes at conductors
   moving with the schedule, the wall resource in coset vocabulary —
   and accumulated deficit is UNBANKABLE: one reset destroys the
   stock); the **borrowing theorem** (within a super-ceiling run the
   pins are the literal mantissa orbit of the integer
   `x_a = 2^{d_a}·p_a − 1`, the word's depths forced letter-for-letter
   to that orbit's valuations, the deficit growing at exactly par rate;
   hence any `c·par` deficit tail with `c > 2/3` is realized by a
   single positive integer — TIF* economics restated with an explicit
   threshold, never a new reduction); and the **chain-lift pruning**
   (`evidence/util/probe_chain_lift.py`, elementary proof + 41,309
   chain pairs exhausted: same-window threshold hits at separation
   below threshold are exact 2-power multiples forming one geometric
   chain, and under the gap-1 lift every SHALLOW chain member's next
   address lands in the top half of the lifted modulus — deficit `≤ 1`
   — so only the deepest member can continue the super-ceiling
   sector). Enemy-side control, staked on witnesses: finite borrowing
   runs are constructible by 2-adic aiming wherever the prefix supply
   is not window-starved (exact exhibit in
   `evidence/assets/borrowing_witness.json`: prefix depths
   `(1, 4, 6, 3, 5)`, pin `424630669 ≡ 2445 (mod 2^{12})`, run
   `(3, 4, 5)` with deficits `2 → 6 → 13`, borrowed integer
   `3397045351` realizing the run at `g = 1`, forced crash verified) —
   while the pure H1-window tree is starved: the exhaustive window
   tree through 31,394,102 states
   (`evidence/assets/starvation_level12.json`) contains exactly ONE
   inheritance entry, at-ceiling, dying immediately — the window's
   forced depth growth is itself the starvation mechanism.

6. **GAP (the posed sub-problem, restated at its post-dichotomy
   position; owner: this program). The single-branch exit problem —
   deficit rigidity in steering-capacity form.** By link 5 the
   shrinking-target problem splits: everything above the fresh ceiling
   is exact integer Syracuse (all-points, word-rigid — no measure
   content), everything below is bounded by the current depth and
   unbankable, and the high-deficit sector is ONE surviving branch per
   window (chain-lift pruning). What remains open is exactly:
   **derive a uniform contraction/exit estimate for the one surviving
   high-deficit branch of the affine address cocycle — equivalently,
   the steering-capacity statement: for every state reachable by a
   gap-1 H1-window prefix and every `j ≥ 1`, the number of `j`-block
   window continuations whose canonical pin rep lies in any fixed
   residue class mod `2^Λ` is at most
   `K·max(1, Π_u |window(d_u)|/2^Λ)` — or refute it by a witness word
   steering its own stream into `Λ` prescribed digits at
   capacity-beating cost (the aiming template of link 5's enemy
   control; any such witness is machine-checkable against the filed
   probes).** Proved on any positive-density hop class, super-ceiling
   blocks have density zero on every designed H1 word, deficit growth
   is `o(par)`, and link 4's dictionary excludes integer seeds on the
   gap-1 DIV*∧H1 face — the arithmetic-injection fragment gap g1
   names. An unconditional borrowing-length bound at ALL deficits is
   the horn itself (link 5's borrowing theorem shows why nothing
   cheaper closes it); the conditional structure is the true shape.
   The AGGREGATE form of the same input — a θ-weighted recurrent-exit
   law, strictly weaker than uniform rigidity — is posed on
   [[research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/_index|deficit_weighted_census]]
   (one gap, two sufficient conditions; the routes cross-consume).
   Blind search past the executed 901,632 transitions retains its
   recorded low value; the structure above, not search, is the
   frontier.

7. **GAP COMPANION (sub-target b; same owner). The √(log2 3) shell.**
   The pin's local germ — the single-hop floor
   `m' ≥ minrep((2^g − 1)·2^{−(g+d')} mod 3^d)`, reading only
   `(d, g, d')`, irreducible to `R_ℓ` — is a bank-LEVEL floor in the
   rank-1 door's one open cost column. Exact jurisdiction: it binds
   while `H ≲ L3·d`; for geometric schedules the boundary is
   `ρ = √(log2 3) ≈ 1.2589` (from `(L3 − ρ)ρ/(ρ − 1) = L3 ⟺ ρ² = L3`),
   and inside jurisdiction the J-rate floor rises from `c/5 ≈ 0.049`
   (`c = 5 − 3·L3`) to `(5 − 3√L3)/5 ≈ 0.2446` per unit depth — a factor-5 raise, as a shape
   constraint (the J-account stays auto-funded; the closed column is
   respected). Independent exhaustive certificate (evidence:
   `probe_cone.py`, a from-scratch dynamic program): every path of the
   near-critical cone from `d_0 = 10`, width `d/6`, ten levels — 52,407
   transitions — carries a uniform seed floor growing 14 → 300 bits,
   strictly increasing and geometrically shaped, with all thirty
   par-deflation spot checks in `[−8, 0]` and both pin mutations firing.
   **Posed: an unconditional single-hop minrep lower bound on any
   positive-density subset of the near-critical cone** — it would
   convert the cone certificates into a theorem-grade stretch law
   (stretch ≤ `log_ρ(H_0)`, double-exponentially below the
   bounded-recycling allowance), and it is the missing
   positive-density occupation input any consumer of the cone
   certificates owes.

8. **HELD — the terrain the route poses against (the gap-1 phase
   diagram; exact certificates in the evidence pack).** One parameter,
   the growth ratio `ρ ~ D_{u+1}/D_u`, with the per-hop drift identity
   `ΔH = L3·D − D' − 1 + κ` at `g = 1`: `ρ > 5/3` — pd terrain does not
   exist over Z₂ (anchor scores strictly increase; for integers,
   positivity alone forces attained records: the pd record structure is
   archimedean data, available to no word); `ρ ∈ [L3, 5/3]` — killed
   by the telescope + `m ≥ 1` +
   [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0): the
   bank falls, so each rigid word carries a per-word non-integrality
   certificate chain (the saturated word at 14 hops forces
   `m_0 ≥ 2^864`); `ρ < L3` — the corridor: banks rise above every
   floor, `g ≡ 1` makes consecutive banks coprime, every filed wall is
   dodged by construction, and only the pin certificates of link 3 touch
   it (the corridor word through 13 hops forces `m_0 ≥ 2^3438`). Every
   kill in the diagram is positivity/integrality-side, never
   congruential — consistent with the closure recorded on
   [[research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/_index|finite_modulus_closure_wall]]
   (the pin consumes exactly two of that wall's reopening inputs, (β)
   integrality of the accumulated carry and (γ) archimedean magnitude,
   with moduli growing along the orbit — not a finite-modulus argument).

## What landing would give

A deficit-rigidity statement on any positive-density hop class is an
arithmetic-injection-form fragment for gap g1 in the demand law's own
missing-resource address (the pd-history-conditional repulsion object
named on the rank-1 door and on
[[research/spine_potential/g1_tower_kill_l527/leads/j_coset_clock_wall/_index|j_coset_clock_wall]]
— the same object in the coset vocabulary); refuted instead, the enemy
family is the sharpest witness the door's obstruction record would
gain. The √L3-shell sub-target alone converts existing finite
certificates into a stretch law strictly stronger than the
bounded-recycling allowance on its cone.

## Fences and posture

Tier honesty (lead language; tiers read live from `wiki/lemmas.md` at
every use). The J-currency and its 2-adic dual are CLOSED cost columns —
this route never prices J or forced-digit count; it prices the seed. The
three-walls theorem is respected: the telescoped law reads the entire
prefix and concludes a per-orbit seed floor (the admitted ineffective
shape); the single-hop law is a bank-level floor pricing demanded hop
types, tautologically true on realized hops — its composition is only
through the drift identity. Prior art: the t = 1 mechanism is Rozier's
inverse-powers-of-2 seed floor
([[../library/rozier_2017_lower_bound_hypothesis/lemma_6_1|Lemma 6.1]],
carded with claims checked, proof not verified); the fixed-t
generalization (with its
exponential degeneration) is
[[research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|sustainable_class_residue_floor]]'s;
this route re-aggregates the same mechanism against the late window's
drift instead of the prefix's sizes, which is what turns a provably
vacuous floor into par-sized certificates on the H1-cheap class; whether
the printed literature contains the late-window aggregation is not yet
checked and rides any mint pass as an obligation.

## Assessment

A route of lower promise than the tape-currency lanes: the coset/S-unit
closure relocated the surviving demand load to the integrality address,
and this route's currency is clearance-side. Its assets are the
seed-free 3-adic mantissa pin (link 3), the corridor word bound
(`m_0 ≥ 2^3438` at 13 hops, link 8's corridor), and the deficit
dictionary `δ_3 = δ_2 + O(1)` (link 4). The two posed sub-problems
(deficit rigidity in its single-branch exit form, link 6; the
√(log2 3)-shell occupation law, link 7) are separable attacks in their
own right. Consumption condition: compositions with the door's
demand law price in clearance currency only — no positional or
finite-window instrument may consume this route (L600's obstruction
corollary).

**The single-hop √L3 pin.** The single-hop floor
`m' ≥ minrep((2^g − 1)·2^{−(g+d')} mod 3^d)` with its `ρ = √(log2 3)`
shell boundary (link 7) stands as an instrument-shelf entry; its
consumption follows the condition above.

**The sharpened ladder.** The closed-form lift recurrence (the affine
increment law — THEOREM U at address level), the deficit dichotomy
(super-ceiling deficit is exact integer borrowing, unbankable), and the
chain-lift pruning stand as filed at their stated rungs. The route's
open sub-problem is now exactly the single-branch exit problem in
steering-capacity form — a uniform contraction/exit estimate for the one
surviving high-deficit branch per window, or an aiming-witness
refutation.
