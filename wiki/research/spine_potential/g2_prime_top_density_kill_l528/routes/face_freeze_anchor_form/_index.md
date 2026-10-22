---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form
desc: |
  Open reformulation route, equivalent direction: the H2 face freeze
  on the anchor stream. Global cofinal tameness localizes losslessly
  (same W at a fixed base) to all anchor boundaries, where it is a
  slope condition. H2 supplies cofinally bounded future clearance;
  its one-hop consequence is weaker. The exact scope composition
  leaves PF-H2-minus as the whole post-FLOOR residual. Neither the
  depth/gap ledger nor finite-depth mantissa residues close the face. Bounds
  nothing; lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T12:20:00Z
updated: 2026-10-21T10:08:55Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/evidence/_index|evidence/]]: Machine evidence for the anchor-form route: exact-integer checks of
the (x+1)-clock transfer identity, tameness as a value bound against
the even-step bank, the anchor-coordinate slope form with its
lossless boundary restriction, an independent re-implementation of
the clearance recursion, the H2 hop inequality with antecedent-true
witness counts, the joint NT/H2 witness stream, and the anchor-layer
lift realizing its finite prefixes by honest orbit segments -- each
with a mutation control.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition|scope_composition]]: Exact DIV, CARRY, H2 and FLOOR interfaces. The face partition is
logical; FLOOR leaves PF-H2-minus as the whole residual. H2 is a
future-clearance condition, not its one-hop consequence. The signed
AF density bound does not exclude the formal NT fence words.

***

**Status: open.**

**Implication direction: equivalent for the face partition.** The frozen
face predicates use
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s own H2, in the
coordinates of
[[research/spine_potential/g1_tower_kill_l527/routes/anchor_clearance_reduction/_index|L527's
anchor-clearance route]]. **Bridge obligation: none outstanding for the
reformulation** — the equivalences are proved in place. The one-hop
inequality in (4) is only a necessary consequence, not a replacement for
H2. The [[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition|scope
composition]] gives the exact domain restrictions and remaining obligations.
**Contingency, which is
not a bridge but must be read as one by any consumer:** clauses (A)–(E) of the
anchor-clearance route are filed as
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (proved, tier 1),
and everything here that mentions the clearance rides them at that row's
standing. This entry bounds nothing, kills nothing, and leaves L528 exactly as
open as it found it. Tier 0 by construction; lead language throughout.

## Mechanism — why the reformulation could matter

The adopted split partitions divergent H2 realizations by **global** cofinal
tameness. A different proposed split reads tameness only **at** the
bounded-depth checkpoints and the complement does not imply the
never-cofinally-tame hypothesis that
[[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|L396]] and
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] carry — tame times may
recur cofinally away from every checkpoint, so a threading theorem would be owed,
and no row supplies one. L396 and L566 concern `Div and NT` without an
explicit H2 hypothesis; their conditional conclusions may be restricted to
the adopted H2 face. This restriction does not identify tame checkpoints
with bounded-depth pd checkpoints.

The dilemma is an artifact of counting two clocks. The anchor-clearance route
proves that no non-anchor time carries any information about `D3`, `pd`, `H1` or
`H2`. This entry shows tameness is likewise a functional of the anchor stream
alone. Both predicates can therefore be read on one autonomous hop sequence.
No threading theorem is needed for the logical partition. A proposed
contradiction using both predicates on the **same cofinal subsequence** must
still prove that common-subsequence property; it does not follow from sharing
a coordinate system.

## The reformulation

Fix a positive shortcut-`T` orbit `x_k = T^k(n)`, `n ≥ 1`, `a_k = v2(x_k + 1)`,
`O(k) = #{i < k : x_i odd}`. Anchors, block depths `d_i`, even gaps `g_i` and
the clearance `Q_r = D3(x_{e(r)})` are the anchor-clearance route's.

**(1) The `(x+1)`-clock transfer identity.** With the even-step bank
`Q_k = prod_{i<k, x_i even} (1 + 1/(x_i + 1))`,

