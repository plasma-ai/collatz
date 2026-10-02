---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap
desc: |
  Closed (resolved): the even bank is ledger-decided. Its total is capped
  by a pure (d,g) quantity in the slope excess R of reset-toll clause (f),
  and divergence is EQUIVALENT to sum 2^{-R_j} = infinity -- the word
  decides the bank both ways. Linear slope excess gives a bounded bank on
  the face-freeze fence-witness stream and, given FLOOR, on every
  divergent orbit. Injection 2 is closed at the ledger level; the
  surviving corner, L393's kill(FD) cell, moved to floor_forced_word_law.
tags: []
sources: []
research_state: closed
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-29T21:08:55Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence/_index|evidence/]]: Machine evidence for the even-bank ledger cap (word-decided form):
the exact anchor factorization, the rational cap, the fence-witness
stream's whole-series bound below 31, L379's f-bracket against the
reset-toll floor term, clause (f)'s cone with the bank retained,
the stage-doubled convergence refutation, the adaptive-greedy band
certificate, the word-decided dichotomy's finite skeleton, and the
constant-1 tightness family. Exact int/Fraction; 8 legs, 8 firing
mutations, exit 0 = green.

***

**Status: closed (resolved)** (what other work consumes from this page is its
fence clauses, which the witness repair below does not change; the closure
composes with the reset route's obstruction (iv) brick and does not touch
it, and the kill(FD) identification cross-checks
against L393(a)'s cell vocabulary as filed. It is the first consumer of
the reset-toll ceiling's reopening item 2; its surviving corner is
CARRY-face terrain — L393's kill(FD) cell — so it serves as a fence,
not as a route). Where it points: the even-bank term of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|reset-toll
ceiling]] — its **Reopening condition** item 2, the "lower bound on the even-bank
product `P` beyond `P > 1`" that the ceiling names as the only Archimedean
injection the `(d,g)` ledger cannot see. What it rests on:
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](C), (D); **L379's
two-sided f-bracket, carried verbatim in
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s own row (tier 1)**;
FLOOR ([[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], imported on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]])
for the FLOOR status section;
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a) for
the periodic-word closure; and, as filed kin cited rather than consumed,
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi) of the
factorization (a) and
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)
(tier 1) of the dichotomy mechanism. What would upgrade it: nothing at the
ledger level — FLOOR
([[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], imported
on [[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]])
already makes the even-factor bank bounded on every divergent positive
orbit, the permanent kill of the injection that `kill(FD)` of
[[theory/g2_divergence/L393_exact_factorization/_index|L393]](a) would
have given (see **The surviving corner**); the live residue is the
moved convergent-series corner, whose kill belongs to the mantissa and
seed layer filed on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]].

**Tier honesty, stated first.** Every clause here is author-recorded (tier 0)
and composes on L577, L579, L379 and L325 (all tier 1), cited never
re-proved. Nothing on this page claims a verification tier. The page's
content is filed formulas composed in a few lines; its value is the closure
and the identification, not the algebra.

## The frame

Anchor coordinates are L577's, carried verbatim: an anchor `r` has
`x_r + 1 = 2^d m` (`d ≥ 1`, `m` odd), `d` odd steps to the even exit `e = r + d`,
`A = x_e + 1 = 3^d m`, gap `g = v_2(A − 1) ≥ 1`, next anchor `r' = e + g`, honest
hop `2^{d'+g}m' = A + (2^g − 1) =: B` (L577(D)). The block's even-bank factor is
`1 + u`, `u = (2^g − 1)/A`, and `P_j = Π_{i<j}(1 + u_i)` over consecutive
anchors. Write `D_j = Σ_{i<j} d_i`, `E_j = Σ_{i<j} g_i`, and
`R_j = (log_2 3 − 1)D_j − E_j` — the **segment slope excess** of the reset-toll
ceiling's clause (f), a function of the `(d, g)` word alone. Note
`2^{−R_j} = 2^{D_j+E_j}/3^{D_j}` is exactly rational: every display below is
decidable in integer arithmetic.

## (a) The anchor factorization — L579(vi) in `x_r+1` coordinates

