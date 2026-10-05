---
name: research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling
desc: |
  The bounded-type hop ceiling: effective depth ceilings for
  bounded-data hops — finitely many EVER on a divergent orbit, in any
  pattern. The two-run collapse is minted as L610; the endpoint-bank
  window ceiling is minted as L592 §1 — this route carries the pointer,
  the four-cell boundary ownership, the corrected certified constants,
  and the counts × sizes no-go naming the per-word budget cap as the
  missing object. Posed: the churn conversion (map link 7).
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling

[[research/g1_tower/recycling_funnel_l427/routes/_index|..]]

[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/_index|evidence/]]: Evidence packs for this route's displays: the box-complete
endpoint-window falsifier sweep (exact integers against L592 §1 as
adjudicated, all mutation controls firing).

***

The two-run sharpening of this route is minted as
[[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] (displayed ceiling,
corrected calibration `9.4e13·λ_M` in place of the posed `7.5e13·ln M`).

**Status: open route (tier-0 throughout). Serves gap g2's bounded face
(L427(b)'s sparse-recurrence territory) and hardens link 4 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]]; it does NOT touch gap g1's churning face — the surviving
complement is named below.**

## The mechanism, two independent legs

Notation per [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]]
(tier 1, read live): hop type `(mu, mu', c) = (m', m, 2^g − 1)`, solution
coordinates `(a, b) = (d' + g, d)`; `m̃, m̃'` the mantissa pair divided by
`gcd(m, m')` (which divides the carry — the cofactor law,
[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|L428's
lead]]).

**Leg 1 — the per-solution ceiling (the headline).** Tijdeman's S-unit
gap theorem (quoted verbatim in de Weger, CWI Tract 65, p. 102: for
S-integers `x > y >= 3`, `x − y > y/(log y)^c` with `c` computable from
the largest prime alone) applied to the reduced hop
`2^{d'+g}·m̃' − 3^d·m̃ = (2^g − 1)/gcd`: a per-hop, fence-free,
sparse-immune depth ceiling `d <= B*(G, M)` for every hop with `g <= G`,
`m̃, m̃' <= M`. With L29(i) (values → ∞, pairwise distinct), each bounded
type's hops occupy distinct anchor values below `2^{B*}·M`, so a
divergent orbit performs only FINITELY MANY bounded-type hops EVER —
consecutive, sparse, or isolated. This deletes the "bounded data
recurring in sparse non-consecutive patterns" arm of the door's fragment
complement, no window, no pigeonhole, no consecutiveness. The named
a-side growth-control obstruction was an artifact of the two-solution
(pair-collision) route; single-solution ceilings never needed it.

**Leg 2 — the elementary co-mint (the type-ladder law).** At two hops of
ONE type, dividing the two instances of the type equation:
`2^{Δa} = (3^{b_2}mu' + c)/(3^{b_1}mu' + c)`, hence
`3^{Δb}·2^{−g} < 2^{Δa} < 3^{Δb}` strictly (upper leg: `c < 3^{Δb}·c`;
lower leg from the hop law `c <= 3^b·mu'`) — the a-side is pinned by the
type equation itself, with zero orbit input; resets between occurrences
are irrelevant by construction. With L579(i)'s LTE display and
depth-injectivity (same type + same depth = same anchor value, barred by
L29(i)): each type's occurrence depths form a base-3 tower ladder
(`b_next − b > (2/5)·3^{b − v_3(mu)}`; certificates `2^3 < 3^2`,
`3^5 < 2^8`), so cheap hops number at most
`⌈M/2⌉²·G·(log*_3 D + O(log_3 M))` up to depth `D` — a fence-free
counting law with tiny constants, independent of Leg 1's import.

## Evidence and corrections (exact integers, inlined)