```
x_k + 1  =  (n + 1) * 3^{O(k)} / 2^k * Q_k        (exact)
```

*Argument.* Two exact per-step factors on the `(x+1)` clock: for odd `x`,
`T(x) + 1 = 3(x+1)/2`, factor exactly `3/2` (the run law — the sign-site); for
even `x`, `T(x) + 1 = (x+2)/2`, factor exactly `(1/2)(1 + 1/(x+1))`. Multiply
over `k` steps. This is the exact **dual** of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]'s odd-point
identity `2^{e_p} x_p = 3^p x_0 P_p`: in the `x`-clock the `+1` banks on the odd
steps and even steps halve exactly; in the `(x+1)`-clock the `+1` banks on the
even steps and odd steps multiply by `3/2` exactly. Erase the `+1` and `Q ≡ 1`.

**(2) Tameness is an Archimedean value bound.** Dividing (1),

```
Tame_W(k)  <=>  3^{O(k)} <= 2^{k+W}  <=>  x_k + 1 <= 2^W (n+1) Q_k ,
```

hence `CT(n) <=> liminf_k (x_k + 1)/Q_k < infinity`, the dual of the odd-point
form `CT <=> liminf_p x_p/P_p < infinity` (which is L393's `liminf R_p <
infinity`, since `x_p = R_p x_0 P_p`). Consequence, in two lines: on a divergent
orbit a fixed `W` met cofinally forces `Q_k -> infinity`, hence
`sum_{i even} 1/(x_i+1) = infinity`; the even values in the block after odd point
`x_j` are `2x_{j+1}, ..., 2^{v_j-1}x_{j+1}`, whose reciprocals sum below
`1/x_{j+1}`, so `sum_j 1/x_j = infinity`. That is **L393(b)**, re-derived; its
contrapositive is the recorded "FLOOR implies kill(DIV)". No tier is claimed and
none is earned — this corroborates a tier-0 clause by an independent route.

**(3) Tameness in the anchor stream's coordinates.** From the first anchor, after
`i` blocks the odd count is `sum_{j<i} d_j` and the elapsed time is
`sum_{j<i}(d_j + g_j)`, so at a block boundary

```
Tame_W  <=>  3^{sum d}  <=  2^{sum d + sum g + W}
        <=>  sum_{j<i} d_j  <=  (1/(log2 3 - 1)) * ( sum_{j<i} g_j + W ) ,
```

with `1.7095 < 1/(log2 3 - 1) < 1.7096` the constant certified at
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|L546]].

The displayed sums use the first anchor as base. For an even seed whose first
anchor is at `r_0`, they translate width `W` at base zero to `W+r_0`.
This rebase is separate from the following restriction, which fixes its base.

**The boundary restriction is lossless (same `W`, fixed base).** The display
holds at block boundaries; that it captures the global predicate is its own
small lemma: (i) a `W`-tame time inside a run pulls back to the run's anchor —
all times in `[r, k)` are odd, so `3^{O(r)}/2^r = (3^{O(k)}/2^k)(2/3)^{k-r}`,
which only shrinks the ratio; (ii) a `W`-tame even time advances to the next
anchor — the intervening steps are even, the odd count is fixed and the
denominator grows (this also covers an even seed's initial segment). Anchors
are `T`-times and every block is finite, so cofinality transfers both ways:
`CT` holds iff some `W` has cofinally many `W`-tame **anchors**, and `NT` iff
every `W` eventually has none. Neither direction shifts `W`. The two
propagation directions genuinely differ — forward propagation through a run
and retreat through a gap both fail on real orbits (the evidence convicts
both as mutations). Hence:

**Cofinal tameness is a slope condition: the depth-sum dips back below
`1.7095` times the gap-sum, cofinally.** Tameness never needed a clock of its
own.

**(4) H2 in THEOREM U's coordinates.** The anchor-clearance route's (E) gives
`H1 <=> Q_r -> infinity along pd anchors` with minimum pd depth `ceil(Q_r/5)`,
so `H2 <=> exists V : cofinally many pd anchors have Q_r <= 5V`. Its (C) gives
`Q_r = max(0, 3d' - 2g, Q_{r'} - 2(d'+g))`, and `Q_r` dominates each argument,
so

> **H2 forces cofinally many blocks with `3 d_{i+1} <= 2 g_i + 5V`.**

This is only one term of the future-clearance condition. Cofinal occurrence
of this inequality does not imply H2: the formal alternating depths
`j+2,1`, with all gaps one, obey it at every large-to-small hop but have
minimum pd depths tending to infinity. The
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition|scope
composition]] proves this countermodel and retains the whole H2 future cone.

