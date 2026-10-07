---
name: theory/g1_tower/L601_tape_infinitude_form
desc: |
  L601 (the tape-infinitude form): L527 with the block machinery
  removed — divergence is the word condition DIV*, and L527 is
  equivalent to TIF*: every parity word with DIV* and H1 has a 2-adic
  seed ν(w) with infinitely many nonzero bits. The one non-positional
  input is integrality of ν(w) = Bernstein's Φ(w); TIF* slices the
  open half of Lagarias's Periodicity Conjecture. A card note: H1
  alone forces x_N → ∞ — DIV* is redundant. Equivalent formulation,
  never a reduction. Map: T.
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
lean: Collatz.L601.claim
depends_on: [L527, L529, L577, L379]
created: 2026-07-30T05:50:00Z
updated: 2026-10-07T22:39:55Z
---

# theory/g1_tower/L601_tape_infinitude_form

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L601_tape_infinitude_form/evidence/_index|evidence/]]: Exact checks for the tape-infinitude form: the affine cylinder
lifts realize their words under T with residue bit-tallies as
tabled, the identity x_N = P_N(n + S_N) holds exactly at 120
prefixes for nine seeds with DIV* separating divergent-shaped
templates from real convergent orbits, and the card note's
H1-forces-divergence sanity face.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the kill
program this row's iff re-poses]].

## Significance

L527 with the block machinery removed: divergence and H1 are
positional in full, so the kill target is exactly TIF* — the single
non-positional input in the problem is integrality of `ν(w)`. The
prosecution of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
steers on this row's iff as its statement of record. `ν(w)` is
Bernstein's `Φ(w)` verbatim (the classical-contact prose below), so
TIF* is a slice of the open half of Lagarias's Periodicity Conjecture
(stated in Bernstein–Lagarias 1996). An equivalence, never a reduction:
nothing here prices the fight down — it names where the fight is.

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
   ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
   fenced to the hop identity) rearranges exactly — inline,
   on this card, from the hop identity alone:
   `m' 2^{d'+g} = 3^d m + 2^g − 1 ≤ 2^{d'+g} m` is
   `m' ≤ m ⟺ (2^{d'+g} − 3^d)m ≥ 2^g − 1`. So for `m ≥ 2^g − 1` the
   direction is `sign(2^{d'+g} − 3^d)` (if `2^{d'+g} > 3^d` the
   integer `2^{d'+g} − 3^d ≥ 1` makes the left side `≥ m`; if
   `2^{d'+g} < 3^d` the left side is negative, so `m' > m`
   unconditionally in `m`; equality of the powers is impossible for
   `d ≥ 1`) — positional, since `d`, `g`, `d'` are run lengths of the
   word. (L600's LEMMA A carries the same criterion with a measured
   census — agreement at all 1,781,129 anchor hops over seeds
   `1 ≤ n < 100000`, 0 exceptions; a bare-id corroborating read,
   never consumed: the derivation above stands on THEOREM U alone.)
   **Therefore the door's regime, the regime/exit classification, the
   exit type and the stretch length are positional.**
3. **Divergence.** `x_N = P_N(n + S_N)` exactly, and `P_N`, `S_N` are
   positional, so `x_N → ∞ ⟺ P_N(1+S_N) → ∞ =: DIV*(w)` — the two sides
   differ by the fixed factor `n`. **Therefore divergence is
   positional**, in the kernel's own sense ([[theory/spine_potential/L529_no_divergent_orbit/_index|L529 supplies the kernel divergence predicate `Collatz.L529.DivergentOrbit`, `Tendsto … atTop atTop`, i.e. `x_N → ∞`, that DIV* is measured against]], and `Collatz.L527.statement` consumes it).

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

**Convention on pd-free words.** `WordH1(w)` uses the literal
implication-form quantifiers
`∀ V, ∃ K, ∀ k ≥ K, WordIsPd w k → V < runDepth w k`; consequently it
is vacuously true when pd positions are eventually absent. This differs
from a recurrence-presupposing reading of "tends to infinity along pd
times." TIF\* deliberately uses the vacuous reading on every Boolean
stream. The choice cannot change TIF\*'s truth: a violation of its
finite-support conclusion yields a natural realizer, and the
realized-word transfer pins recover L527, where pd times recur. That
assurance is itself a kernel theorem, not prose: the implication-form
and recurrence-presupposing readings define the same TIF\*
(`Collatz.L601.tifStar_iff_recurrent`, with `l527_iff_tifStarRecurrent`
carrying L527 across), and the vacuity boundary is rigid — a word whose
pd positions are eventually absent has none at all
(`eventually_not_wordIsPd_iff`).

