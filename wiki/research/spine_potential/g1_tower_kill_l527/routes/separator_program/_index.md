---
name: research/spine_potential/g1_tower_kill_l527/routes/separator_program
desc: |
  The separator route to L527: any language S over parity words
  containing W_{DIV*&H1} and disjoint from the integer words
  Q(Z>=0) yields L527 in two lines through L601. Walls pin S's
  lawful classes (integer-sloped counter/cost automata;
  moving-modulus 2-adic congruence families), three candidate
  lemmas place both sides outside omega-regularity, and the
  opening dichotomy — omega-regular inseparability versus
  separability (L527) — is machine-testable against a stated
  kill harness. Lead language.
tags: []
sources: []
status: open
created: 2026-07-31T06:10:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/routes/separator_program

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/separator_program/evidence/_index|evidence/]]: Exact-integer probe of the window-local normal form: NF1/NF2 and
the L577(E) consistency checks over the certified shortcut orbits of
seeds 3001-6000 (2,000 steps each), plus the exhaustive connector
gadget check, zero exceptions; stdlib only, exit 0 = green.

***

**Status: open. Tier 0 — candidate proofs on their own chain; nothing here
is a claim of record.** Consumed at live tiers:
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (proved, tier 0 — the
cylinder dictionary and TIF*), [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
(tier 0 — the grammar's vocabulary),
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] (proved, tier 0),
[[theory/models_computation/L114_carry_language_nonregular/_index|L114]] and
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69]] (proved, tier 0),
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]] (tier 1),
the walls of
[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|descriptive_axis_wall]].

## The route

Write `INT := Q(Z≥0)` for the parity words of nonnegative integers (the
Bernstein–Lagarias conjugacy; by L601, `w ∈ INT` iff the lift bits are
eventually zero iff `ν(w) ∈ Z≥0`) and `W_{DIV*∧H1}` for the shell's word
class (H1 in the TENDING form only).

