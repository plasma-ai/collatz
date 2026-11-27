---
name: theory/spine_potential/L607_transducer_carry_sustainability
desc: |
  L607 (carry sustainability on the halving machine): the exact
  restatement of L527's kill demand as terminal-carry accounting on
  the base-3/2 halving machine — divergence is exactly the deficit
  tending to infinity, and L527 is equivalent to: no positive orbit
  has both an H1-TENDING printed schedule (L577(E) form) and deficit
  tending to infinity. With the mean pin, the height-fenced 11-ban,
  and the realized-side laws through the thin-set (G3) structure, as
  recorded on the working lead. Map: T.
tags: []
sources: []
id: L607
statement: |
  On the base-3/2 halving machine (canonical AFS tape,
  least-significant digit first; realizer per L606), let `x_0, x_1, ...` be
  a positive shortcut orbit, `O(t)` the count of odd source indices
  below `t`, and at the `i`-th even pass let `c_i in {1,2}` be the
  doubling terminal carry at the unique canonical accepting split,
  with offset `delta_i = len ⟨c_i⟩ in {1,2}`. Then, exactly:
  `ell(x_t) = ell(x_0) + O(t) − sum_{i <= E(t)} delta_i`, and with
  the two-sided scale bound `log_r(x) − log_r 2 <= ell(x) <=
  log_r(x) + 1` (`r = 3/2`), the orbit diverges (kernel sense) iff
  the terminal-carry deficit `Delta(t) = O(t) − sum_{i <= E(t)}
  delta_i` tends to infinity. Consequently L527 is EQUIVALENT to: no
  positive integer orbit has both its printed schedule satisfying H1
  in L577(E)'s TENDING form and `Delta(t) -> infinity`. An
  equivalence, never a reduction. Machine-side structure, as
  corrected: on every DIVERGENT orbit the mean offset satisfies
  `A_N -> log_r 2` (the divergence hypothesis is necessary — the
  terminal cycle's tail has `A_N -> 1` — so no mean-offset band at
  any window scale contradicts the deficit demand);
  consecutive-halving offsets `1,1` occur, over all positive orbits and heights,
  exactly at the run `4 -> 2 -> 1` (exception set `{4}`), and across
  intervening odd steps the `11`-ban binds once the second output has
  tape length at least four (the height fence is necessary — the
  terminal cycle realizes offsets `1,1` below length four). The
  further exact realized-side laws — length classes, offset
  threshold, the exact height-indexed window relation, the Sturmian
  rotation identification with its one-boundary-source-per-class
  deviation and drift channel, the short-factor bans with complete
  residuals, the uniform LP fence and unconditional subshift ceiling,
  the discrepancy–drift conservation law, the boundary-excursion
  return-set reduction, the drift–occupancy equivalence, the
  intercept-pinning master relation, and the
  deficit-equals-height-gain identity — are as recorded on the claim's derivation
  (sections D1–D6, N1–N21.1 of the working lead), each at its stated
  fence and rung. [map: T]
status: proved
tier: 0
lean: Collatz.L607.claim
depends_on: [L527, L529, L577, L606]
created: 2026-08-01T00:01:49Z
updated: 2026-11-10T21:47:50Z
---

# theory/spine_potential/L607_transducer_carry_sustainability

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|derivation/]]: Candidate exact carry-sustainability restatement of L527 on the
base-3/2 halving machine: divergence iff the write-minus-carry
deficit tends to infinity; the divergent mean offset pins to
log_(3/2)(2) and the offset word is Sturmian. The short-factor
stratum is theorem at all heights, so no factor-forcing statement
can kill L527; the pincer empties the drift arm, timing is walled,
ascent is excluded at every pass-gap m <= 1000. Obligation: a
consecutive boundary-hit pass-gap upper bound.

***

**Dependency roles.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577(E)'s TENDING
form]] supplies the H1 condition on the printed schedule, paired with
terminal-carry deficit tending to infinity in the statement's equivalence
with L527.
[[theory/spine_potential/L606_halving_realizer_correctness/_index|L606]]
supplies the realizer for the base-3/2 halving machine on canonical AFS
tape, least-significant digit first, in the stated setting of a positive shortcut orbit.
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s statement is
the other side of the equivalence, and its H1 horn (checkpoint depths
tending to infinity along pd times) is the form the Lean statement pairs
with L577(E)'s anchor form;
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529's shared
divergence notion]] is the kernel sense of "diverges".

## Significance