The vacuous class is material inside TIF\*'s actual hypothesis domain, not
only a truth-table edge. For each binary stream `b`, put
`L_m = 16·4^m + b_m` and
`w_b = 1^{L_0}0 1^{L_1}0 1^{L_2}0⋯`. Every position in block `m` is
defeated by the next run:
`3d(k+j) ≥ 192·4^m > 80·4^m+7 ≥ 3d(k)+2j`; hence there are no pd
positions and `WordH1(w_b)` is vacuous with `K=0`. Zeros are at least 17
positions apart, so at `N=17q+r`, `0≤r<17`,
`P_N ≥ (3^16/2^17)^q(3/2)^r → ∞`; thus every `w_b` has DIV\*. Its run
lengths recover `b`, making `b ↦ w_b` injective and the stratum
continuum-sized. The full proof, exact gating evidence (one firing
mutation, on the separation family — coverage labeled on the evidence
page), and Lean pins are the
[[research/g1_tower/tape_infinitude_form_l601/leads/pdfree_vacuity_stratum/_index|pdfree_vacuity_stratum]]
source. The stratum is also HARMLESS: no eventually-pd-free word is
realized, so TIF\*'s conclusion holds on all of it unconditionally
(`wB_not_hasFiniteBinarySupport`) — the
[[research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness/_index|convention_inertness]]
companion carries that half.

## On natural realizers H1 implies DIV*; TIF* localizes finite support

Card note — tier 0, author-recorded; rung `Proved` on the math-layer
ladder, not tier 1.

**NATURAL-REALIZER NOTE. H1 IMPLIES DIV\* — the hypothesis pair collapses
after localization, and the divergence premise is redundant in the statement
of record.** Let `n` have a `T`-orbit satisfying H1. Then `x_N → ∞`, i.e.
`DIV*(w)` holds.
No positivity hypothesis is needed: `n = 0` fails H1 outright (its
orbit is constant, position 0 is pd, and its depth `v_2(1) = 0`, so H1
dies at `V = 0`).

*Proof.* (i) Fix `V`. H1 gives `K` past which every pd time `k ≥ K` has
`v_2(x_k+1) > V`; pd times recur beyond every index
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s kernel row
`exists_isPd_iterate_ge`), so such a `k` exists, and `2^{V+1} | x_k + 1`
with `x_k + 1 ≥ 1` forces `x_k ≥ 2^{V+1} − 1`. Hence the orbit is
unbounded. (ii) A revisited orbit value `x_i = x_j`, `i < j`, confines
the whole orbit to `{x_0, …, x_{j−1}}`, so the orbit would be bounded,
contradicting (i); hence `k ↦ x_k` is injective, and an injective
sequence `Z_{≥0} → Z_{≥0}` tends to infinity. ∎

This is **not** the arbitrary-word implication `WordH1(w) → DivStar(w)`.
The pd-free word
`1^1 0^6 1^6 0^{36} 1^{36} 0^{216}⋯` has vacuous `WordH1` but fails
DIV\*; the durable stratum lead proves that separation. The theorem just
proved is on natural realizers. The passage back to unrestricted TIF\* is a
separate finite-support localization: a word falsifying TIF\*'s conclusion
has natural seed and hence lies on that slice.

**Consequences.** `L527 ⟺ no T-orbit satisfies H1` — both the
"divergent" and the "positive" qualifiers are redundant. And the
reduction reaches TIF\* itself, not only the integer slice: TIF\*'s
hypothesis pair `DIV* ∧ H1` may be replaced by `H1` outright — TIF\* is
equivalent to the H1-alone form

    ∀ w, H1(w) → ν(w) has infinitely many nonzero binary digits,

kernel-pinned as `Collatz.L601.l527_iff_tifStarMinimal`. The H1-alone
form implies TIF\* by dropping a hypothesis; the converse direction is
exactly where the natural-realizer theorem above is spent — a word with
`H1(w)` and terminating seed is realized by a natural number, whose
orbit satisfies H1 by positionality, so DIV\*(w) follows and TIF\*
applies. This statement-level equivalence must not be read as the false
pointwise arbitrary-word implication `WordH1(w) → DIV*(w)`.
For the two-completion lens: the archimedean leg is not merely implied
by the 2-adic side — it can be deleted from the statement, and the
archimedean input is spent once, inside the boundedness step of the
proof above.