**(5) The frozen faces, restated.** With
`FaceDIV = Div AND H2 AND CT`, `FaceCARRY = Div AND H2 AND NT`, the CT/NT
predicate is (3) on the full anchor stream and the H2 predicate is the full
clearance condition of (4). L396/L566 may be restricted to this H2 domain.
`NT <=> not CT` is exact, so the faces cover the divergent H2 realizations,
are disjoint, and
`L528 <=> kill(FaceDIV) AND kill(FaceCARRY)` is quantifier logic.

## The fence this route carries

**No depth/gap-ledger argument closes the frozen `FaceCARRY`.** The evidence
exhibits an explicit stream — `g_j = 1` throughout, `d_j = 2` except `d_j = 1`
at `j = 2^t` — on which NT holds for every tested `W` with definite
stabilization indices and H2 holds with `V = 1` at every tested block. So (3)'s
slope runaway and (4)'s cofinal cheap blocks are **jointly satisfiable in the
`(d, g)` coordinates alone**. The stream is a grammar object: it carries no
mantissa and satisfies no THEOREM U hop constraint, so it fences a route and
says nothing about orbits. It gives the explicit witness, in the hop
coordinates, for the ledger-only part of the instrument no-go that
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]]'s superseded
statement asserted; L566 was refuted as stated and re-scoped to a conditional
branch template that keeps no "all other methods closed" sentence, so the
ledger-only no-go rests here on this witness, not on L566.