- Pure-3-power types (`m = 3^σ, m' = 3^τ`) die from certified
  linear-form measures alone, by either of two displays with their
  sources kept honest: Rhin's raw Proposition
  `|u0 + u1·ln2 + u2·ln3| >= H^{−13.3}` — the shelf primary
  `library/rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf`;
  the raw form is provenance on
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s page, not its
  claim statement, and past `D ≈ 163` (certified between 55 and 300) the
  raw display exceeds what the EIM statement licenses — gives
  `D·ln3 <= ln(2^g − 1) + 13.3·ln(⌈L3·D⌉ + g + 1)`, certified to fail
  for all `55 <= D <= 3000` at `g = 1` with the monotone tail closing
  the rest; the EIM(14.3, 360, 1)-licensed display
  `D·ln3 <= τ·ln3 + ln(2^g − 1) + 13.3·ln D + ln(360/ln2)` consumes
  L328's statement as printed and kills the `g = 1` face for all
  `D >= 54` (54 and 55 certified by brackets; the monotone gap
  `ln3 − 13.3/D > 0` for `D >= 13` closes the tail). Exhaustive census
  of `3^D + 2^g − 1 = 2^k·3^τ` over `g <= 6, D <= 200` **with the
  hop-realizable gap `g = v_2(3^D − 1)`**: exactly
  `(D,g,k,τ) ∈ {(1,1,2,0), (2,3,4,0), (4,4,5,1)}` — no `g = 1` row with
  `D >= 55`. The forcing qualifier is load-bearing: unforced (free
  `g <= 6`) the same box has nine solutions, the six extras all
  violating it (e.g. `3^4 + 2^6 − 1 = 144 = 2^4·3^2`). CORRECTION
  carried: the `2^N − 1` skeleton
  DOES enter this family at `N = 1, 2, 4` (e.g. `3^4 + 2^4 − 1 =
  2^5·3`), so "the skeleton never enters" is false as a control and must
  not ride the mint's evidence.
- The ladder's displays verified on L579's grid (the 7 recurrent types;
  two-sided pinch, ladder, injectivity all green); the in-vivo census
  (4,359 types, max two distinct occurrences) is consistent with the
  published at-most-two ceiling (Bennett 2001, Thm 1.1).
- NEGATIVE, load-bearing: finite auxiliary-prime completeness
  certificates for per-type solution lists are mathematically INVALID
  whenever a type has a genuine solution — modular filters are periodic,
  and the solution's residue class survives every congruence (witness:
  type `(7,1,1)`, solution `(a,b) = (6,2)`, translations
  `(Δa, Δb) = (5760, 2160)` pass 17 auxiliary primes and both pins).
  Any bank-floor ladder must therefore rest on a NONPERIODIC ingredient
  — exactly this route's Leg 1 — never on congruence certificates alone.

## The two-run collapse (the gap-free sharpening; supersedes Leg 1's scope, keeps its audit surface)

By THEOREM U the hop's source number factors through the landing shape:
`3^d·m = 2^g·(m'·2^{d'} − 1) + 1`, so its binary expansion is EXACTLY
`[bits of m' − 1][1^{d'}][0^{g−1}][1]` — for landing bank `m' <= M'` at
most `log2 M' + 4` maximal runs, of which only TWO can be long: the
ones-run of length `d'` and the zero-run of length `g − 1`. The Mersenne
carry — the `+1`'s sign-site — is precisely what forbids a third long
run. Each long run is priced by one leg of the delivered import row
([[research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|linear_forms_import_row]]):

- **ones-run (archimedean):** the hop factor gives
  `0 < (d'+g)·ln2 − d·ln3 + ln(m̃'/m̃) = ln f < (2^g − 1)/(3^d·m)` —
  exact sign certificate `2^{d'+g}·m̃' − 3^d·m̃ > 0` identically, since
  `f = 1 + (2^g − 1)/(3^d·m) > 1` — against the row's (A.4) Matveev
  lower bound on `|Λ| = ln f` with height `H <= ln M`-scale;