```
x_{r_j} + 1 = (x_{r_0} + 1) · 3^{D_j}/2^{D_j+E_j} · P_j = (x_{r_0} + 1)·2^{R_j}·P_j
```

**exactly.** This is not new content: substituting `x_{r_n}+1 = 2^{d_n}m_n` turns
it into L579(vi)'s display `log_2 m_N − log_2 m_0 = Σ(L3·d_n − d_{n+1} − g_n) +
Σ ε_n` verbatim. Recorded here only because (b) and (e) need it in this
coordinate.

## (b) The cap

With L379's filed upper f-bracket `u_j < 1/x_{r_{j+1}}` (tier 1; L579(vi)
carries it into the telescope's error term), (a) gives

> `Σ_{j≥0} u_j ≤ (2/(x_{r_0}+1)) · Σ_{j≥1} 2^{−R_j}`, hence
> `log_2 P_∞ ≤ (2/(ln 2 · (x_{r_0}+1))) · Σ_{j≥1} 2^{−R_j}`.

Proof: `Σ u_j < Σ_{j≥1} 1/x_{r_j}`, and by (a)
`1/x_{r_j} = 2^{−R_j}/((x_{r_0}+1)P_j) · (x_{r_j}+1)/x_{r_j}`, with `P_j > 1` and
`(x+1)/x ≤ 2`. The constant `2` is what the proof gives. **The sharper
constant `1` is tight and unproved**: after the first block of the orbits
`(4^k − 1)/3` (depth 1, gap `2k − 1`) the constant-1 ratio equals
`1 − 2^{−(2k−1)}` exactly (machine check), so no constant below 1 can hold,
and 1 itself would need a lower bound on `P_j` absorbing `(x+1)/x` —
unavailable at the first block.

**The reading, and the reason this lead exists.** The right-hand side is a pure
`(d,g)`-ledger quantity, the seed entering only through the single normalization
`x_{r_0}+1`. So the even bank's *size* is ledger-bounded. The ceiling's
Reopening condition item 2 was posed on the premise that the bank is the only
Archimedean term in the instrument and the only one the `(d,g)` ledger cannot
see; the cap falsifies the load-bearing half of that premise, and (e) below
replaces it with an equivalence.

## (c) The fence-witness stream is inside the convergent regime

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]'s
fence rests on the stream `g_j = 1` throughout, `d_j = 2` except `d_j = 1` at
`j = 2^t`. There `D_j = 2j − #{t : 2^t < j}` and `E_j = j`, so

```
R_j = (2 log_2 3 − 3)·j − (log_2 3 − 1)·#{t : 2^t < j} = (2 log_2 3 − 3)·j − O(log j),
```

and `2 log_2 3 − 3 > 0` with certificates `3^12 > 2^19` and `3^17 < 2^27`
(`19/12 < log_2 3 < 27/17`, so the coefficient lies in `(1/6, 3/17)`). The slope
excess grows **linearly**, and the whole infinite series is certified in exact
integers: `Σ_{j≥1} 2^{−R_j} < 31` (head `Σ_{j≤12000} = 30.97763…` as one
integer comparison at common denominator `3^{2J}`; tail by the closed form
`Σ_{j≥M} j x^j = x^M(M/(1−x)+x/(1−x)^2)` at `x = 8/9` under the per-j majorant
`(3/2)^{κ_j} ≤ (3/2)j`). By (b) **any positive orbit realizing this word has
`log_2 P_∞ < 31/ln 2 < 45`: the even bank is bounded.**

**Scope, stated loud, exactly as the route scopes its own fence.** The witness
stream is a grammar object: it carries no mantissa and satisfies no THEOREM U hop
constraint. (c) is therefore a conditional statement about any orbit realizing the
word. It fences injection 2 and says nothing directly about orbits.

## (d) The restrictive-sign consumer already exists — and still does not bite

The reset-toll ceiling's clause (f) retains the exact `(x+1)` transfer
`2^{τ+a}M = A·3^O·P_{e,k}`; cubing and applying the cone `3a ≤ 2τ + Q_r` gives

```
A^3 · 3^{3O} · P_{e,k}^3 ≤ 2^{5τ+Q_r} · M^3,
```

