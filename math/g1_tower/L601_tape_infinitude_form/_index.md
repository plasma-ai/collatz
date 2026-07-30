---
name: g1_tower/L601_tape_infinitude_form
desc: |
  L601 (the tape-infinitude form): L527 with the block machinery
  removed — divergence and H1 are exactly positional
  (x_N = P_N(n + S_N) exactly, so divergence is the word condition
  DIV*), and L527 is equivalent to TIF*: every parity word with DIV*
  and H1 has a 2-adic seed ν(w) with infinitely many nonzero binary
  digits. The single non-positional input is integrality of ν(w) =
  Bernstein's Φ(w); TIF* slices the open half of the
  Bernstein–Lagarias Periodicity Conjecture. A card note collapses
  the hypothesis pair on the integer slice: H1 alone forces
  x_N -> infinity, so L527 is exactly "no positive integer T-orbit
  satisfies H1". An equivalent formulation, never a reduction.
  Map: T.
tags: []
sources: []
id: L601
statement: |
  THE TAPE-INFINITUDE FORM — L527 ⟺ TIF*; the block machinery
  removed. `T` the shortcut map. For a parity word
  `w = (ω_0, ω_1, …)` put `O_N = Σ_{k<N} ω_k`, and let `C_N` be the
  cylinder carry `C_0 = 0`, `C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so
  that any seed realizing the word satisfies
  `2^N x_N = 3^{O_N} n + C_N`. The 2-adic seed of `w` is
  `ν(w) := lim_N (−C_N 3^{−O_N}) ∈ Z_2`, the limit of the
  prefix-compatible cylinder residues
  `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`. Write
  `S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}` (≥ 0) and
  `P_N := 3^{O_N}/2^N`; a property is positional when it is a
  function of the parity word alone. Since `C_N = 3^{O_N} S_N`, the
  cylinder identity reads, exactly, `x_N = P_N·(n + S_N)`, so with
  `1 ≤ n < ∞` fixed and `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)`:

      DIV*(w)  :≡  P_N (1 + S_N) → ∞

  — positional, and equivalent to divergence for every seed `n ≥ 1`,
  in the kernel's own sense (`Collatz.L529.DivergentOrbit` is
  `Tendsto … atTop atTop`, i.e. `x_N → ∞`, and
  `Collatz.L527.statement` consumes it). H1 is positional (the run
  law; the positionality inventory on this card). `ν(w) ∈ Z_{≥0}` iff
  its binary expansion terminates — a 2-adic integer is a
  non-negative rational integer exactly when it has finitely many
  nonzero binary digits.

  PROPOSITION. Let `w` satisfy DIV*(w) and H1(w). If `ν(w)` has
  finitely many nonzero binary digits then `ν(w)` is a positive
  integer whose `T`-orbit is divergent and satisfies H1 — i.e. an
  L527 counterexample. Conversely, every L527 counterexample yields
  such a `w`.

  COROLLARY (the tape-infinitude form). L527 is exactly: (TIF*) for
  every parity word `w` with DIV*(w) and H1(w), the 2-adic seed
  `ν(w)` has INFINITELY MANY nonzero binary digits. No class
  restriction: the hypothesis of L527's horn — divergence *and* H1 —
  is positional in full, and the single non-positional input in the
  problem is integrality of `ν(w)`. An equivalence, never a
  reduction. [map: T]
status: proved
tier: 0
depends_on: [L527, L577, L379, L600]
created: 2026-07-30T05:50:00Z
updated: 2026-07-30T13:27:35Z
---

# g1_tower/L601_tape_infinitude_form

[[g1_tower/_index|..]]

[[g1_tower/L601_tape_infinitude_form/evidence/_index|evidence/]]: Exact checks for the tape-infinitude form: the affine cylinder
lifts realize their words under T with residue bit-tallies as
tabled, the identity x_N = P_N(n + S_N) holds exactly at 120
prefixes for nine seeds with DIV* separating divergent-shaped
templates from real convergent orbits, and the card note's
H1-forces-divergence sanity face.

[[g1_tower/L601_tape_infinitude_form/leads/_index|leads/]]: The tape-infinitude form's lead folder: durable graded observations
on realizer non-integrality machinery. Tier-0 by construction; one
directory per idea.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the kill
program this row's iff re-poses]].

## Significance

L527 with the block machinery removed: divergence and H1 are
positional in full, so the kill target is exactly TIF* — the single
non-positional input in the problem is integrality of `ν(w)`. The
prosecution of [[spine_potential/L527_g1_tower_kill/_index|L527]]
steers on this row's iff as its statement of record. `ν(w)` is
Bernstein's `Φ(w)` verbatim (the classical-contact prose below), so
TIF* is a slice of the open half of the Bernstein–Lagarias Periodicity
Conjecture. An equivalence, never a reduction: nothing here prices the
fight down — it names where the fight is.

## Vocabulary

`T` the shortcut map. For a parity word `w = (ω_0, ω_1, …)` put
`O_N = Σ_{k<N} ω_k`, and let `C_N` be the cylinder carry `C_0 = 0`,
`C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so that any seed realizing the word
satisfies `2^N x_N = 3^{O_N} n + C_N`. The **2-adic seed** of `w` is

    ν(w) := lim_N (−C_N 3^{−O_N})  ∈ Z_2,

