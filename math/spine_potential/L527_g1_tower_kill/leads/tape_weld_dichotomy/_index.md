---
name: spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy
desc: |
  Tier-0 obstruction record: the TAPE bridge's canonical numerator is
  an equidistributed bijective image of the parity prefix, so its
  residue modulo the S-unit conductor carries no word structure. Any
  weld of the tape into L568's coset family is vacuous (free lift) or
  false (canonical lift) unless its lift rule reads the tape TAIL; the
  family-uniform band-forcing route from L568's missing bound is dead
  the same way; and the bridge's rung-numerator family is a bijective
  re-encoding of nu(w), so no bridge-internal coordinate can help.
  Closes the structured-numerator obligation as posed.
tags: []
sources: []
status: open
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/_index|evidence/]]: Three independent checkers: the dichotomy's lemmas and exact
densities (freeness, prefix invisibility, equidistribution, the
universal seed-1 kill, the 249,944-prefix exact count), the
band-run kill at all seven computable ladder bands, and the
coherence/lane-closure relation with the exhaustive A=19
injectivity sweep, with a three-mutation scratch-copy audit.

***

**Status: open; tier 0 throughout.** Nothing on this page asserts a tier
the tree can warrant beyond author-recorded standing. It records an
obstruction — a closed dichotomy with its kill tests — not a promotion.

## Setting

Rung `(A,K)`, `D = |2^A − 3^K|`, `1 < D < 2^A` (true at every
standard-convergent ladder rung `j = 3..10`; `bits(D) < A` is checked at
each). For a parity word `w` let `X̂(w) ∈ [0,2^A)` be the canonical bridge
numerator of
[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/_index|tape_continuant_bridge]],
so `X̂ ≡ R_A(w)·D (mod 2^A)`. A **lift rule** `Λ` assigns to each `w` an
integer `Λ(w) ≡ X̂(w) (mod 2^A)`; it is **prefix-determined** when `Λ(w)`
depends only on `w|_{[0,A)}`.

## Lemma 0 (classical prior art; the only external input)

`w|_{[0,A)} ↦ R_A(w)` is a bijection `{0,1}^A → Z/2^A`.

*Proof.* [[g1_tower/L600_post_tape_universality/_index|L600]] gives a
unique `R_A ≡ −C_A3^{−O_A} (mod 2^A)` realizing each prefix, so the map is
well defined; it is injective because a residue class mod `2^A` determines
its first `A` shortcut parities; both sets have cardinality `2^A`. ∎

This is the Terras–Everett–Lagarias parity-vector bijection. **No novelty
is claimed for it**; the classical-contact embargo of
`phi_conjugacy_dictionary` applies verbatim.

## Lemma 1

`w|_{[0,A)} ↦ X̂(w)` is a bijection `{0,1}^A → [0,2^A)`.

*Proof.* Lemma 0 composed with multiplication by the odd — hence
invertible — `D` modulo `2^A`. ∎

## THEOREM (weld dichotomy)

Let `F ⊆ Z/D` be nonempty; in particular
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s recursive
`±3^β D_{j−1}^{−1}⟨2⟩` window family.

**(a) Freeness.** For every word `w` there is a lift `b ≡ X̂(w) (mod 2^A)`
with `b mod D ∈ F`. *Proof.* `D` odd makes `2^A` a unit mod `D`, so
`m ↦ X̂ + m2^A` surjects onto `Z/D`. ∎

**(b) Prefix invisibility.** Every such lift gives `b/D` the same first
`A` binary digits as `ν(w)`. *Proof.* `b/D − X̂/D = m2^A/D` has 2-adic
valuation `≥ A`. ∎ So the lift chosen in (a) is invisible to the tape
prefix the bridge presents, and "some lift lies in `F`" says nothing about
`w`.

**(c) Equidistribution of the canonical lift.** For every `F ⊆ Z/D`,

    #{ w|_{[0,A)} : X̂(w) mod D ∈ F } = #{ x ∈ [0,2^A) : x mod D ∈ F }
                                     = |F|·2^A/D + O(|F|),

exactly the count a uniformly random numerator gives. *Proof.* Lemma 1. ∎

**(d) The canonical unit weld is false at every rung.** `R_A = 1` for the
parity word of the seed `1`, `w = (1,0,1,0,…)`, so `X̂ = D` and
`gcd(X̂,D) = D > 1`. *Proof.* The seed `1` realizes that word and
`R_A = n mod 2^A` for an actual seed (L600); then `X̂ = (1·D mod 2^A) = D`
because `0 < D < 2^A`. ∎ No census and no factorisation is used.

**(e) Dichotomy.** Any weld of the tape into `F` is either **vacuous** —
if it asserts only that *some* lift lies in `F` (always true by (a),
invisible by (b)) — or **false** — if it asserts the *canonical* lift lies
in the unit part of `F` (refuted at every rung by (d), with exact density
by (c)) — **unless the lift rule is not prefix-determined.**