with the bank on the **left**, where a lower bound is restrictive — equivalently
`5E + cO ≥ 3log_2(A/M) − Q_r + 3log_2 P` with `c = 5 − 3log_2 3 > 0`. Clause (f)
with `P > 1` dropped is its weaker form; retaining the bank is strictly stronger.
So the injection's missing consumer was never missing. By (b)–(c), however, the
bank contributes `O(1)` on the **linearly-runaway fence stream** against
companions growing linearly in `τ`, so the retained form gains nothing there.
No `O(1)` bank statement is made on the whole runaway face: the residual
near-critical logarithmic corner below has an unbounded bank.

## (e) The bank dichotomy is word-decided (both directions)

> On every positive shortcut-`T` orbit past its first anchor:
> `P_∞ = ∞  ⟺  Σ_j 2^{−R_j} = ∞  ⟺  Σ_j 1/x_{r_j} = ∞`
> `(⟺ Σ_j 2^{g_j}/A_j = ∞`, the per-block carry mass).

*Proof.* (⟸, series to bank) If `Σ2^{−R_j} = ∞` and the bank were bounded by
`C`, (a) gives `1/(x_{r_j}+1) ≥ 2^{−R_j}/((x_{r_0}+1)C)`, so
`Σ 1/(x_{r_j}+1) = ∞`; the bracket's lower half gives
`u_j ≥ 1/(2x_{r_{j+1}}+1) > 1/(3(x_{r_{j+1}}+1))`, so `Σu_j = ∞`; and
`P_N ≥ 1 + Σ_{j<N} u_j → ∞` — contradiction. (⟹, bank to series) If
`P_∞ = ∞` then `Σu_j = ∞` (`ln(1+u) ≤ u`); the bracket's upper half gives
`u_j < 1/x_{r_{j+1}} ≤ 2/(x_{r_{j+1}}+1)`, so `Σ 1/(x_{r_j}+1) = ∞`; and (a)
with `P_j ≥ 1` gives `2^{−R_j} ≥ (x_{r_0}+1)/(x_{r_j}+1)`, so
`Σ2^{−R_j} = ∞`. ∎

**Mechanism disposition: CITE, NOT DERIVE.** The corpus already carries this
dichotomy mechanism at **tier 1** for the odd-step product on the odd-point
clock, on orbits with pairwise distinct odd points:
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)'s
five-way equivalence (`Σ1/x_j < ∞ ⟺ P_∞ < ∞ ⟺ y_∞ < ∞ ⟺ Σ1/R_p < ∞ ⟺
ΣV_j/2^j < ∞`, with `Σ1/R_p = Σ2^{e_p}/3^p` a pure Syracuse-word series), and
[[theory/g2_divergence/L393_exact_factorization/_index|L393]]'s
`leads/short_b_derivation` records the qualitative `(x+1)`-clock dual on the
tame side. What is new here is only the transport: the **even bank** in
**anchor coordinates**, with `R_j` the reset-toll instrument's own slope
excess — the coordinates in which injection 2 was posed. The two banks
(even-step and odd-step products) are simultaneously bounded or unbounded: anchor
and all-odd reciprocal sums are equivalent within factor 3, since a run's
values grow geometrically (`x_{r+s} ≥ (3/2)^s x_r`, so
`Σ_{odd} 1/x ≤ 3 Σ_{anchors} 1/x_r`).

**What (e) establishes.** Injection 2 is closed by an **equivalence**, not merely a
cap: the bank's finiteness on any orbit is decided by the `(d,g)` word alone,
in both directions, while its size is ledger-bounded by (b) only up to the seed
normalization `x_{r_0} + 1`; so the bank cannot carry non-ledger content either
way beyond that normalization.
A "lower bound on `P` beyond `P > 1`" strong enough to matter would be a
ledger statement about `Σ2^{−R_j}` — and the corner word below shows the
ledger cannot decide the remaining question either.

## The surviving corner — and its name in the corpus

### FLOOR status: the old corner is orbit-dead and the corner moves