**Nor does any finite-depth mantissa-residue argument (anchor-layer lifting).**
Adding the mantissa at finite 2-adic precision does not rescue the ledger:
for every prescription `(delta_0; gamma_i, delta_{i+1})_{i<B}` with all
`gamma_i, delta_i >= 1`, the set of odd `m_0` whose hop stream realizes it is
**exactly one residue class mod `2^{1 + sum_{i<B}(gamma_i + delta_{i+1})}`** —
never empty. The two block conditions combine into the single congruence
`3^{delta_i} m_i == 1 + 2^{gamma_i}(2^{delta_{i+1}} - 1)
(mod 2^{gamma_i + delta_{i+1} + 1})`, and `m_0 -> m_i` is affine with odd
multiplier and exact 2-power division, so each block cuts exactly one nested
refinement class; the realizing seed is `x_0 = 2^{delta_0} m_0 - 1`. This is
the anchor-coordinate form of the parity-prefix realization the corpus already
holds ([[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](a′), tier 1;
the local Terras bijection of
[[theory/models_computation/L115_bounded_excess_fragments/_index|L115]](i), tier 0) — the
`(d,g)` prefix is the run-form parity word `1^{delta_0}0^{gamma_0}...`, and
the moduli agree — transported to THEOREM U's coordinates; no novelty is
claimed for the mechanism. Its consequence here is the fence: **every finite
prefix of the joint NT/H2 witness stream is realized by honest positive orbit
segments** (the evidence lifts 48 blocks and exhibits the 139-bit witness
mantissa, orbit-verified), so any instrument reading only finitely many
mantissa bits — any 2-adically-stable argument in
[[theory/g2_divergence/L393_exact_factorization/_index|L393]](c)'s sense — has a
consistent model at every finite depth and cannot close the face. This is the
exact CARRY-side twin of L393(c)'s fence on the DIV converse, which names
Archimedean input as the one escape from the same trap.

**Design law, sharper than the superseded one.** L566's superseded statement
carried the design law that any SAT-side kill must consume the `v_2(x+1)` toll
distributionally; the re-scoped L566 deletes both of its universal "must
consume" design laws, so that law is not a filed result. This route locates
the H2 hypothesis specifically: the H2 conjunct must be spent at the
**mantissa** layer, inside the hop `m' 2^{d'+g} = 3^d m + (2^g - 1)`, and not at the depth/gap
ledger layer, where it is provably inert — and it must be spent there at
**unbounded precision** (value growth, mass, size: Archimedean content), never
residue-locally, by the lifting fence above.

The design law has been tested against a full residue-local injection, and it
held. Pricing the moved corner `NT ∧ H2 ∧ Σ2^{−R_j} < ∞` at the mantissa
layer in this route's own coordinates reproduces this section exactly — the
cylinder modulus at `2^{1+Σ(γ_i+δ_{i+1})}`, the per-hop congruence above, the
infinite-word limit at the unique-seed statement credited to L10(a′) and
L115(i) — and then stalls at exactly the obligation this section names:
whether one explicit 2-adic point is a positive rational integer. Three facts
from that pricing are worth carrying. The *periodic* sub-case is not open at
all:
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a)'s sign
criterion excludes every positive-drift period and turns the rest into
bounded cycles, so the corner's live enemy set is aperiodic words only. The
*endpoint-coset* comparison cannot fire at any finite depth: by the
coset-floor identity, at most one cylinder seed has endpoint mantissa below
`3^{D_N}` — the least representative, exactly when its endpoint is below the
modulus — and that endpoint IS the coset representative, so the route's
refutable content is the boundedness of the computable seed floor `(r_N)`,
itself effective (the witness word's floor passes `2^16297` by `N = 6000`).
And the remaining obligation has a reference class: a multiplicatively
defined least representative staying `O(N²)` is a
small-least-representative demand of the same shape as Mahler's Z-number and
`⌊(3/2)^n⌋` problems, where the individual-orbit direction is open — the
direction a kill needs is the hard one. That reading is prose judgment, not a
theorem; the mantissa-layer filing lives on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]].

**Fence 3 (the reset-toll ceiling).** The one-hop toll `3d' ≤ 2g + Q_r` and
every rearrangement of it are closed to this sub-problem. Its Archimedean
form `A^3 < 2^{5g+q_r}(m')^3` (with `A = x_e+1`, `q_r = max(0, 3d'−2g)`) is
the honest hop cubed — `2^{3(d'+g)}(m')^3 = (A + 2^g − 1)^3` exactly, and
`5g + q_r = 3(d'+g)` precisely when `3d' ≥ 2g` — so it is an *identity* on
the local-demand branch and carries nothing beyond the hop there. Extending
to arbitrary later times through the `(x+1)`-clock transfer of (1) and the
clearance cone `3v_2(x_k+1) ≤ 2(k−e) + Q_r` yields
`A^3 3^{3O} < 2^{5τ+Q_r}M^3`, whose window form re-derives to
`Σ_j Q_{r_j} ≥ 3Σ_{j≥2}d_j − 2Σ_j g_j` — the anchor-clearance route's
one-block recursion summed, up to the `0 < log_2 P` bank slack. Telescoping
is vacuous: a kill through the telescoped form needs average sampled depth
above `5V/(5 − 2log_2 3)`, and the depth toll summed plus the slope runaway
of (3) cap the average depth at that same constant; at `V = 0` the
hypothesis `3d' ≤ 2g` contradicts slope runaway directly. Any attempt on
this sub-problem must therefore inject a **non-pointwise** clearance budget
(prosecuted — the aggregate is ledger-visible; reopens only through the other
lanes: see `aggregate_clearance_is_ledger_visible`),
~~a **lower** bound on the even-step bank beyond `P > 1`~~ (CLOSED — the
progress recorded below), a mantissa
constraint from the cofactor lane, a Diophantine finiteness on the
unrolled hop equation (the g1 front's live S-unit candidate), or
**word-arithmetic rigidity** (`repetition_length_rigidity` — the only lane
that is currently elementary, effective, and unquarantined). This fence is
machine-checked on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|reset_toll_ceiling]]
lead's evidence.