the limit of the cylinder residues `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`; it
exists because the residues are prefix-compatible. Write

    S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}   (≥ 0, positional),

so that for an integer seed `n ≥ 1`, `x_N = 3^{O_N}(n + S_N)/2^N`.

Call a property **positional** when it is a function of the parity word
alone. Write `P_N := 3^{O_N}/2^N`. Since
`C_N = Σ_{k<N} 3^{O_N − O_{k+1}} ω_k 2^k = 3^{O_N} S_N`, the cylinder
identity reads, **exactly**,

    x_N = P_N · (n + S_N),

so with `1 ≤ n < ∞` fixed and `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)`:

    DIV*(w)  :≡  P_N (1 + S_N) → ∞   —  positional, and *equivalent* to
                                        divergence for every seed n ≥ 1.

`ν(w) ∈ Z_{≥0}` **iff** its binary expansion terminates — a 2-adic
integer is a non-negative rational integer exactly when it has finitely
many nonzero binary digits.

## What is positional

1. **The depth profile, pd and clearance.** The run law
   `v_2(T(x)+1) = v_2(x+1) − 1` for odd `x` makes `v_2(x_k+1)` the count
   of remaining odd steps (and `0` at even times), so `k ↦ v_2(x_k+1)`,
   hence `D3(x) = max_{k≥0}(3v_2(T^k x+1) − 2k)`, the pd predicate
   `D3(x) = 3v_2(x+1)`, and the clearance `Q = D3(x_e)`, are all
   positional. **Therefore H1 is positional.**
2. **The bank direction.** THEOREM U
   ([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
   fenced to the hop identity) gives exactly
   `m' ≤ m ⟺ (2^{d'+g} − 3^d)m ≥ 2^g − 1`, so for `m ≥ 2^g − 1` the
   direction is `sign(2^{d'+g} − 3^d)` (and the rising direction
   `2^{d'+g} < 3^d ⟹ m' > m` is unconditional in `m`) — positional,
   since `d`, `g`, `d'` are run lengths of the word. (Measured:
   agreement at all 1,781,129 anchor hops over seeds `1 ≤ n < 100000`,
   0 exceptions — [[g1_tower/L600_post_tape_universality/_index|L600]]'s
   LEMMA A carries the lemma and its evidence.) **Therefore the door's
   regime, the regime/exit classification, the exit type and the
   stretch length are positional.**
3. **Divergence.** `x_N = P_N(n + S_N)` exactly, and `P_N`, `S_N` are
   positional, so `x_N → ∞ ⟺ P_N(1+S_N) → ∞ =: DIV*(w)` — the two sides
   differ by the fixed factor `n`. **Therefore divergence is
   positional**, in the kernel's own sense (`Collatz.L529.DivergentOrbit`
   is `Tendsto … atTop atTop`, i.e. `x_N → ∞`, and `Collatz.L527.statement`
   consumes it).

## The proposition

**PROPOSITION.** Let `w` satisfy DIV*(w) and H1(w). If `ν(w)` has
finitely many nonzero binary digits then `ν(w)` is a positive integer
whose `T`-orbit is divergent and satisfies H1 — i.e. an L527
counterexample. Conversely, every L527 counterexample yields such a `w`.

*Proof.* If `ν(w)` has finitely many nonzero digits it is some
`n ∈ Z_{≥0}`; `n = 0` forces the all-even word, whose
`P_N(1+S_N) = 2^{−N} → 0`, contradicting DIV*, so `n ≥ 1`. The integer
orbit of `n` realizes `w` (the residues `R_N` are exactly `n mod 2^N`),
so it is divergent by DIV* and satisfies H1 by positionality. Conversely
a divergent H1 integer orbit `n` has DIV*(w) by the positionality of
divergence, H1(w) by positionality, and `ν(w) = n`, whose expansion
terminates. ∎

