---
name: research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge
desc: |
  Tier-0 lead: the inverse-cylinder tape has an exact continuant-rung
  presentation — re-encoding L601's own seed residue by a unit — and its
  disjoint rung bands are divisibility/odd-state events for a generic
  odd-denominator recurrence. Equivalent dictionary, unconditional,
  proved; no difficulty reduction, infinitude, or minimum bound. The
  structured-numerator weld it once owed is CLOSED in the negative by
  tape_weld_dichotomy: an unconstrained prefix-determined lift rule's
  residue carries only what its author put there (height budget H < D
  the reopening condition).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T13:27:09Z
updated: 2026-10-07T21:07:06Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence/_index|evidence/]]: Independent implementation from the raw L600/L601 definitions:
the bridge congruence on a 6,144-word family at all eight
standard-convergent rungs, the aligned-state recursion and
zero-run dictionary, band-event equivalence, the mandatory
modular convention, the universal seed-1 nonunit kill, and the
gcd-23 census witness, with a two-mutation scratch-copy audit.

***

**Status: open; tier 0.** Author-recorded at the rungs stated below;
nothing here asserts a tier the tree can warrant. On 2026-10-07 the
weld-closure summary was brought to tape_weld_dichotomy's repaired
statement (the former exhaustive vacuous-or-false dichotomy over
prefix-determined rules is refuted there and replaced by lift freedom),
and the exact-rational disjointness this page drew from
eventually_periodic_tif, refuted there, was withdrawn.

## Would deliver

A lossless port from
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s only non-positional
target — infinitely many nonzero bits of `ν(w)` — to rung-indexed
**generic rational-state** events at the S-unit conductors
`D_j = |2^{A_j} − 3^{K_j}|`. What it delivers is the coordinate, not a
weapon: the dictionary supplies no lower bound and no infinitude, and the
separate numerator weld that would have put the tape into
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s structured
windowed-coset vocabulary is **closed in the negative** — see the
obligations section below and
[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]].

## Re-encoding by a unit, and the implication direction

This presentation is **multiplication of L601's own definition of `ν(w)`
by a unit**, not a new conjugacy. For
`ε_j = sgn(2^{A_j} − 3^{K_j})`, define in `Z/2^{A_j}Z`

    X_j = ε_j · 3^{K_j − O_{A_j}} · C_{A_j}.

Then

    ν(w) ≡ X_j · D_j^{−1}   (mod 2^{A_j}).                    (TB)

*Proof (two lines, every word, every rung):*
`D_j ≡ −ε_j 3^{K_j} (mod 2^{A_j})`, so `D_j^{−1} ≡ −ε_j 3^{−K_j}`, and
`X_j D_j^{−1} = −C_{A_j} 3^{−O_{A_j}} ≡ R_{A_j} ≡ ν(w)` — the last two
steps being L601's definition of the cylinder residue and the seed. ∎
The exponent `K_j − O_{A_j}` is a unit-group exponent; this convention is
necessary when `O_{A_j} > K_j` (592 `(word, rung)` cells in the executed
family), and treating `X_j` as an ordinary integer there is malformed.

Choosing the canonical representative `X̂_j ∈ [0, 2^{A_j})`, the 2-adic
expansion of the rational `X̂_j/D_j` has the same first `A_j` binary
digits as `ν(w)`. With `r_t = (X̂_j D_j^{−1} mod 2^{A_j}) mod 2^t` and the
aligned numerator state `B_t = (D_j r_t − X̂_j)/2^t`, the next tape bit is
`B_t mod 2` and

    B_{t+1} = (B_t + (B_t mod 2)·D_j) / 2,                    (ZR)

so a tape zero-run at offset `t` is exactly a 2-divisibility run of the
aligned state — `v_2(B_t)` steps long. Define a **rung event** on the
disjoint band `[A_{j−1}, A_j)`, never on the nested prefix `[0, A_j)`.
Then

    TIF(w) ⟺ infinitely many rung bands contain an odd aligned state. (BAND)

