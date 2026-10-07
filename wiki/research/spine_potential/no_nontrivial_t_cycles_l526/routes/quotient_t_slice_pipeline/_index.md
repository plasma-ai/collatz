---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline
desc: |
  Open route: control the moving-target gcd quotient by forcing the
  collapsed representative to quotient zero at staircase-covered levels,
  kill the bounded exceptional t-slices by witness ladders, and close the
  finite Cond3-failing level set by exact scans -- the measured refinement
  of the s-unit ascent map's remainder legs. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T21:11:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/_index|evidence/]]: Evidence for the quotient/t-slice route: the independent exact
re-derivation of the quotient-zero table, the witness kills of the
j = 5 and j = 6 area-3 candidate slices, and the exact kill of the
j = 8 area-3 branch.

***

**Status: open.**

A researched approach to the remainder legs of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|the
s-unit ascent map]] (its moving-target gcd and certified-remainder links):
replace the unbounded "moving t" quotient by a three-way trichotomy whose
every branch is either measured at 100% or explicitly finite. Tier-0
throughout; every tier below is read from `wiki/lemmas.md`.

## Mechanism

For a defect-area-`a` word at convergent level `j`, the `(a+1)`-rung
staircase normalization applied to the collapsed representative forces
exactly one of three states:

1. **Quotient zero.** The collapsed representative satisfies `|C'| < |D|`,
   so the integer quotient `t'` vanishes and the configuration dies on the
   collapse identity alone. Measured by exact integer arithmetic (no
   floats): 100% of area-2 configurations at every level `5 <= j <= 8`
   (883,120/883,120 at `j = 8`) and 100% of area-3 configurations at
   `j = 7` land here.
2. **A bounded exceptional t-slice.** At the levels where the forcing
   leaves room, the residue of the staircase leaves `|t'| <= 17` at `j = 5`
   and `|t'| <= 3` at `j = 6` (area 3), with `v_2(t')` and `v_3(t')` known
   per slice. Each slice is a fixed-coefficient `(2a+3)`-term
   {2,3}-equation -- killable by the witness ladder, and small enough that
   Bajpai--Bennett-type effective bounds apply as an independent
   cross-check on merged subfamilies of at most five terms.
3. **A Cond3-failing level.** The staircase's cover condition (the Cond2
   shape one rung up) fails only on a set of levels argued FINITE by the
   effective-irrationality-measure tail shape (the EIM-tail argument of
   the L576 dossier, L576 open, transported onto
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], tier 1, read
   live). The one failing level in surveyed range, `j = 8` at area 3, is
   orbit-real (enrichment-invariant, `tmax ~ 2^148`) and closes by exact
   scan: 3.9e8 tests; the analogous scans at `j = 5, 6` already ran
   hit-free.

What this is NOT: a claim about unbounded area (the middle band stands
untouched), and NOT a uniform polynomial quotient bound -- that stronger
hope fails at `j = 8`, which is why the trichotomy carries an explicit
scan branch.

## The rank coordinate

The run-collapse form `rho(w) = SUM_{maximal 1-runs [i,i+r)} 2^{E_i}
3^{q-i-r} (3^r - 2^r) + SUM_{letters e_i >= 2} 3^{q-1-i} 2^{E_i}` (verified
exactly on 3000 random words, zero mismatches) exhibits rho as a signed
{2,3}-monomial sum of rank at most `#(letters >= 2) + 2 #(1-runs) ~ 3m` at
block count `m`. The true complexity coordinate for any S-unit or gcd
machinery on this ground is therefore `m`, never `K` -- this is the
interpolating COORDINATE that the two-defect stratum's recorded
obstruction (bounded area confined to `m >= L - 2` by Theorem M inside
[[theory/g0_cycles/L372_area1_shell/_index|L372]], tier 0) asks for, recorded
here as a coordinate, not as the missing mechanism.

## Mintable increment

The `K = 2` effective gcd template -- `gcd(3 + 2^b, 2^A - 9)` divides
`2^{|A-2b|} - 1` off a classified exceptional subtorus -- is a two-line
effective statement with its evidence scoped, and buys the statement
template ("effective off classified families") plus the first
bounded-K/moving-A staircase leg. Minting is the owning program's decision; this
route only poses it.