**COROLLARY (the tape-infinitude form).** **L527 is exactly:**

> **(TIF\*)** for every parity word `w` with DIV\*(w) and H1(w), the
> 2-adic seed `ν(w)` has **infinitely many** nonzero binary digits.

No class restriction: the hypothesis of L527's horn — divergence *and*
H1 — is positional in full, and the single non-positional input in the
problem is integrality of `ν(w)`.

## The hypothesis pair collapses on the integer slice (H1 implies DIV*)

Card note — tier 0, author-recorded; rung `Proved` on the math-layer
ladder; the proof walked by a non-author within-chain pass, not tier 1.

**NOTE. H1 IMPLIES DIV\* ON POSITIVE INTEGERS — the hypothesis pair
collapses.** Let `n ≥ 1` have a `T`-orbit satisfying H1. Then
`x_N → ∞`, i.e. `DIV*(w)` holds.

*Proof.* (i) Fix `V`. H1 gives `K` past which every pd time `k ≥ K` has
`v_2(x_k+1) > V`; pd times recur beyond every index
([[spine_potential/L527_g1_tower_kill/_index|L527]]'s kernel row
`exists_isPd_iterate_ge`), so such a `k` exists, and `2^{V+1} | x_k + 1`
with `x_k + 1 ≥ 1` forces `x_k ≥ 2^{V+1} − 1`. Hence the orbit is
unbounded. (ii) If `liminf x_N = L < ∞`, infinitely many iterates lie in
`{1, …, L}`, so a value repeats and the orbit is eventually periodic,
hence bounded — contradicting (i). So `x_N → ∞`. ∎

**Consequences.** `L527 ⟺ no positive integer T-orbit satisfies H1` —
the "divergent" qualifier is redundant (divergence here is the kernel's
own predicate: `Collatz.L529.DivergentOrbit` is `x_N → ∞`). TIF\*'s
hypothesis pair `DIV* ∧ H1` reduces to `H1` on the integer slice (the
2-adic slice is untouched: the argument uses positivity and integrality
in both steps). For the two-completion lens: on this horn the
**archimedean side of the pinch is implied by the 2-adic side**, so a
candidate gains nothing from a separate divergence premise, and any
bookkeeping carrying `DIV*` as an extra hypothesis may drop it without
loss.

**Scope, loud.** Positive integer seeds only — step (i) uses
`x_k + 1 ≥ 1` and step (ii) uses finiteness of `{1, …, L}` in `Z`;
NOTHING is claimed for abstract parity words, where both steps consume
exactly the integrality and positivity a word does not supply. Nothing
here bears on L527's truth; it is hypothesis economy on the statement.

## Why this is the right minimal form

