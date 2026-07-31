---
name: spine_potential/L315_reaching_one_iff_kills/leads/tape_coordinate_spine
desc: |
  Open lead (reformulation, direction EQUIVALENT): the charter conjecture with
  no orbit quantifier anywhere. Every shell of L315's kernel-certified
  decomposition has an unrestricted parity-word form, so
  CollatzConjectureC <-> L526TapeForm /\ DivStarTapeForm, where the cycle
  shell says the only periodic parity words with a positive integral 2-adic
  seed are those of 1 and 2, and the divergence shell says no parity word
  whose cylinder scale diverges has a terminating 2-adic seed. The split form
  puts the G1 horn on H1 alone and the G2' horn on DIV* alone. All bridges
  are kernel-checked in the Collatz.L601 namespace; L315's own reshaping is
  untouched and no claim row moves. An equivalence, never a reduction: the
  mathematics of the 2-adic conjugacy is classical (Bernstein 1994,
  Bernstein-Lagarias 1996, Rozier 2019 -- attributed on L601's card, where nu
  is Bernstein's Phi), and no novelty is claimed for it; the fleet-new content
  is the kernel composition. Tier-0 lead material, author-recorded; the
  bridges are candidate proofs awaiting adversarial audit.
tags: []
sources: []
status: open
created: 2026-07-30T23:48:42Z
updated: 2026-07-30T23:52:34Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/tape_coordinate_spine

[[spine_potential/L315_reaching_one_iff_kills/leads/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/tape_coordinate_spine/evidence/_index|evidence/]]: Exact stdlib corroboration of the tape forms' content (never their
proofs, which are kernel declarations): the period-p <= 16 census of
the cycle equation on words returning exactly the positive integral
seeds {1, 2} with each admitting word verified to be its seed's own
parity word, the seed recurrence nu(tail w) = T(nu w) on its residue
face, and the two DIV* boundary words (all-even scale 2^-N, all-ones
scale diverging). main.py runs all checks and exits 0.

***

## Where it points

L315's decomposition states all three shells about *orbits*. Each has an
unrestricted parity-word form, so the whole charter conjecture can be stated
without an orbit quantifier:

    CollatzConjectureC  <->  L526TapeForm  /\  DivStarTapeForm

    (L526TapeForm)     for every periodic parity word w and every n >= 1 with
                       nu(w) = n, n is 1 or 2
    (DivStarTapeForm)  for every parity word w with DIV*(w), the 2-adic seed
                       nu(w) has infinitely many nonzero binary digits

and the divergence shell splits along the corpus's own horn partition into two
duals -- the G1 horn carrying H1 alone, the G2' horn carrying DIV* alone:

    DivStarTapeForm  <->  TIF*_min  /\  L528TapeForm

    (TIF*_min)      for every w with H1(w), nu(w) has infinitely many nonzero
                    binary digits
    (L528TapeForm)  for every w with DIV*(w) whose seed nu(w) terminates,
                    H1(w) holds

So the entire conjecture is an assertion about (i) which periodic words carry
integral seeds and (ii) whether seeds terminate on a word class defined by
depth or scale data alone. That is where the lead points: word-side tools can
be aimed at every shell, and no instrument aimed at a shell needs to supply an
orbit, a divergence premise, or a positivity premise.

## What it rests on

- [[spine_potential/L315_reaching_one_iff_kills/_index|L315]] (`proved | 2`,
  kernel `Collatz.L315.claim`, plus its existing row
  `noDivergentOrbit_iff_kills`) -- consumed whole and unmodified; the
  substitution replaces factors and reshapes nothing.
- [[g1_tower/L601_tape_infinitude_form/_index|L601]] (`proved | 0`, kernel
  `Collatz.L601.claim`) -- the tape bridge, author-recorded; the kernel
  rendering carries its own kernel warrant and inherits no tier from the row.
- [[spine_potential/L527_g1_tower_kill/_index|L527]]'s kernel rows
  `exists_isPd_iterate_ge` (pd recurrence) and `h1_iff_not_h2` (the horn
  partition).

The kernel bridges are priced at their statement rungs by six
author-recorded claims of record:
[[spine_potential/L684_tape_form_cycle_shell/_index|L684]] (L526 tape iff),
[[spine_potential/L685_tape_form_divergence_shell/_index|L685]] (L529 tape
iff), [[spine_potential/L686_tape_form_g2p_horn/_index|L686]] (L528 tape iff),
[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]] (the minimal
L527 tape iff),
[[spine_potential/L688_tape_form_horn_partition/_index|L688]] (the tape horn
partition), and
[[spine_potential/L689_tape_form_conjecture/_index|L689]] (the two-factor and
split charter tape forms). Their tiers are read live; none inherits L315's
tier.

Kernel declarations, every one with axiom set
`[propext, Classical.choice, Quot.sound]`:
`Collatz.L601.l526_iff_l526TapeForm`, `l529_iff_divStarTapeForm`,
`l528_iff_l528TapeForm`, `l527_iff_tifStarMinimal`, `divStarTapeForm_iff_horns`,
`collatzConjectureC_iff_tape_forms`, `collatzConjectureC_iff_tape_forms_split`.

## Scope, loud

1. **Equivalent, never a reduction.** Nothing here bears on the truth of L526,
   L527, L528, L529, or the conjecture.
2. **The TAPE coordinate, not the keyhole coordinate.** The seed `nu` is the
   2-adic conjugacy coordinate. Nothing here identifies it with the windowed
   coset-minimum coordinate, and no keyhole claim is made or implied.
3. **The mathematics is classical.** The conjugacy, the cylinder identity, the
   word/seed bijection, and the equivalence of the conjecture to `Phi`-side
   statements are in Bernstein 1994, Bernstein-Lagarias 1996 and Rozier 2019,
   attributed on L601's card. The cycle-side census is the classical
   short-period cycle census. No novelty is claimed for any of it.
4. **`1 <= n` in `L526TapeForm` is load-bearing**, not decoration: the all-even
   word is periodic with integral seed `0`, and L526's own domain is `1 <= n`.

## What would upgrade it

1. The whole-statement fidelity audit of L601's kernel statement (owed):
   until it lands, the tape rendering -- and anything read off it -- is
   author-recorded.
2. Independent whole-statement fidelity audits of the six bridge claims
   L684--L689, including both displayed forms on L689.
3. A word-side instrument that consumes one of the tape forms and could not
   have consumed the orbit form. That is the point of the reformulation and the
   only test of whether it earns its keep. Any such instrument must spend the
   Collatz \(+1\) at the cylinder-carry / seed-recurrence sign-site; the iff
   rows themselves license no kill.

## How to verify

The bridges are kernel declarations: `lake build` plus
`lake exe audit --emit`/`--check` in the tracked tree is the warrant. Numeric
corroboration of the statements' content (not their proofs) is staged with the
lead: the period-`p <= 16` census of the cycle equation on words returning
exactly the seeds `{1, 2}`; the seed recurrence `nu(tail w) = T(nu w)` on its
residue face; and the two DIV* boundaries (all-even word's scale `2^-N`,
all-ones word's scale diverging). `evidence/main.py` runs all of them and
exits 0.