**Fence 3 progress — injection 2 (the even-bank floor): CLOSED, in
both directions at the ledger level.** The floor law is true and its lower
comparison is L379's f-bracket, already filed (tier 1, L379's own row;
L579(vi) carries it) and sharper at `g = 1`; the bank it bounds is
ledger-capped, `Σ_j u_j ≤ (2/(x_{r_0}+1))·Σ_j 2^{−R_j}`, converging
geometrically whenever the slope excess is linear — **on this route's own
fence-witness stream** (`g_j = 1`; `d_j = 2` except `d_j = 1` at `j = 2^t`)
the whole series is certified below 31, so any orbit realizing that word has
a bounded bank; and the bank's divergence is EQUIVALENT to the word
criterion `Σ_j 2^{−R_j} = ∞` (mechanism kin: L325(c), tier 1), so the bank
carries no non-ledger content in either direction. The fence therefore
*absorbs* injection 2 rather than being escaped by it. Filed at
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]],
tier 0, exact-integer evidence green.

**What remains, with the obligation sharpened.** Injection 1 (the
non-pointwise clearance budget) was prosecuted: the exact aggregate on
positive-clearance consecutive-pd chains is the filed depth/position
telescope with the Archimedean and `+1` terms an exact coboundary
(`aggregate_clearance_is_ledger_visible` on the leads ladder), so that lane
reopens only through the others. Live lanes: injection 3 (mantissa/cofactor —
L428's lane), injection 4 (S-unit finiteness), and **word-arithmetic
rigidity** (`repetition_length_rigidity`) — the last elementary, effective
and unquarantined; it already kills the low-complexity/high-repetition
enemies (including the equality grammar this route's fence witness names)
and its measured density wall empirically pinches the whole `g ≡ 1,
d ∈ {1,2}` equality corner against the NT horn (conjecture posed, not
proved; its constant `1/(log2 3 − 1)` is the reciprocal lane of L544(c)'s floor —
per L544's own row, `1.7095` is that constant's four-decimal floor — reached
without spending L544's rider-(e)-quarantined margins). Injections 3 and 4
each keep their **named restrictive-sign consumer**: `reset_toll_ceiling`
clause (f) with the bank retained,
`A^3·3^{3O}·P^3 ≤ 2^{5τ+Q_r}·M^3`. The bar is unchanged — an injection must
produce *growth* against that display, not merely a bound, because a bounded
contribution is `O(1)` against companions linear in `τ`.

**FLOOR is the landed external injection, and the residual corner moves.**
The imported theorem
([[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], proved, tier 0) on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]]
gives `sum_odd 1/x < infinity` on every divergent positive orbit. Composed
with the anchor/odd-run comparison, L379's factor bracket, and the exact
anchor factorization, it forces

```
P_inf < infinity,
sum_j 2^{-R_j} < infinity,
sum_j 2^{g_j}/A_j < infinity.
```

The proof, sign-site audit and twin answer are filed at
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]].
Thus the former `NT AND H2 AND sum_j 2^{-R_j} = infinity` corner — L393(a)'s
`kill(FD)` cell at the ledger vocabulary — is orbit-dead under FLOOR. The
old adaptive grammar and Family N's band sub-family remain valid ledger
fences but are not divergent-orbit candidates.