- **zero-run (2-adic):** `g = v_2(3^d·m − 1)` against the row's
  (C.1)–(C.3) Bugeaud–Laurent cap (`~228.5·ln H_m·max{10, ln(d/ln H_m) +
  0.034}²`; log-d-free regime `d <= 21,300·ln m`), the `m = 3^r` face
  exact by (C.3)'s LTE, the `m̃ = m̃'` face by L328 alone.

Substituting the g-cap into the archimedean display closes a two-sided
fixpoint: **every anchor hop with both endpoint mantissas `<= M` has
`d <= D*(M) <= 2.7·10^12·H·(ln H + 36)`, `H = max(ln M, ln3)`**
(envelope spot-certified excluded at `M ∈ {3, 31, 10^6}`; at `M = 31`
the least certified-excluded depth is `2.8431·10^14`, and no uniform
`const·ln M` form exists — `D*(M)/ln M` diverges slowly with `M`) — no
gap hypothesis, no consecutiveness,
no type fixing; with L29(i), at most `⌈M/2⌉·D*(M)` bounded-bank hops
EVER, with an explicit value threshold `2^{D*(M)}·M`. Single-sided form
(source bank free): the run count depends on `m'` alone, so **every hop
landing at mantissa `<= M'` pays a source-bank floor
`ln m >= d/(C·(ln e·d)^κ) − O(ln M')`** past an explicit threshold
(`κ = 1` in the log-d-free regime — and with a larger `C` up to
`ln d ≈ 1.1·10^10`, where Matveev's own `ln(ed)` still dominates the
squared BL branch — `<= 2` as the uniform statement). The `−O(ln M')`
and the threshold are load-bearing: the un-thresholded, un-subtracted
form dies on the exact hop `3^4·1 = 81` (source bank 1, landing bank 3,
`ln m = 0`). Three quiet steps print at mint: the WLOG `ln m < d` case
split (controls `B <= 3.1·d + O(ln M')` when `m` may exceed `3^d`), the
height split `H(m̃, m̃') <= ln m + ln M' + 0.16` (the source of the
`−O(ln M')`), and the κ-crossover fact above. This is the first
explicit-constant, exponential-strength statement on the single-sided
low-return corner named open on
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]'s
complement — the qualitative frame (per-fixed-pair effective finiteness
of the 4-term `|S| = 3` S-unit hop equation) is published since Vojta
1983, and polynomial-allowance single-sided variants follow from
Bajpai–Bennett 2023 Thm 6 with constants unprinted there; any mint
cites both. It does not bound WHEN low landings occur — the recurrence
question stays open — and it is not a rate law (pairwise-Diophantine;
height-degrading, exactly as the door's no-go 1 forces). It passes the
door's near-critical staircase harness by construction: it prices low
landings, and the staircase's landings are high-bank.

Referee record (all four items discharged; exact/certified arithmetic
throughout, no floats in verdicts): (i) the two-display assembly is
hypothesis-clean at every (A.4)/(C.1)–(C.3)/L328/LTE application with
the degenerate faces routed as posed (`m̃ = m̃'` → L328, inside its
fence exactly as printed; `m = 3^r` → (C.3) LTE, exact on every
3-power-mantissa battery column; `m' = 1` → run count `<= 3`); (ii) the
certified thresholds: `48·ln3/(ln2)^4 ∈ (228.4, 228.5)`; the
log-d-free boundary lies in `(21,300, 21,320)·ln H_m`, so the printed
`21,300` is safe and tight to < 0.1%; (iii) the regime split closes on
both sides of that boundary with no gap at the boundary itself; (iv)
the run-structure and falsifier sweep: on 67,054 enumerated instances
(complete for source box `m <= 31, d <= 400` by hop-map totality, plus
the single-sided harvest and skeletons) and 152,980 in-vivo hops — the
identity, the exact expansion `[m'−1][1^{d'}][0^{g−1}][1]`, the run
count `<= log2 M' + 4`, and the two-long-runs law hold with zero
violations; the planted-third-run mutation fired 70/70, carry-sign
44/44 (dying by shape, not run count — the runs alone do not
discriminate the sign; the size displays transport to `3x−1` and
`3x+q` with q-adjusted heights, so a mint whose prose implies the runs
discriminate the sign would overclaim), ghost 44/44 by parity. The
posed next display, the self-measured box: substituting
`H = κ2·ln d + ln κ1` in both legs closes the same fixpoint — at
`(κ1, κ2) = (1, 1)`, certified: no hop with both endpoint mantissas
`<= d` has `d > 3.16·10^15` — the explicit-constant moving-threshold
form; owed referee: the H-substitution uses the full `m` in the (C.2)
leg and the reduced pair in (A.4), plus fixpoints at `(1, 2)` and
`(2^10, 1)` and the same mutation battery. Count context: the
uniform-count upgrade on
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|L580's
Evertse pass]] (ESS 2002/E–G 1988) bounds how MANY exceptional hops per
pair; this route's displays bound their SIZE — the two compose, neither
implies the other.