**Implication direction: EQUIVALENT, unconditional.** (TB) is proved for
every word and every rung by the displayed unit computation, and
`A_j → ∞` is the definition of the convergent ladder; there is no
residual conditionality to price. It is not a reduction in difficulty:
the missing infinitude becomes an infinitude of aligned odd-state
events, coin for coin.

## First increment

`evidence/main.py` runs the independent implementation, written from the
raw definitions on the live L600/L601 rows: the exact convergent ladder
re-derived by an integer Gauss walk (no floating point), then (TB) on all
4,096 finite-support words on `{0,…,11}` plus all 2,048 period-11 words —
6,144 words × rungs `j = 3..6` (24,576 congruences) and 48 deep-rung
cells through `(50508, 31867)`; (ZR) on 175,424 offset probes; (BAND) on
668 band checks; the prefix→`R_A` bijection at `A = 6, 10, 12` and
prefix→`X̂` at `A = 8`; the universal seed-1 kill and the gcd-23 witness
below. 19 exit-determining checks; the two-mutation scratch-copy audit
(`evidence/mutation_audit.py`) kills a planted bridge-sign flip and a
broken zero-run carry at their named checks.

## Kill tests

1. **Convention kill:** treating `3^{K−O}C` as an ordinary integer when
   `O > K` is rejected; the unrestricted form is modular.
2. **Nested-prefix kill:** "a nonzero event in `[0, A_j)` at infinitely
   many rungs" is not TIF — the seed-1 word has `ν(w) = 1`, one nonzero
   bit, yet `[0, A_j)` carries a nonzero event at every rung. Only the
   disjoint-band statement is lossless.
3. **L600 finite-window kill:** no finite aligned window can force a new
   event. The bridge consumes the infinite sequence of rung bands,
   precisely the non-finite-window input
   [[theory/g1_tower/L600_post_tape_universality/_index|L600]] permits.
4. **Creature/twin kill:** the bridge is a dictionary and is twin-stable;
   it is not advertised as sign force or a divergence proof.
5. **Classical-contact kill:** re-deriving the 2-adic parity conjugacy
   ships nothing. The marginal assembly is the continuant-rung alignment
   and the zero-run/state translation.