The record-increment design (the rank-1 door's obstruction record)
sought an additive per-exit ledger whose "access" term
`I_J = Σ_{k∈J} η_k` counts newly exposed inverse-cylinder bits —
equivalently, the 1-bits of the seed inside a block. Post-tape
universality ([[g1_tower/L600_post_tape_universality/_index|L600]], the
companion row) shows no positional conditioning can force `I_J ≥ 1`.
TIF\* explains why in one line:

**the access payment really is there — it is paid in Z_2, not in Z.**

Exhibited exactly, by lifting the two structural templates that matter
to their cylinder residues `R_N` and reading the expansions:

| template | N | O_N | `3^O` vs `2^N` (bit margin) | bitlen `R_N` | ones(`R_N`) | ones/N |
|---|---:|---:|---:|---:|---:|---:|
| `g=1` escape, `d_i = i+2` | 60 | 52 | +22 | 58 | 33 | 0.550 |
| " | 624 | 592 | +314 | 623 | 321 | 0.514 |
| " | 2272 | 2208 | +1227 | 2271 | 1120 | 0.493 |
| record-margin forward (H1-holding) | 278 | 230 | +86 | 277 | 156 | 0.561 |
| " | 1977 | 1785 | +852 | 1976 | 1011 | 0.511 |

Both templates are DIV\* — the `3^{O_N}` over `2^N` margin already grows
without bound, and the evidence's DIV\* computation itself diverges on
both — and the cylinder residue's bitlength tracks `N` while its 1-bit
count tracks `N/2`. So the hypothetical divergent-H1 orbit's 2-adic seed
pays access at density ≈ 1/2, in full, forever; only integrality is
missing. Each lift was verified to realize its word by iterating `T`
from it.

## A remark on the naive form of the divergence condition

The condition `3^{O_N}/2^N → ∞` alone is *sufficient* for divergence but
not necessary: an orbit with `P_N` bounded has `S_N ≥ O_N/(3 sup P)`
growing linearly, so `x_N = P_N(n+S_N)` can still tend to infinity (at
most linearly, which forces `O_N/N → 1/log_2 3`). The exact positional
condition is DIV\*, and using it is what removes any class restriction.
Any instrument stated against the naive form silently excludes the
linear-growth corner.

## How to verify

The proofs ride this card — the proposition's paragraph proof and the
card note's, above; no separate proof page. `evidence/main.py` runs
three checks and exits 0 — the exact affine cylinder lifts (each lift
verified to realize its word by iterating `T`); the identity
`x_N = P_N(n + S_N)` with `P_N`, `S_N` exact rationals from the word,
checked at 120 prefixes for each of nine seeds (0 mismatches), with
DIV\* separating the divergent-shaped templates (log_2 magnitude
51→110→234→487 and 285→622→1346→2829) from real convergent orbits
(bounded, final value below 1); and the card note's sanity face
(`h1_implies_div_check.py`: the depth-size bound
`2^d | x+1 ⟹ x ≥ 2^d − 1`, pd recurrence exhibited on real orbits, and
the contrapositive shape — bounded orbits' pd depths ending at the
cycle's, never tending to infinity).

## Consumed rows

[[g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1, fenced —
the hop identity only) for the bank direction; L527's own `D3`/pd
definitions ([[spine_potential/L527_g1_tower_kill/_index|L527]]);
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor
setting; [[g1_tower/L600_post_tape_universality/_index|L600]]'s LEMMA A
(the bank direction's positional criterion and its measured evidence).
The cylinder identity and the parity-vector bijection are classical
(Terras/Everett; Lagarias's 2-adic conjugacy) and are cited at
statement level, untranscribed. The 2-adic seed map is not merely
analogous to the classical conjugacy: by a machine-checked
identification (recorded on the dictionary page cited below),
**ν(w) is Bernstein's Φ(w) verbatim**, and TIF\* is
thereby **a slice of the open half of the Bernstein–Lagarias
Periodicity Conjecture** (eventually periodic word ⟺ rational seed):
TIF\* asserts non-integrality of `Φ` on the DIV\* ∧ H1 word class. The
dictionary page recording the identification is cited as inline code —
`math/spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/`
— pending its landing in-tree; the novelty seam is clean per its
primary-source pass, and no novelty is claimed for any component. The
prior-art pass is discharged with attribution: the ν series is verbatim
in Bernstein 1994, Bernstein–Lagarias 1996, and Rozier 2019; the
fleet-new content is the DIV*/H1 positional cut and the access-zero
composition.

## What this does NOT establish

Nothing about any divergent orbit, and nothing about L527's truth. It is
a reformulation plus a positionality analysis: it moves the fight to a
single non-positional input and says so. It is an equivalence, so it
must never be priced as a reduction; its value is that the
block/window/ledger machinery is gone and the target names its one
non-positional input.

## Current standing

Proved, tier 0 — author-recorded; one non-author within-chain pass, not
tier 1; the independent fresh-context adversarial pass is commissioned
(the standing verify docket). Reported as a genuine iff, never as a
reduction.

## Known consumers

- The prosecution of
  [[spine_potential/L527_g1_tower_kill/_index|L527]] steers on this
  row's iff as the statement of record.
- [[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
  — the door's re-aimed pinch puts integrality (tape-finiteness) on its
  R side; the lens consequence stays on the source lead
  ([[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/_index|tape_infinitude_form]]).
- The tail-consuming instrument record — its conditional targets TIF\*
  for terminating tapes.
- The Φ-conjugacy dictionary (its path is cited as inline code in the
  classical-contact prose above) — the ν = Φ identification.

## Roadmap

- [x] Statement, proof on the card, and runnable evidence minted from
  the door-facing lead (which now points here).
- [ ] Independent fresh-context adversarial verification
  (commissioned).
- [ ] Convert the Φ-dictionary inline-code citation to a labeled
  wikilink when the dictionary page lands in-tree.

**Next:**

1. The commissioned fresh-context verification pass.
2. The dictionary-link conversion at its landing.