## The per-hop reduction (the constants sharpening; the lineage's transportable half)

The published cycle lineage's reduction technology transports per hop:
Steiner's convergent + partial-quotient floor and Simons–de Weger's
champion table with de Weger's two-dimensional lattice reduction (CWI
Tract 65 machinery, in corpus hands per the L579 source-pass lead) —
applied per THEOREM-U hop instead of per cycle. On the `m̃ = m̃'` and
`m = 3^r` faces the hop form is homogeneous
(`Λ = (d'+g)·log 2 − d·log 3 ∈ (0, 2^g/(3^d·m))`): the computed CF of
`log2 3` replaces the generic 14.3-measure and caps `d` with the
certified partial-quotient constant instead of `360·d^{13.3}`, for all
`d` below the certified range. Parity correction, load-bearing for any
parity-blind window use: the printed champion table (Simons–de Weger
§6.2, reaching `q > 10^{103139}`) tracks EVEN-INDEX champions only —
its `a_max = 104,733` is the even-index maximum; the certified
all-parity maximum over the same range is `a_{169725} = 698,813`
(6.7×), per the certified 229,484-term stream on
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
— consume the champion STEP LAW there (per-window `a_{K+1} + 2`), never
one printed `a_max`. On the general face the form is INHOMOGENEOUS with
constant `β = log(m̃'/m̃)` — de Weger's inhomogeneous lattice reduction
applies PER MANTISSA PAIR `<= M`: finitely many reductions, each
shrinking the Matveev-scale ceiling `D*(M)` to a
computed per-pair certificate. The ingredient is the archimedean CF —
nonperiodic, exactly what the periodic-filter negative above demands;
this sharpens constants of the already-posed displays, opening no new
pricing lane. Posed probe: for all odd pairs `(m̃, m̃') <= 31`, run the
inhomogeneous reduction against the standing battery; acceptance =
every battery hop obeys its reduced ceiling AND reduced ceilings beat
`D*(31)` by `>= 8` orders; mutation harness = the planted `3x+q` family
(`q = 2^r − 3^s`, including `q = 5077565` with its planted word
`(1023, 17, 10)`) must NOT be excluded (carry-sign and `q`-scaling
mutations flip the verdict).

**The periodic-stream harness (witnesses for every falsifier sweep on
this route).** m-cycles are exactly the period-m orbits of THEOREM U's
hop map, so every per-hop display here must be satisfiable on the
trivial cycle AND on the published inhabited words — the twin-lane
circuit cycles (`(k, ℓ, h) = (2, 1, −1) ↔ {−5, −7, −10}`), the `3x−1`
circuits `(1)` and `(5, 7)` with the `3x−1` 2-cycle at 17, and the
planted `3x+q` 1-cycles — and must NOT exclude them under the q-axis
mutation. These are the lineage's own inhabited poles; they ride the
mutation battery beside the creature.

## The endpoint-bank window ceiling (MINTED — cite, never re-prove)