6. **Structured-numerator kill (universal, no census needed):** the
   parity word of the seed `1` gives `X̂_j = D_j`, hence
   `gcd(X̂_j, D_j) = D_j > 1`, **at every rung** — the canonical unit weld
   is false without any factorization. The census illustration: at
   `(A,K) = (19,12)` the period-11 mask-12 word gives
   `(O_A, C_A, X̂, D) = (4, 41140, 88780, 7153)` with `gcd(X̂, D) = 23`.
   Noncanonical lifts can be put in arbitrary classes modulo `D` without
   changing the checked prefix, so lift selection is vacuous rather than
   a repair. Both displayed witnesses fail `DIV*` (the seed-1 word
   terminates; the mask-12 word has `3^2 < 2^11`), so the in-class form
   of this kill is not theirs — it is
   [[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]'s
   clause (g), which transfers the seed-1 prefix into the `DIV* ∧ H1`
   class by finite-prefix invariance.

## Sign story

The `+1` enters through `C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`; each odd
shortcut step deposits the term `ω_N 2^N`. On the aligned side its sign
is carried by `ε_j` in `X_j`. The unordered two-sheet dictionary is
twin-stable, so consumer-side orientation must be supplied elsewhere.

## L600/L601 reconciliation

L601 says L527 is exactly TIF* on the positional class `DIV* ∧ H1`. The
bridge changes only the coordinate in which its infinitary tape
conclusion is read. L600 forbids finite positional windows from forcing
a new tape bit; (BAND) instead quantifies over infinitely many disjoint
bands. For actual positive integer seeds the tape terminates past
bitlength, exactly as L600 records; the abstract TIF* problem is to
exclude such termination on the `DIV* ∧ H1` word class. No walled
finite-window lane is reopened.

## Relation to the existing tape entries

1. `tape_bit_dictionary`: that entry identifies each
   `η_N = ω_N ⊕ (y_N mod 2)`; this lead groups the same `η` bits into
   continuant-rung bands and identifies them with rational states.
2. `phi_conjugacy_dictionary`: that entry identifies `ν = Φ(w)` with the
   classical Bernstein/Bernstein–Lagarias conjugacy. This lead adds no
   new conjugacy theorem; it supplies the rung-aligned presentation.
3. `tape_infinitude_form`: L601 owns the equivalence with L527. This
   lead is an equivalent coordinate dictionary for its conclusion, not a
   second L527 equivalence.
4. `post_tape_universality`: L600 owns the finite-window obstruction.
   The disjoint-band quantifier deliberately sits outside its killed
   class and inherits its prohibition against any local forcing claim.
5. [[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]:
   the obstruction record that closes this lead's weld obligation (see
   below) and proves the rung-numerator family is a bijective
   re-encoding of `ν(w)` — no bridge-internal coordinate carries more.
6. [[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|eventually_periodic_tif]]:
   TIF* holds outright on eventually periodic words, so no eventually
   periodic word is a TIF* counterexample. It does not make L568's
   exact-rational currency disjoint from the route's target words: the
   rational-to-periodic implication is the open Periodicity Conjecture
   half, and the `1110` witness there (`ν = −19/11`) is an exact rational
   satisfying TIF*. No unconditional L568 weld is obtained.

## Classical-contact embargo

The parity-vector conjugacy is classical (Terras/Everett lineage;
Lagarias 1985; Bernstein 1994 and Bernstein–Lagarias 1996, the last two
as pinned on `phi_conjugacy_dictionary`). No novelty is claimed for
it — (TB), (ZR) and (BAND) are corollaries of that prior art plus
L601's own definitions, **published in substance**. The only possible
marginal content is corpus assembly: continuant-rung alignment plus the
exact state/divisibility dictionary in L568's currency.

## The weld obligations, closed

This lead formerly owed a three-item weld program (produce a coherent
word-derived lift of `X_j`; prove it a unit modulo `D_j`; prove its
class lies in L568's recursive family). That program is **closed in the
negative** by
[[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]:

- the existential weld is **vacuous** (free lifts exist into every
  class, invisibly to the checked prefix) and the canonical unit weld is
  **false** (the canonical lift is `D_j` itself on the seed-1 prefix,
  which clause (g) realizes inside the `DIV* ∧ H1` class, conditional on
  L601's positionality inventory), with the canonical numerator's class
  equidistributed;
- these two shapes do not exhaust the **prefix-determined** rules (an
  explicit third rule at `(A,K) = (8,5)` refutes that reading); the
  lift-freedom theorem closes the axis instead: every prefix predicate is
  realized by some prefix-determined rule, so an unconstrained rule's
  residue carries only what its author put there, and a route must
  constrain the rule (a height budget `H < D`, cross-rung coherence, or
  canonicality) and say which;
- tail-fed rules remain a licensed non-finite-window route, the
  non-positional input L600 permits; the bridge's own rung-numerator
  family is a bijective re-encoding of `ν(w)`, so it adds no information
  beyond the tape, though a functional in that coordinate may still
  expose a useful theorem;
- the exact-rational reading gives only that eventually periodic words
  are not TIF* counterexamples
  ([[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|eventually_periodic_tif]]);
  disjointness from the class is not established.

What remains open is the target itself: infinitely many aligned
odd-state events on the `DIV* ∧ H1` class — TIF* in this coordinate. No
finite computation addresses that quantifier, and this lead supplies no
instrument for it.

## Assessment

**A coordinate, not a result.** An honest re-encoding
by a unit at the continuant moduli, not a reduction — the entry says so
itself. It serves as vocabulary beside
[[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/_index|tape_bit_dictionary]];
nothing consumes it until an instrument needs the rung-aligned
coordinates. Tier 0; what is retained is a coordinate, never standing.