The imported reciprocal-sum theorem on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]]
injects exactly the non-ledger content this page's fences leave open.  On
every divergent positive shortcut orbit it gives a convergent all-odd
reciprocal sum, hence a convergent anchor subseries.  The upper half of
L379's factor bracket then makes `sum u_j` finite, so `P_inf < infinity`;
the exact factorization in (a) gives
`sum_j 2^{-R_j} < infinity`; and
`u_j <= 2^{g_j}/A_j <= 2u_j` gives convergent per-block carry mass.  The
odd-clock transports are L325(c)'s filed five-way equivalence, cited rather
than re-derived.  This composition is author-recorded and carries no tier of
its own; its full proof and runnable exact checks are on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]].

This is the unconditional form of the first consequence bullet below: the
corner section already records that if `kill(FD)` lands, injection 2 dies
permanently — on every divergent orbit NT would force `Σ1/x_j < ∞`, hence a
bounded bank on the whole CARRY face. FLOOR supplies `Σ1/x_j < ∞` with no NT
hypothesis and no `kill(FD)` dependency, so that consequence holds
unconditionally. Nothing else in the section below changes.

Consequently the former corner
`NT AND H2 AND sum_j 2^{-R_j} = infinity` is orbit-unrealizable by a
divergent positive orbit.  The ledger-level obstruction remains valid: it
proved that the word data alone cannot exclude that grammar, not that an
orbit realizes it.  The live FLOOR-compatible corner is instead
`NT AND H2 AND sum_j 2^{-R_j} < infinity`.  Its ledger-satisfiability is not
new — the constant word `d_j ≡ 2, g_j ≡ 1` (series `sum_{j≥1}(8/9)^j = 8`
exactly) and this page's own clause (c) fence-witness stream already witness
the conjunction on this alphabet.  What is new is a **near-critical** member:
the greedy word on the same alphabet `{(2,1),(1,1)}` — this page's
adaptive-band technique with the target changed — eventually tracking
`2 log_2(j+2)` within one (the unit band holds for all `j ≥ 66`, not from
`j = 0`: run from `j = 0` the greedy rule starts at error `−2`, enters the
unit band at `j = 66` and first crosses the target at `j = 74`) has
NT, a series bounded by a constant multiple of
`sum_j (j+2)^{-2}`, every anchor pd with `Q_j in {1,4}`, and polynomially
growing anchors adjacent to the FLOOR boundary; it is one member of a
`c > 1` family whose threshold sits at exactly `c = 1`, filed with its band
lemma on `floor_forced_word_law`.  It assigns no
mantissas and constructs no orbit.

One terminology fence is load-bearing.  FLOOR makes the **even-factor
bank** `P_inf` finite.  L579(iv)–(v) makes the **mantissa bank** unbounded
on any divergent gap-one tail.  These are compatible: at `g_j = 1`,
`u_j = 1/(3^{d_j}m_j)`, so summable factor mass does not bound `m_j`.
Thus FLOOR does not exclude naked gap-one separator structure; it forces any
such divergent realization to pay with unbounded mantissas while retaining a
finite even-factor bank.

Two facts sharpen the corner's word class, both resting on filed rows. First,
the corner holds **no eventually periodic word**: a period block with depth
sum `D`, gap sum `G`, hop sum `H = G + D` and odd carry `C` forces any
integer realization onto the rational fixed point `C/(2^H − 3^D)` (the period
map is 2-adically repelling — the 2-adic valuation of the distance to the fixed
point falls by `H` per period — so an integer realization sits at the fixed
point exactly), and
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a)'s sign
criterion decides: positive `ρ`-drift — `(log₂3 − 1)D > G`, the constant word
`d ≡ 2, g ≡ 1` among them — is unrealizable outright, and any positive integer
realization of a period below that drift is forced onto the fixed point and is
a bounded cycle (none exists when the fixed point is not a positive odd
integer, as for the one-hop period `(d, g) = (1, 2)` with fixed point `3/5`);
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]](c) is the
same forcing in parity-word coordinates. The corner's live enemy set is
aperiodic words only. Second, the corner's seed layer carries a margin its
ledger layer does not: on the gap-one depth-`{1, 2}` class the cylinder
masses sum to `2(3/8)^N` (mantissa coordinates) and `(3/4)(3/8)^N` (seed
coordinates) exactly, a per-hop margin of `log₂(4/3) ≈ 0.415` bits against
the `2^{N+1}` words, where the ledger threshold sits at exactly `c = 1` with
zero margin — the quantitative form of the design law that the kill content
must be spent at the mantissa/seed layer. The witness word's full mantissa
layer — the exact quadratic growth law, the computable seed floor, the
coset-floor identity closing the endpoint-coset route at every finite index —
is filed on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]].