## Why this is the right minimal form

The record-increment design (the rank-1 door's obstruction record)
sought an additive per-exit ledger whose "access" term
`I_J = Σ_{k∈J} η_k` counts newly exposed inverse-cylinder bits —
equivalently, the 1-bits of the seed inside a block. Post-tape
universality ([[theory/g1_tower/L600_post_tape_universality/_index|L600]], the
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

At every tabulated prefix the `3^{O_N}` over `2^N` margin grows, the
evidence's DIV\* magnitudes rise throughout the table, and the cylinder
residue's bitlength tracks `N` while its 1-bit count tracks `N/2` — the
residue pays access at density ≈ 1/2 throughout the table. Scope, loud:
the table is finite evidence — it exhibits the shape and proves nothing
about the infinite expansion; that such a seed's expansion NEVER
terminates on the DIV\* ∧ H1 class is exactly TIF\*, the open target,
not a finding of this card. Each lift was verified to realize its word
by iterating `T` from it.

## A remark on the naive form of the divergence condition

The condition `3^{O_N}/2^N → ∞` alone is *sufficient* for divergence
but not necessary as a word condition: an abstract word with `P_N`
bounded has `S_N ≥ O_N/(3 sup P)` growing linearly, so `P_N(1+S_N)` can
still tend to infinity (at most linearly, which forces
`O_N/N → 1/log_2 3`). Exact witness: `O_N = min{o : 3^o ≥ 2^N}`,
`ω_{N−1} = O_N − O_{N−1}` has `1 ≤ P_N < 3` while every odd
contribution to `S_N` is `1/(2P_{k+1}) > 1/6` and `O_N ≥ N/2`, so
`P_N(1+S_N) ≥ 1 + N/12 → ∞`. This is a word, not an exhibited integer
orbit — no divergent positive integer orbit is asserted, here or
anywhere on this card. The exact positional condition is DIV\*, and
using it is what removes any class restriction. Any instrument stated
against the naive form silently excludes the linear-growth corner.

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
cycle's, never tending to infinity). The template check's bit tallies
are finite evidence and its output says so — no infinite behavior is
claimed by any evidence run. `evidence/verify/` preserves the
adversarial pass's two independent legs runnable, with exact bounded
rerun commands on its README: a closed-formula cylinder/boundary
reproduction whose linear-corner leg checks the naive-form witness
exactly, and the H1-weakening fence witness (unbounded pd depths with
recurrent depth 2: DIV\* holds, H1 fails — "unbounded" cannot replace
H1 in the iff).

## Consumed rows

[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1,
fenced — the hop identity only) for the bank direction;
L527's own `D3`/pd definitions
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]);
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor
setting. The bank-direction criterion is derived inline on this card
from THEOREM U (the positionality inventory, item 2); L600's LEMMA A,
which carries the same criterion with its measured census, is read as
bare-id corroboration only — never consumed, and no edge is declared.
The cylinder identity and the parity-vector bijection are classical
(Terras/Everett; Lagarias's 2-adic conjugacy) and are cited at
statement level, untranscribed. The 2-adic seed map is not merely
analogous to the classical conjugacy: by a machine-checked
identification (recorded on the dictionary page cited below),
**ν(w) is [[../library/bernstein_1994_noniterative_2adic/_index|Bernstein's Φ(w) (1994 card: defining expansion, claims checked; proofs not verified)]] verbatim**, and TIF\* is thereby **a slice of the open half of the Periodicity Conjecture `Φ(Q ∩ Z_2) = Q ∩ Z_2`, proposed by Lagarias (1985) and stated on page 3 of [[../library/bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias 1996 (card: conjugacy displays (1.4)–(1.6) and Appendix A isometry, claims checked; proofs not verified)]]** (eventually periodic word ⟺ rational seed; the inclusion `Φ(Q ∩ Z_2) ⊆ Q ∩ Z_2` is the known half):
TIF\* asserts non-integrality of `Φ` on the DIV\* ∧ H1 word class. The
identification is recorded on
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|the dictionary page]];
the novelty seam is clean per its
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

Proved, tier 0 — author-recorded. An independent fresh-context
adversarial pass adjudicated the pre-repair card refuted-as-stated on
two defects, both repaired here: (1) the positionality inventory
consumed L600's LEMMA A while L600's own pinned statement fell in the
same batch — the bank criterion is derived inline from THEOREM U
(the reviewer's offered repair shape; inline chosen over repointing, so
this row stands free of L600's standing) and the L600 census is read
as bare-id corroboration only, the declared edge dropped; (2) the
template note and `tape_infinitude.py` asserted infinite
nontermination and one-bit density "in full, forever" from five
tabulated prefixes — both are rescoped to the finite table, and the
evidence's rational-to-float displays are replaced by exact integer
displays and asserted checks. The pass independently re-derived and
confirmed the core ν/DIV\*/H1 proposition, its converse, the
no-class-restriction TIF\* formulation, the boundary cases, the exact
sandwich, the naive-form fence (with the exact linear-corner witness
added to the card), and the H1⇒DIV\* note in its original integer-slice form — those
stand at full strength, unweakened. (The note has since been
strengthened on the card to the hypothesis-pair collapse reaching
TIF\* itself; the strengthened form is author-recorded and its
re-verification is owed with the card's.) The repaired card is author-recorded — not tier
1; its re-verification is owed. The pass's harness legs are preserved
runnable under `evidence/verify/`. Reported as a genuine iff, never as
a reduction. A kernel rendering of this row's equivalence exists at
`Collatz.L601.claim` (author-recorded; the whole-statement fidelity
audit is owed), with the card note and the DIV\*-free form of TIF\*
kernel-checked alongside it as
`Collatz.L601.divergentOrbit_of_pdDepths` and
`Collatz.L601.l527_iff_tifStarMinimal`.

## Known consumers

- The prosecution of
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] steers on this
  row's iff as the statement of record.
- [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  — the door's re-aimed pinch puts integrality (tape-finiteness) on its
  R side; the lens consequence stays on the source lead
  ([[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]).
- The tail-consuming instrument record — its conditional targets TIF\*
  for terminating tapes.
- The Φ-conjugacy dictionary
  ([[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|phi_conjugacy_dictionary]],
  linked in the classical-contact prose above) — the ν = Φ
  identification.
- [[theory/spine_potential/L688_tape_form_horn_partition/_index|L688]] and
  [[theory/spine_potential/L689_tape_form_conjecture/_index|L689]] — they
  consume tape predicates and theorems of this row's kernel namespace that
  this card does not define or state: `DivStarTapeForm`, `L528TapeForm`,
  `L526TapeForm` and `TIFStarMinimal` (the H1-alone form above), with
  `Collatz.L601.divStarTapeForm_iff_horns`,
  `Collatz.L601.collatzConjectureC_iff_tape_forms` and its `_split`
  variant, all in
  `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean`; those
  declarations are read there, not on this card.

## Roadmap

- [x] Statement, proof on the card, and runnable evidence minted from
  the door-facing lead (which now points here).
- [x] Independent fresh-context adversarial pass — pre-repair card
  adjudicated refuted-as-stated (the L600 batch edge; the
  finite-template overclaim); repaired by inlining the bank criterion
  from THEOREM U and dropping the L600 edge, and by rescoping the
  template note and the evidence scripts to the finite table (exact
  displays, asserted checks); the pass's harness legs adopted under
  `evidence/verify/`. The core proposition and the H1 note survived
  at full strength.
- [ ] Independent fresh-context re-verification of the repaired card
  and the two convention studies (`pdfree_vacuity_stratum` and
  `convention_inertness` — both author-recorded).
- [ ] Non-author whole-statement fidelity audit of this card and
  `Collatz.L601.claim`, including the disclosure surfaces and an
  axiom-audit rerun. The kernel's `Statement.lean` conventions
  describe both `VacuityFamily.lean` and the parallel
  `PdFreeStratum.lean`/`VacuityHarmless.lean` witnesses. The audit
  must read those actual modules and the per-carrier pins in
  `Fidelity.lean`, with no author contact. Their presence does not
  itself establish whole-statement fidelity or change the row's tier.
- [x] Convert the Φ-dictionary inline-code citation to a labeled
  wikilink at the dictionary page's landing in-tree.

**Next:**

1. Re-verification of the repaired card and the two convention studies.

## Research

The [[research/g1_tower/tape_infinitude_form_l601/_index|research collection]]
holds the approaches associated with this claim. The
[[research/verification_obligations|verification inventory]] records the exact
scope still needed for the repaired statement and its kernel rendering.