The display this section posed is a claim of record:
[[theory/g1_tower/L592_moving_threshold_bridge_height/_index|L592]] §1 (tier read
live; candidate proof, import-conditional on the `u ≠ 1` face via
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591]]'s interface C1; the
`u = 1` face on [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
alone, import-free) is the mint. For an arbitrary anchor pair `A → B`
spanning `H` consecutive-anchor hops on a positive T-orbit — no divergence
hypothesis — with `X` the least anchor value in `(A, B]`,
`B_w = max(O, ν) = max(D_0, A_W)`, `u = m_B/m_A` reduced, and both endpoint
mantissas `<= M`:

```
u ≠ 1:  X < (14427/10000)·H·(e·B_w)^{C_M},
        C_M = C_A·log3·log2·max(log M, 0.16);
        equivalently B_w > (1/e)·(10000·X/(14427·H))^{1/C_M};
u = 1:  X < 520·H·O^{13.3}.
```

That is this section's telescope display verbatim (`O = D_0`, `ν = A_W`
exactly; `ε·ln2 = Λ_W`): L579(vi)'s exact telescope with interior
mantissas canceled, priced ONCE per window against L591(A.4) on the
unequal face — the referee record's four wording seams are absorbed by the
mint (nonvanishing = carry positivity via L381's pair ledger; one L328
application per window on the equal face; the LTE clause inert here; the
cofactor law unused). The conditionality rides inline: L592 was
adjudicated refuted-as-stated at one numerical proof-page sentence (the
`K_M` onset display; exact `M = 3` calculation) and repaired in place —
its §1 endpoint law survived that audit untouched. Any consumer of the
shape on a `3x+q` lane carries the q-scaled bracket `Λ_W < W·q/x_min`: the
creature `q = 2^27 − 3^17 = 5077565` (planted word `(1023, 17, 10)`) sits
at 98.08% of its q-honest bracket and the naive `q = 1` bracket falsely
excludes it — the floor is carry-blind, positivity carry-sign, the bracket
carry-magnitude.

**The boundary, four cells, one owner each — nothing on it is left to
mint:**

| cell | owner | display |
|---|---|---|
| `W = 1` sizes, both completions closed | [[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] | `d ≤ Psi_0(M)` universal; `d ≤ 9.4·10^13·λ_M` for `M ≤ 10^100` (the posed `7.5·10^13·ln M` is REFUTED by certificate at that mint and is not quotable); counting `(4.1)`, value threshold `(4.2)`, single-sided `κ = 1` floor `§5` |
| all-`W` sizes, interior banks free | [[theory/g1_tower/L592_moving_threshold_bridge_height/_index|L592]] §1 | the display above; hypothesis-lighter than posed here (no distinct-values needed for the display) |
| all-`W` counts | [[theory/g1_tower/L612_low_low_hop_census/_index|L612]] / [[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]] | `≤ B_W` identity-words per ordered pair, orbit-free (L613(a)); `≤ ⌈M/2⌉²·B_W` low-low pairs per span, `C_M(K)` cumulative, Banach density zero, return-gap quantiles (L612); `log B_1 = 4·18^9` |
| rate sharpness | [[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]](e) | the eulerian ceiling: no multiplicity-only input beats the `2·sqrt(N/B_1)` bank record or yields an onset |

The cells do not imply one another: the censuses' own scope blocks
disclaim heights ("counts but does not locate"), L610 is per-hop and
cannot be iterated through a window whose interiors are high-bank, and a
size display cannot count. The effective companion to
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](b) at every hop
distance therefore EXISTS and is L592 §1; this route carries the pointer,
not the pen. At `W = 1` L592 §1 is strictly dominated by L610 (an `X`-cap
bounds `d` only when the source anchor is the window minimum; L610's cap
is absolute) — consumers price `W = 1` at L610 and `W ≥ 2` at L592 §1.