The pre-injection characterization below is preserved verbatim because it is
the exact ledger-level fence and the filed identification with L393's cell.
Its words “surviving” and “open” now mean “not excluded by the ledger
alone”; the FLOOR paragraph above records its orbit-level disposition.

By (e), the bank is unbounded iff `Σ_j 2^{−R_j} = ∞` iff `Σ_j 1/x_{r_j} = ∞`.
Necessary form under NT (`R_j → ∞`): for every `ε > 0`, `R_j < (1+ε)log_2 j`
for infinitely many `j` (else `Σ ≤ Σ j^{−(1+ε)} < ∞`) — **below every
supercritical logarithmic margin infinitely often**. (No `O(1)`-window or
positive-density form is
forced: `R_j = log_2(j·log_2 j)` gives a divergent series with
`R_j − log_2 j → ∞`.)

**This corner is a chartered object, not a new lane: it is the `kill(FD)`
cell of [[theory/g2_divergence/L393_exact_factorization/_index|L393]](a).** The
face-freeze route's §(2) records `CT ⟺ liminf R_p < ∞` (L393's own tameness
predicate), so NT is exactly `R_p → ∞`; and by the run comparison above,
`Σ1/x_{r_j} = ∞ ⟺ Σ1/x_j = ∞` over all odd points. So "NT and the bank
diverges" is verbatim L393's `(R_p → ∞, Σ1/x_j = ∞)` cell — the second
factor of FLOOR, an open kill target with a filed reduction: L393(d) reduces
it to the two-band residual at the `2^j/j^{2+ε}` count shape (dependency
cone L330 + L343 + L341 + L535). Consequences:

- **If `kill(FD)` lands, injection 2 dies permanently**: on every divergent
  orbit NT would force `Σ1/x_j < ∞`, hence a bounded bank on the whole
  CARRY face — the strongest possible closure of this lead's object.
- **The corner is `(d,g)`-ledger-satisfiable jointly with NT and H2**, so no
  ledger argument closes it: the adaptive-greedy word over the fence's own
  alphabet `{(2,1), (1,1)}`, defined by
  `d_j = 2` iff `R_j < (1/2)log_2(j+2)`, has
  `|R_j − (1/2)log_2(j+2)| < 1` for every `j`, hence NT,
  `2^{−R_j} > (1/2)(j+2)^{−1/2}` and a divergent ledger series. Every anchor
  is pd and `Q_j ∈ {1,4}`, so H2 holds at `V = 1` at every hop. This is the
  anchor-coordinate, H2-joint twin of L393(c)'s
  Terras-lifting fence and of this route's own anchor-layer lifting fence.
- **Not a Diophantine region**: a vanishing-per-block-`Δ` construction would
  force the convergents of `log_2 3`, but the witnesses above need none.
- **Aiming**: progress on the corner belongs to the DIV-face program's
  two-band residual (L393(d)), which consumes Archimedean content exactly as
  the fences require. It is not fresh territory for a CARRY-face attempt.

**Scope.** The corner word is a grammar object: no mantissa, no THEOREM U hop
constraint. It fences; it constructs no divergent orbit and must never be read
as one.

### The repaired witness, all steps

Put
`α = log_2(9/8)`, `β = log_2(4/3)`, and
`τ_j = (1/2)log_2(j+2)`. A `(2,1)` block adds `α` to `R`; a `(1,1)` block
subtracts `β`. The adaptive rule is therefore

```
R_{j+1} = R_j + α   if R_j < τ_j,
R_{j+1} = R_j − β   if R_j ≥ τ_j.
```

The first two choices are gains:
`R_0=0<τ_0`, and `R_1=α<τ_1` follows from `(9/8)^2<3`.
Thus `R_2=2α` and `−1<R_2−τ_2<0`. For `j≥2`, writing
`Δ_j=τ_{j+1}−τ_j`,