The divergent-series ledger corner is verbatim the `kill(FD)` cell of
[[theory/g2_divergence/L393_exact_factorization/_index|L393]](a).
L393(d)'s proposed two-band reduction at the `2^j/j^{2+ε}` count shape
has dependency cone L330 + L343 + L341 + L535 and remains conditional
on the **open** [[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]].
The adaptive-greedy word over this fence's two block types has exponent
`1/2`: it satisfies NT and H2 and has a divergent ledger series.
The proof is on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]],
“The repaired witness, all steps”. It is a formal ledger fence, not a
positive integer orbit; FLOOR excludes its realization by a divergent
positive orbit.

The stage-doubled word on the same page has a **convergent** ledger
series, with sum below 108, as “The removed witness, retained as an
obstruction certificate” proves. It does not witness the divergent-series
cell. The adaptive construction needs no vanishing per-block `Δ` or
convergent of `log_2 3`; no Diophantine construction is asserted by it.

The FLOOR-compatible corner is
`NT AND H2 AND sum_j 2^{-R_j} < infinity`. It is still satisfiable in the
`(d,g)` projection: on `g_j = 1`, choose `d_j in {1,2}` greedily so that
`R_j` tracks `2 log_2(j+2)` within one after a finite prefix. Then NT holds,
the ledger series is bounded by a multiple of `sum_j(j+2)^{-2}`, and every
anchor is pd with clearance in `{1,4}`. This is a grammar object, not an
orbit. Consequently the route still owes its posed mantissa and global
integrality kill; FLOOR removes the divergent-series cell but supplies no
contradiction on the moved convergent-series corner. L393(d)'s two-band
residual prices the former cell and has no direct purchase on the latter.

## The posed sub-problem

**On one fixed divergent positive integer orbit, show that the NT slope
runaway of (3) cannot coexist with cofinally many pd blocks having the full
future clearance `Q<=5V` of (4).** Retain the exact autonomous hop
`m' 2^{d'+g} = 3^d m + (2^g - 1)` and integrality at every stage.
The one-hop inequality alone is not this target. The fences above say the `(d, g)` projection of
this demand is satisfiable and that no finite-depth mantissa-residue reading
refutes it either, so any attempt must consume unbounded-precision mantissa
content. The named handles the corpus owns and this entry does not consume:
the hop's autonomy and `d' >= 1` (the anchor-clearance route's (D)), the
freshness cluster ([[theory/g1_tower/L381_u2_collar/_index|L381]]'s LEMMA LOCK, with
the [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]/
[[theory/g1_tower/L426_sqrt_recycling_cost/_index|L426]]–
[[theory/g1_tower/L427_recycling_funnel/_index|L427]] pricing — cited as a
cluster, not as a zero law:
[[theory/g1_tower/L378_consecutive_germ_empty/_index|L378]] excludes equal mantissas
only at consecutive deep points and does not freshen the anchor stream, with
exact anchor-hop counterexamples `3 -> 1` and `23 -> 5` where `m' = m`), and
the CARRY-side reductions
([[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|L396]],
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]]).

## A second posed sub-problem: the unspent H2 conjunct on the DIV face

The literal L393 factorization concerns all divergent orbits. Its tame
cell restricts to `FaceDIV` after imposing H2; strict inclusion is not
established. The literal L396/L566 CARRY domain likewise acquires H2 by
restriction. L565 is a conditional financing lemma, not an unconditional
kill of either cell. The
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition|scope
composition]] keeps these domains separate.

An alternative proof may therefore ask:

**Show `{divergent and cofinally tame and H2} = empty` directly, spending the H2
conjunct, without proving FLOOR.** A killer working this target may assume
cofinally many bounded-depth pd anchors — that is, may consume the clearance
bound `Q_r <= 5V` of (4) alongside (3)'s cofinal slope dips — and is attacking a
restricted cell with one more hypothesis in hand. L565's card names one
H2-restricted alternative, the strict-candidate program on the
windowed_minimum_bound door of the L568 coset-minimum route; no argument that
spends H2 on this cell is filed. For the L581 count-escape consumer, an
H2 cap must hold on the same tame endpoints carrying the unbounded count,
or on a proved common subsequence. A cap only on some cofinal cheap-pd
subsequence does not suffice. The open reverse `kill(DIV)=>FLOOR` in an
argument without L683 is separate from the logical face partition.