## Posed sub-problem

Prove the four-rung Cond3/SZ3 cover lemma against the measured tables
(cover conditions as inequalities in consecutive convergent denominators,
closed for large `j` by [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
tier 1). The pose's other two items -- witness-kill the `j = 5, 6`
exceptional slices and run the `j = 8` area-3 scan -- are closed below.
The route's former weakest joint -- the 100% forcing
resting on one implementation -- is discharged: an independent exact
enumeration (`evidence/quotient_zero_rederivation/`, built from this
entry and the corpus alone, no sight of the original code) reproduces
the table whole -- area-2 residuals `0/3,280`, `0/5,512`, `0/186,660`,
`0/883,120` at `j = 5..8`; area-3 residual/`t'`-bound `3,534 / 17` at
`j = 5`, `204 / 3` at `j = 6`, and `0 / 37,829,760` enumerated at
`j = 7` -- with one sharpening the re-derivation forces on the prose:
the exact divisibility census has ZERO hits, so no nonzero quotient
`t'` actually occurs anywhere in surveyed range; the `j = 5, 6` slices
are CANDIDATE slices (bounds `|t'| <= 17` resp. `<= 3` with their
`v_2/v_3` inventories in `candidate_slices.tsv`), not occurring
quotients. The `j = 6` candidate branch is CLOSED
(`evidence/j6_witness_kill/`): exhaustive re-enumeration reproduces all
187,408 signed three-unit configurations and exactly 204 candidate rows
(quotient-band histogram 169/20/15 at `|t| = 1, 2, 3`), zero
divisibility hits, and every candidate dies at the smallest rungs of
the 2/3-residue witness ladder -- 68 by mod 3, 20 by mod 2, 116 by
mod 4, ZERO survivors, no factoring of `D_6` consumed. The `j = 5`
candidate branch is CLOSED the same way
(`evidence/j5_witness_kill/`): a route-faithful exact re-enumeration
(D1 collapse only -- the D2 system applies only at `a_j = 1` levels and
`a_5 = 3`) reproduces all 85,280 signed three-seam configurations and
exactly the 3,534 candidate rows, zero divisibility hits, and every
candidate dies inside the bounded ladder `{2^e, 3^e}`, `e <= 4` --
1,067 by mod 2, 142 by mod 4, 118 by mod 8, 1,471 by mod 3, 410 by
mod 9, 290 by mod 27, 36 by mod 81, ZERO survivors, no factoring of
`D_5` consumed. Both bounded exceptional t-slices of the trichotomy
are therefore closed, and the `j = 8` area-3 branch is CLOSED the
same way (`evidence/j8_area3_kill/`): the exceptional-subtorus
classification is definition-first (each non-wrap move touches one
prefix height -- contributions add exactly; the wrap move is one
global rescaling; the earlier fixed-unit wrap identity is FALSE and
its falsification is preserved in the evidence), and the exact census
scans all 8*C(665,3) = 390,339,040 signed configurations --
388,578,112 non-wrap via an exact 2+1 lookup in 877,812 queries
(legitimate because all 1,328 signed increments are distinct mod
|D_8|), 1,760,928 wrap directly -- with ZERO divisibility survivors,
coverage counters summing to the full census, and 2,003 word-rebuild
comparisons mismatch-free. All three trichotomy branches are
closed in surveyed range; the route's remaining open leg is the
four-rung Cond3/SZ3 cover lemma against the measured tables. The
`j = 8` exceptional-subtorus classification is KILLED as a work
item: the branch it would classify is closed by the exact census
above (zero survivors in 390,339,040) and no charted map gap
consumes the classification; it reopens only if a live pose names
the `j = 8` exceptional subtori as consumed structure.

## Lens

Sign-site: `Delta > 0` cell selection plus the single-positive-term
structure of the cycle subsum
([[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]], tier 0, read
live). Twin answer: the pipeline quantifies over convergent cells on the
`Delta > 0` side only; the twin's realized 17-cycle is off-lattice at
`(7, 11)` and its cells sit on the excluded side, so the forcing never
speaks for it -- a decider, not a ghost-admitting scheme.