```
0 < Δ_j < 1/6 < α,        β < 1/2,        Δ_j < 1/2.
```

The exact certificates are `(5/4)^3<2`, `(9/8)^6>2`, and `16<18`.
Assume `−1<R_j−τ_j<1`. If `R_j<τ_j`, adding `α` preserves the lower
side because `α>Δ_j`, while the new error is `<α−Δ_j<1`. If
`R_j≥τ_j`, subtracting `β` preserves the upper side, while the new error is
`>−β−Δ_j>−1`. This proves the band for every `j≥2`; the two earlier indices
are immediate. Consequently `R_j>τ_j−1→∞` and
`2^{−R_j}>2^{−(τ_j+1)}=(1/2)(j+2)^{-1/2}`, so the series diverges.

For the H2 clause, let `p_j` be the anchor positions and
`S_j=3d_j−2p_j`. Since `g_j=1` and `d_j∈{1,2}`,
`S_j−S_{j+1}=5d_j+2−3d_{j+1}≥1`. Hence every anchor is a strict suffix
record and the next anchor attains the clearance:
`Q_j=max(0,3d_{j+1}−2)∈{1,4}`. This proves pd and H2 at `V=1` at every
anchor, not merely for the first 20,000 blocks.

### The removed witness, retained as an obstruction certificate

The old stage-doubled word used `B_n=4^n`,
`A_n=⌊rB_n⌋+2`, `r=217599/89089`, with all `A_n` gain blocks before all
`B_n` loss blocks. Exact power comparison gives

```
rα − β > 346109/186833174528 > 0.
```

Thus each stage net is `>α`. If `T_n=2^{-R}` at the start of stage `n`,
then `T_{n+1}<(8/9)T_n`, the gain run contributes `<8T_n`, and the loss
run read backwards contributes `<4T_{n+1}`. Therefore its entire ledger
series is `<12Σ_n(8/9)^n=108`. It is a convergence counterexample to the
old evidence, not a corner witness. The repaired driver pairs lower endpoints
with lower and upper with upper; reinserting this convergent word as a
divergence witness is a required red mutation.

**Sign site.** The ledger series itself is a word object, but its equivalence
to the bank uses the plus-lane factors `1+(2^g−1)/A`. This is where `+1`
enters. On the `3x−1` twin those factors become `1−(2^g−1)/A`; the positivity
and both bank-divergence implications reverse or disappear. The grammar
witness therefore fences only sign-blind ledger exclusions; it is not a twin
proof and not an orbit construction.

## Kin, cross-references, and the literature flag

- [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)
  (tier 1): the five-way dichotomy on the odd-point clock — the filed
  mechanism kin of (e); cited, never re-derived.
- [[theory/g2_divergence/L393_exact_factorization/_index|L393]](a)/(c)/(d): the
  corner's charter, its realizability fence, and its reduction.