A corollary for the ranking of the L528 routes, not for this entry's: with
FLOOR held by L683 (proved, tier 0), `{divergent and cofinally tame}` is empty
by (2) at that row's standing, `kill(FaceDIV)` comes free, and the whole of L528
rests on the CARRY face. The two frozen faces are not two comparable halves.

## First cheap probe

`evidence/main.py`, exact `int`/`Fraction` arithmetic, stdlib only: the identity
of (1) at every time of every tested orbit prefix; the equivalence of (2); the
anchor-coordinate equivalence of (3) against the raw form, with the two
bookkeeping identities asserted inside it; an independent re-implementation of
the clearance recursion this entry rides; the hop inequality of (4) with a count
of antecedent-true witnesses, so a vacuous pass is impossible; and the joint
NT/H2 witness stream of the fence. **Every check is paired with a mutation
control that must fail** — bank moved to the odd steps, bank dropped, `d`/`g`
swapped, wrong recursion shift, reversed implication, and two stream mutations.

What the probe cannot do is seek the falsifier that matters, a divergent orbit.
It exists to stop a wrong identity or a wrong recursion from being built on.

## Literature standing (the owed survey, delivered)

`v2(T(x)+1) = v2(x+1) - 1` and the `x+1` coordinates are elementary and already
recorded as such in this corpus; the bank identity of (1) is an immediate
consequence, and **no novelty is claimed for it** against the classical
parity-vector, `2`-adic conjugacy and stopping-time literature. The owed survey
was run at theorem level (full-text sweeps of two annotated bibliographies for
bank-product identities): the `(x+1)`-clock EVEN-STEP bank product
`Q_k = prod_{even steps}(1 + 1/(x_i+1))` is elementary and **unpublished as
stated** — every bank-product identity found in the indexed literature is
odd-clock. Nearest published kin, to cite wherever a statement here is fixed
for filing: Crandall 1978 (`C_{q,r}` analysis) and Eliahou 1993–Rozier
[[../library/rozier_2017_lower_bound_hypothesis/lemma_2_5|Lemma 2.5]]
(`T^j(n)/n = 2^{-j} prod(3 + 1/m_k)`) — the odd-clock duals;
Kuttler 1994 (`T^k(2^k n - 1) = 3^k n - 1`, the run law's iterated form,
folklore as recorded); Pan 2000 (the monotone bank functional `D_k`, odd-step
factor `(3/4)(1 + 1/(3x))`). Also recorded here for the next touch of that
row: Rozier's
[[../library/rozier_2017_lower_bound_hypothesis/theorem_2_6|Theorem 2.6]]
mechanism (distinct-values bank cap
`prod(1 + 1/(3m)) = O(j^{1/6})`) is the published sibling of L579(vi)'s
`log2(N+1)` distinct-values telescope error. Both Rozier statements are
carded at [[../library/rozier_2017_lower_bound_hypothesis/_index|Rozier (2017)]]
and checked against the journal print, proofs not verified; the `j^{1/6}`
cap is the harmonic bound of Theorem 2.6's proof (displays (15)–(18)),
under the theorem's hypothesis that the window's terms are distinct. No
priority risk found; tier-0 survey verdict, not a claim of record.

## What this entry deliberately does not do

It files no claim and mints no id. It does not rank — the L528 routes index owns
ranking. It grants L393(b) no tier and does not touch L393's own doors. It
does not repair the area chapter's working-decomposition wording. Its
boundary lemma concerns all anchors at a fixed base. It does not identify
the phrase "bounded-depth anchor times cofinally tame" with global CT;
any consumer of that narrower phrase still owes a threading argument.