**Corrected constants (certified, exact rationals; the pre-mint text of
this section overstated).** `C_A·ln3·ln2 ∈ (2.6168·10^12, 2.6169·10^12)`
— the `> 2.81·10^12` previously printed here is refuted. Every unequal
reduced pair has `max(m̃_0, m̃_W) ≥ 3`, so the minimal realizable exponent
is `C_M ≥ C_A·ln3·ln2·ln3 > 2.8749·10^12`, and the force region is
correspondingly exact: at `W = 1` the (A.4)-face ceiling excludes nothing
below `x_min ≈ 10^{2.114·10^12}` (previously printed `10^{2.06·10^12}`).
Every realizable window has `A_W ≥ 2W`, so the clause stays all-distances
in FORM and force-empty at every reachable scale; the REACHABLE force
lives on the `m̃_0 = m̃_W` diagonal (L592's display (1.5)), owned import-free
by
[[research/g1_tower/recycling_funnel_l427/routes/diagonal_return_ceiling/_index|diagonal_return_ceiling]].

**Residue this section still owns (tier-0 observations):**

1. *Per-pair height remark.* L591 (I.1) prices the reduced pair directly:
   `C_{max(m̃_0, m̃_W)}` replaces the uniform `C_M` whenever
   `max(m̃_0, m̃_W) < M` — strictly smaller exponent on split pairs, zero
   new import; an annotation candidate on L592's consumers.
2. *The counts × sizes no-go (sign-blind: a statement about ESS's output
   type, not about the map).* L613(a) bounds the NUMBER of
   identity-satisfying words per endpoint pair, never a word's BUDGET
   `max(D_0, A_W)`; so composing the census with L592 §1 yields no
   effective height cutoff — L612's HEIGHT-CUTOFF obligation stays open,
   and its missing object is exactly a per-word budget cap at fixed
   endpoints and span (at `W = 1` that cap is L610's carry cap (1.1) with
   its depth pinch (1.2), which is why `W = 1` closes absolutely; at
   `W ≥ 2` it would cap the window's interior exponent word — depths and
   gaps — which no standing row does). Composition needs that object,
   not a further derivation.
3. The falsifier record of this section (telescope identity, positivity,
   bracket, floors, ceiling, both mutations, K-dagger equal-face routing,
   creature discipline) stands as run — extended by a box-complete sweep
   (source `m_0 ≤ 31` odd, `d_0 ≤ 400`, all `W ≤ 64`; 18,651 low-low
   windows, 16,645 of the `W ≥ 2` windows with interior bank > 31; zero
   violations; carry-sign mutation 18,651/18,651; genuine twin battery
   13,911/13,911 with the `(x−1)`-anchored mirror bracket; ghost vacuous;
   creature not excluded with the naive bracket firing) — every check in
   exact integers against L592 §1 as adjudicated; the sweep pack is
   preserved under `evidence/endpoint_window_sweep/` beside this page.

Consumption fences unchanged by the fold: H2 screen H1-free, demand-side
fragment, shared credit; not an exit-price bar from clearance size, not
adaptive congruences, not per-hop L328 deficit summing (one form per
WINDOW), no pd conditioning — the fences ride the pointer exactly as they
rode the posed display.

## The bounded-arm map (navigation for L427(b)'s bounded-bank face; map grammar)

1. HELD — L379 THEOREM U + L577(D) (tiers read live): the hop identity
   and the anchor clock; everything below is stated in its coordinates.
2. HELD — L579(i),(vi) (tier 1; tier 0 from 2026-09-18T01:58:31Z through
   2026-09-18T05:42:56Z; as of 2026-09-18T00:26:09Z it read tier 1): type
   rigidity (LTE ladder) and the exact bank telescope; yields the window
   form `Λ_W` and type-recurrence sparsity on any distinct-value orbit.
3. HELD — L580(a),(b) + the Evertse pass (tier 0; as of 2026-09-18T00:26:09Z it
   read tier 1; ineffective, divergence consumed at L29(i) only): finitely
   many low–low hops and low–low pairs per fixed distance; with the
   ESS/E–G count upgrade (import landed:
   [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]], tier read
   live), at most `⌈M/2⌉²·A_0` low–low hops ever — finiteness where
   link 5 gives sizes.