- [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: the clearance currency
  of (d)'s cone and of the H2 bridge is L527's rank-1 door demand, through
  L577(E); nothing here is L527 content, and the honest-scoping law binds —
  this page is CARRY-face material, not L527, not L528.
- **Literature flag**: the classical
  cycle-case product identity `2^K/3^O = Π(1+1/(3x_i))` (Crandall 1978;
  Eliahou 1993; Simons–de Weger; Lagarias's surveys) is the **odd-step
  product on cycles** — a different object from the divergent-tail even
  bank; no external novelty is claimed for product telescoping or for any
  display above, and no published lower-bound law on the even bank along
  divergent anchor windows is known to the author.

## Fences

- **Not a `(d,g)`-ledger-only argument in the excluding direction, and it does
  not need to be**: this lead *bounds and decides* an Archimedean object by a
  ledger quantity. That is the point, not an evasion of the route's no-ledger
  fence — the fence forbids ledger-only *exclusions*, and nothing here excludes
  anything.
- **Not a finite-depth mantissa-residue argument.** No residue, no depth
  horizon; `R_j` is unbounded-precision by construction.
- **No linear corridor.** No hypothesis of the `x_N − κN` shape appears, so the
  L326 (tier 0) / L259 packing pre-kill does not apply.
- **Freshness is not claimed**; L378 is not read as a freshness law on the anchor
  stream.
- **Every eventual statement is read past the first anchor** (L577's
  initial-segment fence).
- **Scope, stated loud.** Nothing here proves L527, L528, L529, that either
  frozen face is empty, or the conjecture. It closes one named injection into one
  instrument, identifies its residue with a chartered cell, and its (c) is
  conditional on realization of a grammar word.

## Current review

An earlier fresh-context adjudication of this lead's superseded formulation,
recorded on this page on 2026-09-04, was refuted-as-stated: its half-open
telescope, exact factorization, cap, fence-word bound, retained clause (f),
both directions of the bank equivalence, epsilon direction, initial-segment
fence and L393-cell identification survived, while its stage-doubled corner
witness did not (in the stated order its ledger series is below `108`, not
divergent) and its evidence cross-paired two enclosure endpoints and promoted
a 20,000-step adaptive check to an all-step statement. The formulation above
keeps every surviving clause, retains the stage word as a refutation
certificate, and replaces it by the proved adaptive-greedy witness; until the
review below the page recorded itself as author-recorded and awaiting a fresh
independent pass.

The page as it stood on 2026-10-02 was re-reviewed blind, from an extraction
of this page and its evidence index kept outside the repository, by an
independent reviewer charged with refutation and then by a distinct grader;
the records are
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence/verify/rereview|rereview]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state closed
with outcome resolved. Every mathematical display is refutation-failed: the
frame; the factorization (a) and its L579(vi) correspondence; the constant-2
cap (b) and the constant-1 tightness family; the fence-witness series (c)
below 31 with its coefficient certificates, majorant and tail; the retained
clause (f) of (d); both directions of the dichotomy (e) with the carry-mass
form and the run comparison; the FLOOR composition, conditional on L683 taken
as the imported premise; the live corner's three witnesses, with the
near-critical greedy word in the unit band from `j = 66`; the two-bank
distinction at `g = 1`; the periodic-word fixed-point mechanism and its
positive-drift exclusion; the seed-layer margin; the necessary form under NT;
the kill(FD) identification; the adaptive-greedy band with its base, step and
H2 clauses; and the stage word's `<108` certificate. The evidence program
reran green with all eight mutations firing and its printed figures matching
the asset. Four prose sentences were refuted-as-stated and are corrected above
in the grade's exact text: the status sentence naming `kill(FD)` as the only
upgrade, when the page's own FLOOR section records the bounded bank it would
have given as already supplied; the parenthesis calling the period map
2-adically attracting, when the valuation of the distance to the fixed point
falls by `H` per period; the clause reading every negative-drift period as
closing into a bounded cycle, when only a realization is forced onto one and
the one-hop period `(1, 2)` has none; and the evidence index's count of one
binary-search window, when the program builds two. Two findings about another
page's current wording — the premise behind the ceiling's item 2 and its
statement of clause (f) — were downgraded to suggestions because they rest on
a page outside the commissioned read set, and both sentences now carry a
timeless wording. The suggested wording changes are landed as well: the
dependency list names FLOOR and L268(a) and files L579(vi) as kin; the
constant-1 family is read after the first block; L325(c) carries its
distinct-odd-points hypothesis; "What (e) establishes" separates word-decided
finiteness from the size bound up to the seed normalization; the greedy
countermodel at `j = 0` is stated inline; and the (C) mutation description
names the certificate it fails. Four maintenance items on `evidence/main.py`
are owed and were not executed by this review: gate leg (B) on the proved
constant 2 and report the constant-1 ratio as information; record in leg (C)
that `κ_j ≤ log_2 j + 1` holds for every `j`, since the tail uses the majorant
beyond the checked head; give leg (F)'s red mutation a failing input or name it
a certificate check; and drop the tier word from leg (D)'s print line. The
lead is closed as resolved: the bank's divergence is word-decided in both
directions, injection 2 is closed at the ledger level, and the surviving
corner is identified with L393(a)'s kill(FD) cell and, after FLOOR, moved to
the convergent-series corner, whose mantissa and seed layer live on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]];
the page remains in force as a fence consumed by the route and its sibling
leads. No tier is assigned by this review, and no claim's status changes.