> **The separator statement.** Exhibit `S ⊆ {0,1}^ω` with
> (S1) `W_{DIV*∧H1} ⊆ S` and (S2) `S ∩ INT = ∅`. Then no integer word
> satisfies DIV*∧H1, which is L527 (two lines through L601 and its
> card's note that H1 forces DIV* on the integer slice).

Any S works for the implication; the route is to take S in a class where
(S2) becomes a uniform family of per-integer facts — a reload law with an
automaton event ("every positive integer orbit infinitely often does X",
X read by the complement automaton).

## The class walls (what S cannot be)

- Not prefix/window-determined: L600 realizes every finite window on
  integer orbits — a window-read S violates (S2).
- Not a finite-V clearance shape: the fixed-V slices `CG(V)` contain
  ultimately periodic words (`(1^d 0^g)^ω` has every anchor pd at
  constant `Q = 3d − 2g` by L577(C)'s fixed point) — the grammar's
  demand lives entirely in the threshold quantifier.
- Not descriptive: the residual cell has a computable member
  (descriptive_axis_wall (W3)) and integer words are computable — no
  complexity/dimension/randomness class separates.
- Not a fixed carry budget: L114.

Surviving classes, named: **(α)** integer-sloped counter/cost automata in
the clearance currency (weights 3 and 2 on runs and elapsed time —
L577's own integers; the proved reload laws sit one rung below: L579(iv)'s
exit event has the one-counter irrational-slope predicate
`2^{d′+g} > 3^d`); **(β)** moving-modulus 2-adic congruence families
(events on the cylinder residues `R_N`).

## Placement lemmas (candidate proofs, own chain)

- **Lemma A (AP-residual).** Every finite prefix `p` (length N, `O_p`
  ones) has `p^{-1}INT` = the words of the arithmetic progression
  `y_p + 3^{O_p}·k`, `y_p = T^N(R_p)`; distinct `(y_p, O_p)` give
  distinct residuals, and `1^n` realizes every `O = n` — so INT has
  infinitely many residuals and is not ω-regular. Corollaries: no
  finite-state transducer computes `w ↦ η`; a j-bit truncation of the
  carry transducer is exact for `j − O(1)` letters and blind after, so
  the truncation hierarchy is realized on integer orbits at every level
  (the automaton wall and L600's window wall are one wall).
- **Lemma B.** `W_{H1}` is nonempty (the saturation word) and contains
  no ultimately periodic word (bounded depths force scores → −∞, pd
  everywhere, bounded pd depths), hence is not ω-regular. Its exact
  automata class is a named sandwich: `W_{H1}` = (pd linear
  comparisons, positional on anchors by L577's closed form) + (a
  `liminf → ∞` acceptance); each half separately sits in a decidable
  class — the comparisons in ω-Parikh territory, the acceptance in
  WMSO+U/max-automata, the ONE acceptance family that natively speaks
  the TENDING quantifier (the liminf acceptance IS the tending form) —
  while their free combination is undecidable-classed (MSO+U).
  Naming, corrected against print: the family that natively speaks
  TENDING is the ωS/S-formulas class (Bojańczyk–Colcombet — the
  S-condition demands counter values before resets tend to infinity,
  with BS-satisfiability over (ω,<) decidable); WMSO+U =
  deterministic max-automata sits inside BC(Σ⁰₂) and cannot express
  TENDING at all (Bojańczyk's Lemma 5.3 with the Π⁰₃ address below).
  The claim-sized foreign question, in its repaired form, is the
  join-decidability question of the normal-form section below.
  The one structural positive stands: covering monotonicity (a
  Q-witness for an anchor witnesses every intermediate anchor, so
  witness obligations are interval-structured).
- **Lemma C (slaved input).** On a word whose lift bits vanish from
  `N₀`, the input is generated by the carry state
  (`ω_N = parity(t_N)`) and the machine restricted to that fiber is the
  shortcut map on Z₂ started at the integer `R_{N₀}` — so
  product-emptiness formulations are L527 verbatim, with no
  compression: the separator shape, where the automaton holds one side
  and arithmetic pays the other, is the only lawful automata-shaped
  carrier found. The same lemma reclassifies the target: an
  eventually-zero lift-bit tail is a synchronization (fixed-point)
  structure of the carry dynamics, not a digit coincidence —
  genericity-based digit theorems aim at the wrong enemy.

Ambient decidability ceilings (why the route ends in a proof, never a
decision procedure): MSO+U over (N,<) is undecidable
(Bojańczyk–Parys–Toruńczyk, STACS 2016); `⟨N, +, V₂, V₃⟩` is undecidable
(Villemaire, Theor. Comput. Sci. 106 (1992)).

## First probe and the kill harness

Opening dichotomy at the cheapest class: attempt (i) a candidate
ω-regular or one-Z-counter S from the two named seeds
(clearance-currency counter events; deficit-slope congruence events),
run against the harness — accept the saturation word, the c-sweep
words, the de Bruijn-gap staircase, the near-critical staircases;
reject every word of the integer census (any integer accept kills the
candidate); and (ii) the ω-regular inseparability proof — either
outcome files: inseparability is a permanent wall subsuming the
finite-window and finite-V kills in one statement; separability is the
kill. Foreign technology for separator construction: regular
separability via inductive invariants / ideal decompositions
(Czerwiński–Lasota, LICS 2017; the WSTS line, CONCUR 2018 — the WQO
hypothesis fails here, the construction discipline transfers).

**Scoping of the ω-regular opening: both halves are H2-entangled.**
Büchi acceptance is inherently infinitely-often, TENDING is Π⁰₃, and
an inseparability witness needs uncertified integers with
infinitely-often deep runs — H2-side objects; pumping is sterile at
this stratum (supercritical periods force negative seeds — the
eventually-periodic exclusion above). The cheap harness run is still
owed, but its expected verdict is UNDECIDED-in-principle rather than
either dichotomy horn; the load-bearing stratum for the program is
the counter/Parikh one, where the printed shelf now reaches:
ω-regular separability of Büchi VASS languages is decidable
(STACS 2023 — and its inseparability-witness discipline is the wall
half's template); separability of Parikh automata is decidable
(ICALP 2017) while the visibly-one-counter analog is undecidable;
the ambient ω-Parikh theory is printed (FSTTCS 2022; its
blind-counter variant is the class-(α) vocabulary above); and the
WSTS corollary — if the two sides land in one WSTS class,
separability comes free of disjointness — names the placement grail.

## The window-local normal form and the acceptance stratum

Sharpenings of Lemma B — candidate proofs on their own chain, tier 0;
probe record under
[[research/spine_potential/g1_tower_kill_l527/routes/separator_program/evidence/_index|evidence/]].

- **Window-local normal form (NF1/NF2).** An infinite anchor set P is
  exactly the pd set iff per consecutive window `(p_k, p_{k+1})`: the
  score is weakly decreasing along P, and every interior anchor's
  score lies strictly below the RIGHT endpoint's — the non-pd witness
  can always be taken to be the next pd anchor. The clearance at pd
  anchors collapses to the consecutive-pair functional
  `u_k = 3d_{p_{k+1}} − 2(ρ_{p_{k+1}} − e(p_k))`, and H1 ⟺ u_k → ∞
  (L577(E) with the canonical witness). All comparisons live in
  disjoint consecutive windows: the pd layer is ONE Z-counter,
  window-reset, sign-tested, nesting depth 1. Exact-integer record:
  zero exceptions over the retained probe's 1,449,720 windows (seeds
  3001–6000, 2,000 steps; evidence/window_normal_form_probe.py), of
  which 1,410,665 lie on the trivial 1 ↔ 2 cycle, where the checks
  hold automatically, with 3,524 interior anchors in all; a further
  2,958,170 windows on a disjoint seed range are recorded without a
  retained probe.
- **`W_{H1}` is Π⁰₃-complete (candidate).** Hardness via a
  ±1-depth-walk gadget through the normal form (all 9,330 bounded
  gadget tuples machine-verified); consequence: no logic compiling to
  BC(Σ⁰₂) — WMSO+U included, however atom-extended within the
  deterministic compilation — defines `W_{H1}`; the acceptance stratum
  is FORCED to the nondeterministic ωS level, and ωS reaches Π⁰₃
  exactly: the sandwich is topologically tight at the acceptance half.
- **The S/B dictionary.** H1-tending = the printed S-condition; the H2
  shape = nondeterministic B-selection (Bojańczyk's own separating
  language verbatim); the complement of ωS is ωB exactly as the horns
  are negation-dual in the shell.
- **The join-decidability question (claim-sized, the repaired pose).**
  Is emptiness decidable for nondeterministic ω-automata with (a) a
  Büchi layer (pd-anchor recurrence, L577(F) — unconditional, no
  H1/H2 discrimination), (b) one window-reset sign-tested Z-counter,
  and (c) an S (tending) acceptance on the window functional `u_k`?
  Unclaimed between four decidable printed neighbors (ω-pushdown
  emptiness; ωBS emptiness; Büchi-plus-stack-unboundedness pushdown
  games, EXPTIME-complete; reset-Parikh-Büchi emptiness, coNP) and
  reached by no printed wall: the Bès dichotomy kills only free
  SET-variable cardinality atoms (the anchored positional comparison
  threads it), Klaedtke–Rueß needs quantified-set cardinalities,
  MSO+U's undecidability spends infinite-set quantification, and
  ω-Parikh safety/co-Büchi constraints are global, not windowed.
  Either outcome files: decidable makes the inclusion `W_{H1} ⊆ S`
  mechanical for every ω-regular/reset-PBA candidate separator;
  undecidable is the sharpest wall this lemma can hold. First
  increment: pin the window language's one-counter class; ω-iterate
  with Büchi only; then the u_k-as-opening-counter-value reduction
  against the pushdown-game unboundedness analysis (the liminf
  variant on excursion runs).
- **Usable-now envelope.** `W⁺ := [pd-certified ∧ next-pd-depth → ∞]
  ⊇ W_{H1}` has a bare printed S-condition acceptance (the Z-form u_k
  relaxed to its ℕ-majorant `3d_{p_{k+1}}`) — (S1)-necessity tests run
  against W⁺ once the pd layer is handled; the Z-form-vs-ℕ-counter
  gap is the one named obligation between the compilation and print.
- **Posing fence.** Any variant freeing the anchored comparison onto
  set variables (`|X|` vs `|Y|` style) is print-dead (the Bès
  dichotomy: every cardinality relation not definable in (N,<) makes
  WMSO(N,<,R) undecidable); poses stay anchored, one base at a time.

Everything in this section is capped (the chart's design law): the
counter/automatic stratum never carries the kill alone; the
composition partner is the ν(w)-integrality layer at (S2), where the
+1 enters as the Mersenne carry of the hop identity.

## Fences

1. H1 enters ONLY in the TENDING form (the shell's do-not-weaken
   warning); an S built over merely-unbounded clearances carries the
   H2-OVERLAP flag and registers on L528's side.
2. Nothing here bounds any orbit or closes any cell; the placement
   lemmas are walls and dictionaries, not demand laws.
3. The route consumes the threshold quantifier, never grammar shape
   (the CG collapse binds).

## Assessment

The route is claim-sized: one opening dichotomy — ω-regular
inseparability of `W_{DIV*∧H1}` from INT (a permanent wall subsuming
the finite-window and finite-V kills in one statement) versus
separability (L527 in two lines through
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]) — and it carries a
machine-testable criterion, the stated kill harness (accept the
saturation word, the c-sweep words, the staircases; reject every word
of the integer census). Either outcome files; the class walls and
placement lemmas ride as candidate proofs on their own chain, tier 0.
