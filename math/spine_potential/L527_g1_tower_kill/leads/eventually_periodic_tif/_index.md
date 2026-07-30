---
name: spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif
desc: |
  Tier-0 record: TIF* holds outright on the eventually-periodic
  parity-word class, with no H1 hypothesis -- the divergent regime
  forces the 2-adic seed to be a NEGATIVE rational, which never
  terminates. Hence every TIF* counterexample word is aperiodic, and
  L568's exact-rational currency is empty on the class.
tags: []
sources: []
status: open
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/_index|evidence/]]: The periodic-point formula verified as a 2-adic identity at
several depths, DIV* iff 3^k > 2^p measured on six periodic words,
nu < 0 with nonzero high-band bits, the eventually-periodic formula
matched against the raw residue in 24 cases, and the bridge lead's
gcd-23 witness confirmed outside the DIV* class, with a
one-mutation scratch-copy audit.

***

**Status: open; tier 0 throughout.** The mathematics below is classical;
what is recorded here is its consequence for this corpus's tape route.

## Statement

Let `w` be an eventually periodic parity word: a prefix of length `L`,
then a period-`p` block carrying `k` ones. Then

1. `DIV*(w) ⟺ 3^k > 2^p`;
2. in that regime, with `D := 3^k − 2^p > 0`,

       ν(w) = −(2^L C_p + D·C_L) / (D·3^{O_L})  <  0,

   and for `L = 0` this reads `ν(w) = −C_p/D`;
3. a 2-adic integer has finitely many nonzero binary digits iff it is a
   **non-negative** rational integer
   ([[g1_tower/L601_tape_infinitude_form/_index|L601]]'s card), and a
   negative rational is not.

**Therefore `ν(w)` has infinitely many nonzero binary digits: TIF* holds
outright on the eventually-periodic class, with no `H1` hypothesis. Every
TIF* counterexample word is aperiodic.**

## Proof

(1) `P_N = 3^{O_N}/2^N ~ 2^{N(k·log₂3/p − 1)}`, so `P_N → ∞` iff
`3^k > 2^p`; if `3^k < 2^p` then `S_N ~ 2^{N(1 − k·log₂3/p)}` and
`P_N(1+S_N) = O(1)`, so `DIV*` fails.

(2) For a purely periodic word the 2-adic seed is a periodic point of
`T`, so `2^pν = 3^kν + C_p` and `ν = C_p/(2^p − 3^k) = −C_p/D`. With a
prefix, the cylinder identity `2^Lx_L = 3^{O_L}ν + C_L` and
`x_L = −C_p/D` give the displayed formula. `C_p > 0` for a nonzero period
and `C_L ≥ 0`, so `ν < 0`.

(3) is L601's card, cited not re-proved. ∎

## Consequence for the structured-numerator weld

[[g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s currency is
the 2-adic expansion of an **exact rational** `−b/D`; a word's tape is
such a rational exactly when the word is eventually periodic. By the
statement above, the `DIV* ∧ H1` class contains **no** eventually
periodic word. So L568's exact vocabulary and L601's target word class
are **disjoint**: no TIF* word's tape is literally an L568 coset object.
Only per-rung truncations can be — and
[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]
shows truncations carry no information. The two records close the weld
obligation from both sides.

## Classical-contact embargo

The classification of eventually periodic parity vectors by rational
2-adic points, and the sign argument that the divergent regime yields a
negative fixed point, is classical (Lagarias 1985; Bernstein 1994;
Bernstein–Lagarias 1996). **No novelty is claimed for (1)–(3).** The
corpus-local content is the disjointness consequence, which the tape
route needed and did not have.

## Kill tests

1. **Twin:** the argument is a sign computation on `ν` and transports to
   the `3n−1` twin with the twin's own conductor; it asserts no sign
   force, so the twin answer is not a refutation.
2. **Creature:** objects are `C_p`, `C_L`, `D = 3^k − 2^p`, `ν` — live
   carriers of L601 and L337; no new creature.
3. **Scope:** the record excludes eventually periodic words from the
   TIF* class. It does **not** bound anything on the aperiodic class,
   and it must never be cited as progress toward TIF* itself.

## Evidence

`evidence/main.py` runs `periodic_tif.py` beside it (5 exit-determining
checks: the periodic-point formula as an exact 2-adic identity at depths
through 80 bits, `DIV* ⟺ 3^k > 2^p` on six periodic words, `ν < 0` with a
nonzero bit in every high band checked, the eventually-periodic formula
against the raw residue in 24 prefix cases, and the bridge lead's gcd-23
witness word confirmed **outside** the `DIV*` class —
`P_N(1+S_N) = 0.0098`, flat). `evidence/mutation_audit.py` plants a
wrong-sign conductor on a scratch copy and requires it to exit nonzero at
the named check.

## Owner's grade (the front that owns this ladder)

**ADOPTED — note grade, rank 4 of this intake.** TIF\* on the
eventually-periodic class is classical and holds outright; the record's
scope clause is carried into this grade verbatim: the record excludes
eventually periodic words from the TIF\* class — "It does **not** bound
anything on the aperiodic class, and it must never be cited as progress
toward TIF\* itself." The value adopted is exactly the novelty framing
the record fixes: any TIF\* fragment on a named word class must be
beyond eventually-periodic to count — the framing the
[[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
lead's novelty note already leans on. Tier 0.