**(f) The surviving shape.** An informative weld must therefore read word
data beyond the first `A` letters: it must be fed by the tape **tail**.
That is precisely the non-finite-window input L600's obstruction theorem
licenses as necessary, so the dichotomy identifies the only surviving
shape rather than merely killing a route. The growth/analytic branch of
this shape (L683's FLOOR) is dead with its obstruction recorded at
[[spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index|tail_fed_floor_instrument]]:
the FLOOR-narrowed class still realizes every prefix (washout), the
residual statement is equivalent to L527 itself, and the comparison is
Diophantine-free at both places — the anchor-side branch (L580/L379's
THEOREM U data) is the only named (f) input left standing.

**(g) The kill holds inside the `DIV* ∧ H1` class** (this clause is
conditional on [[g1_tower/L601_tape_infinitude_form/_index|L601]]'s
positionality inventory, tier 0 read live; the rest of the theorem is
unconditional). Both hypotheses are limit conditions, hence invariant
under changing finitely many letters:

- `DIV*`: changing `w|_{[0,A)}` sends `O_N ↦ O_N + c` for `N ≥ A`, so
  `P_N ↦ 3^cP_N` and `S_N ↦ E' + 3^{−c}(S_N − E)` with `E, E' ≥ 0` bounded
  in terms of `A` alone; then
  `P'_N(1+S'_N) ≥ P'_NS'_N ≥ P_N(S_N − E) = P_NS_N − P_NE`. If `P_N → ∞`
  the product diverges outright; otherwise `P_N` is bounded, `P_NE` is
  bounded, and `P_N(1+S_N) → ∞` forces `P_NS_N → ∞`. ∎
- `H1`: by L601's positionality inventory the depth profile
  `k ↦ v_2(x_k+1)`, `D3`, the `pd` predicate and the clearance `Q` are
  read off the word locally, and `H1` asserts `Q → ∞` along `pd` anchors —
  unaffected by finitely many anchors. ∎

Hence **either the class is empty — in which case TIF*, hence
[[spine_potential/L527_g1_tower_kill/_index|L527]], holds vacuously — or
every prefix is realized inside the class**; since `X̂` depends only on
the prefix, the seed-1 prefix's `X̂ = D` occurs in-class and (d) applies
there.

## The measurement that ends the route

At the `(19,12)` rung: `D = 7153 = 23·311`, `ord_D(2) = 1705`,
`φ(D) = 6820`, so `⟨2⟩` has index 4 and L568's two-sheet family
`F = ±13^{−1}⟨2⟩` has `|F| = 3410` — **47.67% of all residue classes and
exactly 50.00% of the units**. The exact number of length-19 prefixes
whose canonical numerator lands in `F` is **249,944 of 524,288 =
0.476730**, against the uniform prediction `0.476723`. Membership in the
recursively generated coset family is a coin flip.

## The band-run kill: L568's missing bound does not yield TIF* family-uniformly

The one candidate route from L568's `(MISSING)` windowed coset-minimum
bound to TIF* through this bridge runs: L568's EXACTNESS clause gives the
full-period longest zero-run of `−b/D` as `z_max = ⌊log₂(D/m(C))⌋`, so a
band `[A_{j−1}, A_j)` is *forced* to contain a 1-bit as soon as
`z_max < A_j − A_{j−1}`, i.e. as soon as `m(C) > D_j·2^{−(A_j−A_{j−1})}`;
infinitely many forced bands would give TIF*. **It dies family-uniformly:**
by (c) a positive count of prefixes lands in the **principal coset**
`⟨2⟩`, whose minimum is `1`, and for those words
`z_max = bitlength(D_j) − 1 ≥ A_j − A_{j−1}` **at every ladder band** —
verified at all seven computable bands, and asymptotically the inequality
reduces to `A_{j−1} ⪆ log₂ q_{j+1}` (exponential vs linear in `j`; that
extension is conditional on the standard convergent estimate
`|A_j log 2 − K_j log 3| ≍ 1/q_{j+1}`, not re-derived here). So no
coset-minimum bound uniform over the family forces a band event; a
surviving argument must be **word-specific**, and by (c) the bridge
supplies no word-specific handle on the coset. The principal-coset fact
is L568's own SHAPE-UNIQUENESS witness (a hover coset at the `(19,12)`
rung is principal), rediscovered here from raw definitions — the minus
sheet at that rung would have worked (`m = 11`, `z_max = 9 < 11`); the
route dies specifically on the principal plus sheet. Consequence for
pricing L568's `(MISSING)` bound: closing it serves its transport
consumer (the drifted-transport reduction on
[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index|transport_window_induction]])
but does **not** yield TIF* through the bands — the same bound, two
consumers, opposite verdicts.

## Lane closure: the rung-numerator family is a bijective re-encoding of ν(w)

The surviving shape (f) cannot be built from bridge data alone. For
consecutive ladder rungs the canonical numerators cohere by

    X̂_j ≡ −3^{K_j − K_{j+1}} · X̂_{j+1}   (mod 2^{A_j}),