4. HELD — the linear-forms import row is minted:
   [[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] (tier read
   live; the row the trichotomy and pd_pair routes gate on; posed by
   [[research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|linear_forms_import_row]]).
5. HELD (candidate-proof rung, import-conditional) — the endpoint-bank
   window ceiling is minted as
   [[theory/g1_tower/L592_moving_threshold_bridge_height/_index|L592]] §1;
   deletes "bounded bank recurring at unbounded hop distance" as a FREE
   face in FORM at all distances, in FORCE per the exact region above;
   counts for the same face are L612/L613's.
   5a. GAP, cheaper and import-free — the diagonal fragment
   ([[research/g1_tower/recycling_funnel_l427/routes/diagonal_return_ceiling/_index|diagonal_return_ceiling]]):
   equal-endpoint returns priced by L579(vi) + L328 + L29(i) alone, no
   L591 gate, polynomial force at reachable scales; strictly below 5
   in strength, strictly above it in warrant.
6. HELD (author-recorded on this route) — the two-run collapse above
   (import-gated like 4): per-hop `d <= D*(M)` caps the depth any
   single bounded-bank hop carries; composed with 5, a bounded-bank
   return's budget must spread over `>= B/D*(M)` hops — the return
   cannot be depth-concentrated.
7. GAP — the churn conversion (posed here, for the demand_rate_law
   door): the composition lemma turning "budget → ∞ along every
   `<= M`-bank return subsequence" plus per-hop depth caps into the
   door's currency without re-entering its two dead classes (this chain
   prices RETURNS, not exits; the flat family's `m' < m` decreasing
   bank is a return-side event the ceiling here does price). First
   check: state the composed statement for the wall's own family and
   find which link it stresses — if it slips through 1–6, the slippage
   IS the gap statement.

Sign-site of the path: carry positivity at every link (`Λ_W > 0`; the
S-unit nondegeneracy; the LTE site). Ghost: dies at links 2, 3, 5. The
composed warrant today is links 1–5 held (5 at candidate-proof rung,
import-conditional; tiers read live) plus 6 author-recorded on this
route; link 7 — the churn conversion — is the one remaining gap and
the posed sub-problem of record.

## Divergent-side novelty (the completed sweep's verdicts for this route)

No published text prices binary-digit runs of orbit VALUES on
non-periodic 3x+1 trajectories, by any method; the run objects in print
are parity-word runs, and Rozier–Terracol's Appendix A (Lemma A.1 —
no paradoxical window with parity vector `1^q 0^{j−q}`, proved by
elementary manipulation, their own text noting the cyclic analog
needed transcendence) is the PARITY-WORD shadow of the two-run
collapse, not the object: no digit reading of values, no depth ceiling,
no bank pricing. The per-hop two-log + Rhin shape on non-cycle windows
exists in print exactly once and conditionally (Rozier–Terracol §6,
under their stopping-time Conjecture 6.2); the 2-adic leg is absent
from the entire indexed literature. The small-coefficient census grep
is DONE: Bennett–Bugeaud–Mihăilescu (both papers) bounds POWER
exponents with the digit exponents free and touches the hop family
only at three-binary-digit sources (the unique 3-power case
`3^4 = 81 = 2^6 + 2^4 + 1` — the census row `(4,4,5,1)`); Szalay's
`2^a ± 2^b + 1 = x²` lists close the `m = m' = 1`, even-`D` slice
(already closed in-corpus); Luca's odd-prime analog is the `v_3`
mirror's lane, not this route's; Tijdeman–Wang 1988 is a COUNT bound
that composes with these size displays. Both displays stand uncovered
as statements. The citation obligation of record: Vojta 1983 —
per-fixed-pair effective finiteness of the 4-term `|S| = 3` S-unit hop
equation, via Bajpai–Bennett 2023's own attribution — frames the
family qualitatively, so novelty language is "explicit-constant,
box-uniform, orbit-assembled, exponential-floor", never bare
first-ness.

## Bridge requirements and referee items

1. The linear-forms import row (shared with
   [[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the
   trichotomy route]]): Matveev (verbatim with constants, arXiv
   1707.07229 §2, carded at
   [[../library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Ddamulira–Luca–Rakotomalala (2017), Theorem 2]],
   checked against the carrier only; Matveev's card is claims checked,
   printed page 1219) and/or Tijdeman via de Weger; Yu
   (2-adic side) if the demand-mirror form is wanted.
2. Referee the one-line application against THEOREM U conventions — the
   gcd-reduction and smoothness bookkeeping are the only leak points
   (the reduced pair must be P-smooth for `P = max(3, largest prime <=
   M)`; the carry divisor makes it so).
3. Transcriptions in hand (sources fetched, named substitutes recorded
   on [[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|L579's
   source-pass lead]]): Tijdeman 1973 (S2 p.102), Bennett 2001 Thm
   1.1/1.3 (author PDF pp.1–6), Stroeker–Tijdeman 1982 (`c_0(3,2) = 13`),
   Scott–Styer 2011 (coefficient equation, `<= 2` off an explicit
   `8·10^14` box), Ellison 1971, de Weger's Theorems 5.1/5.5/6.1–6.2
   (finished censuses for toy-grade certificates).

## Lens

Completion pair: the b-side `3^{min b}` demand is the deep Z_3 side; the
a-side is the archimedean financing side, pinned by the type equation.
The `+1` enters at the carry `c = 2^g − 1` — the subtracted term whose
two same-type instances cancel in the rigidity ratio, and L579(i)'s LTE
site. Ghost input: the exact integer hop identity per occurrence (the
ghost has no hop arithmetic at all). Fragment class: no H1/H2 quantifier
anywhere (same standing as L579); the counting law's bound GROWS with
depth — no vacuity against the kernel fact. Surviving complement, named
exactly: hop data unbounded in liminf — the churning `g ≡ 1` face with
consecutively-coprime, height-diverging mantissas — where every published
statement's fixed-parameter uniformity fails and the correlated-chain
question (types selected by the carry recursion) is the provably-new
mathematics. That face is gap g1's, not this route's.

## The effective slice dichotomy (EGST Theorems 2/3; candidate, unprobed)

The route's effective-ceiling residue now has a printed-precedent
candidate. From the fetched EGST primary (Invent. Math. 92 (1988),
Theorems [[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2|2]]
and [[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_3|3]],
pp. 463 and 475 — locator caution: both statements are on p. 463, and
p. 475 carries Theorem 3's proof; hash on
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check]]):
fixing an odd pair `(m, m′)` and depth offset `d′`, THEOREM U's
four-term identity reads as the two-unknown S-unit equation
`m·x + (1 − m′·2^{d′})·y = 1`, `x = 3^d, y = 2^g`, over the FIXED set
`S = {∞, 2, 3}` — so EGST's constants are absolute here, and Theorem 3
as printed yields the candidate dichotomy: per slice, EITHER at most
four hops ever, OR every hop's `(d, g)` under one absolute effective
ceiling — effectivity exactly where the Evertse-1984 finiteness import
is ineffective by lineage, with the trade (worse count + exceptional
classes + explicit heights) being EGST's own printed
Theorem-1-vs-Theorems-2/3 split. HONESTY FLAGS: no H1 and no TENDING
content — this registers on the demand side (L428/L427(b)) only; and
the S-equivalence normalization must be unwound explicitly on this
instance before any use (the named first probe; unprobed at filing).
Card standing: both theorems are carded (claims checked on the page
images; proofs not verified), and two caveats travel with the link — the
heights in Theorems 2–3 are the multiplicative `h` of display (5), so
the ceiling bounds `3^d` and `2^g` themselves, and `s` counts every
place of S including ∞, as the route's `s = 3` does.