This is the AFS transducer program's restatement of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s kill demand in
carry coordinates on one finite machine: divergence is EXACTLY
terminal-carry deficit tending to infinity, so the G1 horn becomes a
carry-sustainability question — what the machine's carry recurrence
forbids and forces under the printed `1^d` schedule, with the map's
`+1` entering as the odd step's forced write and, in phase
coordinates, as the nonnegative drift. The derivation's realized-side
laws structure the route's (G3) coherence demand onto an explicit thin
set (one boundary source per length class plus a drift sum) and pin
the surviving obligations exactly (an upper bound on boundary-hit
pass-gaps against `alpha`'s approximation ladder, or an exclusion of
critically slow divergent orbits — neither claimed).

## Where the work lives

The full candidate derivation (D1–D6, N1–N27.2) and the evidence
battery live in this claim's
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|derivation package]]
— this card is the claim of record for that package's D1–D6 and
N1–N21.1 at their corrected statements (the mean pin carries its
divergence hypothesis; the cross-odd `11`-ban carries its height fence).
The package also houses the derivations and evidence shared with L608 and
L609, and the bridge sections N25–N27. The route context
and fences are on
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]].

## How to verify

The main driver plus verifier legs under `derivation/evidence/`
(in-repo paths, from the repository root; named content predicates,
armed mutations failing by name):

```
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/main.py --out-dir /tmp/l607-main
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/phase_package.py --out-dir /tmp/l607-phase
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/phase_lp_check.py --out-dir /tmp/l607-lp
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/threshold_discrepancy.py --out-dir /tmp/l607-thresh
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/factor_package_check.py --out-dir /tmp/l607-factor
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/boundary_return_check.py --out-dir /tmp/l607-brc --j-max 10000 --step-cap 1000000
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/intercept_pinning_check.py --out-dir /tmp/l607-ipc
```

The evidence page
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/_index|evidence/]]
records the full leg inventory, predicate names, and mutation
batteries; the computer-assisted parts are exactly the finite residual
enumerations and stated finite ranges, each capped in the filed text.

## Current standing

Tier 0, author-recorded: the restatement and the derivation's
quantified laws are candidate proofs at their stated fences, recorded
by the author after an author-side adversarial audit (the corrected
mean-pin and `11`-ban statements are the filed forms; the refuted
unfenced forms are recorded in the derivation package as fence witnesses, with the
terminal cycle `1 <-> 2` the standing counterexample witness).
Tier 1 needs an independent fresh-context adversarial verification
(`docs/anatomy.md` "Tiers"); none is recorded, and nothing here asserts
it.

**Kernel proof.** `Collatz.L607.claim` (in
`lean/Collatz/SpinePotential/L607_TransducerCarrySustainability/`)
proves the Lean rendering of the statement and passes the universal
axiom audit on the standard trio, with no `sorry` and no
`native_decide`. The rendering states every result D1–D6 and N1–N21.1
give at proof rung, as named parts in the derivation's order, including D5/D6's
automata at `k = 3..8`, N3's exact relation through height 300, N14's computed
table, and the L527 equivalence with H1 in both L527's and L577(E)'s forms (the
proof carries L577(E)'s equivalence on every positive orbit). Outside it, as
`Statement.lean`'s header records, are the items the derivation labels
computational evidence or conditional: N3's tightness on the evidence corpus,
N4's forced block density, N5's measured deviation counts, N7, N17.C, the rate
remarks of N14 and N20, and N20.3's irrationality-measure clause. No independent
whole-statement fidelity audit of that rendering is recorded, so the kernel
proof moves no tier.

## Roadmap

- [x] Exact growth/deficit law and the L527 equivalence in L577(E) form
- [x] Corrected mean pin (divergent orbits; necessity witnessed) and
      height-fenced `11`-ban with exact exception set
- [x] Realized-side laws N1–N21.1 filed at stated fences (thin-set
      (G3) structure; conservation law; return-set reduction;
      occupancy forcing; intercept pinning; deficit = height gain)
- [x] Kernel proof of the whole statement's Lean rendering
      (`Collatz.L607.claim`)
- [ ] Independent fresh-context adversarial verification (tier 1 gate)
- [ ] Independent whole-statement fidelity audit of the Lean rendering
- [ ] Either closing instrument on the (G3) arms: an upper bound on
      consecutive boundary-hit pass-gaps, or an exclusion of
      critically slow divergent orbits (L608, proved at tier 0, empties
      the drift arm without the latter)

**Next**

1. Refute or establish a pass-gap upper bound against `alpha`'s
   continued-fraction ladder (the boundary-hit arm's named instrument).
2. Refute or establish an exclusion of critically slow divergent
   orbits (`liminf (log x_t)/t = 0` regime — N21's instrument for the
   drift arm; L608, proved at tier 0, empties that arm without it, so
   the exclusion bears only on critically slow orbits in the
   boundary-hit arm).
3. Pass an independent fresh-context adversarial verification (tier 1).