the sign from the alternation of `ε_j` along the convergents (*proof:*
`D_j ≡ −ε_j3^{K_j}` and `D_{j+1} ≡ −ε_{j+1}3^{K_{j+1}}` mod `2^{A_j}`, so
`D_jD_{j+1}^{−1} ≡ (ε_j/ε_{j+1})3^{K_j−K_{j+1}} = −3^{K_j−K_{j+1}}`, and
`X̂_jD_j^{−1} ≡ R_{A_j} ≡ R_{A_{j+1}} ≡ X̂_{j+1}D_{j+1}^{−1}` by prefix
compatibility ∎) — and unwinding the twist returns *exactly* prefix
compatibility of the residues `R_{A_j}`, nothing more. Combined with
Lemma 1 the whole family `(X̂_j)_j` is a **bijective re-encoding of
`ν(w)` itself**: exhaustively at `A = 19`, prefix ↦ `(X̂_3, X̂_4)` is
injective on all 524,288 prefixes and `X̂_4` alone determines `X̂_3`
through the twist. So no functional of the bridge's family carries
information beyond `ν(w)`: the tail-fed lift rule (f) requires must
import an object from **outside** the bridge's variables — a
growth/analytic input (e.g.
[[spine_potential/L683_garcia_tal_floor/_index|L683]]'s FLOOR), or
anchor-side data of
[[g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]] /
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U —
objects the bridge does not see. Re-encoding the tape into yet another
exactly-equivalent coordinate is proved to be work with zero yield.

## Relation to the existing entries

- `tape_continuant_bridge`: this record closes that lead's
  structured-numerator obligation, in the negative and with an exact
  density; the bridge lead cites this record in place of its former
  three-item weld program.
- `eventually_periodic_tif`: the second blade — L568's exact-rational
  vocabulary is empty on the `DIV* ∧ H1` class, so only per-rung
  truncations were ever available, and this record shows truncations
  carry no information.
- `post_tape_universality` (L600): (f) lands exactly inside L600's
  licensed non-positional class; no walled finite-window lane is
  reopened.
- `tape_infinitude_form` (L601): (g) is a statement about L601's own word
  class and uses its positionality inventory; it asserts no second
  equivalence.
- L568: (c) prices L568's family as a density, not a structure, when read
  through the bridge, and the band-run kill prices its `(MISSING)` bound
  for the tape side. Neither says anything about L568's own bound.

## Kill tests this record must survive

1. **Covariance/twin:** the dichotomy is sign-blind and twin-stable; it
   claims no sign force and no divergence consequence, so the twin answer
   is identical and no pinch is asserted.
2. **Creature:** the objects are `X̂`, `D`, `⟨2⟩`-cosets — all live
   carriers of L568/L600/L601; no new creature is introduced.
3. **Novelty:** Lemma 0 is prior art; the load-bearing content is the
   dichotomy's *use* of it against this corpus's weld program, the
   band-run pricing, and the lane closure — corpus-local structural
   verdicts, not new mathematics.
4. **Sign site:** the `+1` enters through `C_{N+1} = 3^{ω_N}C_N + ω_N2^N`,
   as on the bridge lead; the dichotomy consumes no sign force and prices
   none.

## Evidence

`evidence/main.py` runs three independent checkers beside it and requires
all green: `weld_dichotomy.py` (Lemma-backed clauses (a)–(d), the
exhaustive rung-3 count, the exact 249,944 count, the (g) illustration; 8
checks), `band_run_route.py` (the band-run kill at all seven computable
bands, the exhaustive principal-coset counts, the two-sheet minima at the
`(19,12)` rung; 6 checks), and `lane_closure.py` (sign alternation,
coherence at 4,980 consecutive-rung cells, twist unwinding, the
exhaustive `A = 19` injectivity sweep; 4 checks).
`evidence/mutation_audit.py` plants three mutations on scratch copies
(seed-1 unit claim, inflated principal minimum, flipped coherence sign)
and requires each to exit nonzero at its named check.

## Owner's grade (the front that owns this ladder)

**ADOPTED — rank 1 of this intake.** The dichotomy names this front's
anchor-data branch as the sole surviving weld-(f) input: prefix-determined
lift rules are vacuous-or-false by the theorem, and the surviving input
class is tail-fed and non-positional — mutually confirming with
[[g1_tower/L600_post_tape_universality/_index|L600]]'s obstruction
corollary, each verdict reached independently. The front's
[[spine_potential/L527_g1_tower_kill/leads/clearance_conditioned_wall/_index|clearance_conditioned_wall]],
[[spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape/_index|whole_history_weld_escape]]
and
[[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
leads beside this page give the (f) input its finest-grain specification:
the surviving demand is H1's ONE tail. Adopter's note, recorded here on
the grade block because the entry's prose is its author's pen: DIV\* is
redundant on the integer slice
([[g1_tower/L601_tape_infinitude_form/_index|L601]]'s card — H1 alone
forces DIV\* there), so the dichotomy's pair-form input specification
`DIV* ∧ H1` inherits that redundancy wherever the (f) input is consumed
against integer realizations. Consumption condition: an outside-subtree
tier-0 record — it informs this front's aim and fences, never supports a
proof step here.
