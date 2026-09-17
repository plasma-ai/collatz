---
name: theory/g0_cycles/L367_rc0_statement
desc: |
  RC-0, the residual cycle class of the shortcut map, stated
  fund-once in both charts — cycle-equation (rho, Delta) and
  parity-word/necklace — with the chart equivalence proved, the
  three-gate discharge mapping written, the balanced/Christoffel
  exclusion composed at all slopes (D = 1 closed elementarily), and
  the increment-1 ROI executed: R* = 72,057,431,991 certified dead
  at 2^74 - 1 (ratio 4.33). A target map, not a kill.
tags: []
sources: []
id: L367
statement: |
  For the shortcut (Terras) map T(n) = n/2 (n even), (3n+1)/2 (n
  odd) on the positive integers, RC-0 — the residual cycle class:
  the full recorded constraint set that every T-cycle other than
  {1, 2} must satisfy — is stated fund-once in both charts, the
  cycle-equation chart (rho, Delta) and the parity-word/necklace
  chart, with the chart equivalence proved (word-to-cycle
  realization, cycle-to-word reading, rotation = base-point shift,
  non-primitive collapse), each clause carrying its source claim and
  conditionality riders in-statement, and the three-gate discharge
  mapping written. Two clauses are theorems proved here: no
  nontrivial positive T-cycle has a 1-balanced (Christoffel)
  halving necklace at any slope, with the D = 1 branch
  2^p - 3^q = 1 closed elementarily (no Catalan/Mihailescu on the
  positive side); and the increment-1 ROI is executed —
  R* = 72,057,431,991, the sole certified-live silent-regime odd
  count at floor 2^71, is certified dead at floor 2^74 - 1 (kill
  ratio 4.33; already dead at 2^72 - 1). RC-0 is a target map, not
  a kill: the unbalanced middle between the Hercher end (m <= 91)
  and the Christoffel end remains open.
status: proved
tier: 1
depends_on: [L1, L3, L46, L119, L153, L183, L186, L224, L229, L230, L237, L238, L245, L337, L346, L349, L351, L375]
created: 2026-07-23T21:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L367_rc0_statement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L367_rc0_statement/_proof|_proof]]: Theorem E (chart equivalence, proved four ways round), the RC-0
clause statement in groups U/C/R with consumption records, the
balanced/Christoffel exclusion chain (transport laws, coprimality
consumption, D = +-1 closed elementarily, twin receipts), the
slope envelope, the dead-test criterion with the R* certificate,
and Theorem RC with the three-gate discharge mapping.

[[theory/g0_cycles/L367_rc0_statement/evidence/_index|evidence/]]: Machine evidence for the RC-0 statement: Theorem E exhaustively,
twin sign receipts, mod-4 pin, word-sum floor, K = 2 kill, the
Christoffel coprimality sweep with its unique divisibility hit,
the elementary D = +-1 closures, the slope envelope, and the R*
dead-test certificate by exact rational log enclosures.

***

## Significance

Every other attack on the cycle face prices one fragment of the
residual class — a length floor here, a census shell there, a window
at one cell. RC-0 is the composition of record: one statement, in
both working coordinate systems, of everything a nontrivial positive
T-cycle must simultaneously satisfy, with every clause tagged by its
epistemic class (unconditional, conditional with premise stack named
in-statement, or root-state arithmetic) and every conditionality
rider carried verbatim. Its value is exactly its stratified shell —
what survives if any single premise is ever weakened — and its dual
form: the chart equivalence
([[theory/g0_cycles/L367_rc0_statement/_proof|Theorem E]]) makes the
Archimedean ledger (floors, fences, windows) and the 2/3-adic ledger
(divisibility at every rotation, conductor structure, forced dyadic
digits) constraints on the *same* integer pair (rho, Delta).

The page also settles two propositions outright. The
balanced/Christoffel-necklace exclusion — no nontrivial positive T-cycle has a
1-balanced halving necklace, at any slope — closes the Christoffel end of the
word spectrum with in-corpus material only (the coprimality law for balanced
necklaces — [[theory/g0_cycles/L375_c1_kernel/_index|L375]], the exclusion's one
non-elementary input — plus a two-line forcing and an elementary closure of
2^p - 3^q = 1; the classical high-cycles literature is a prior-art citation,
consumed nowhere). Together with the Hercher fence m >= 92 (L119 with the L183
repair) this pins the residual word class between two dead extremes: the
generalized circuits are gone below m = 92, the balanced necklaces are gone at
every m. What remains — the unbalanced middle — is the open war, mapped by the
[[research/g0_cycles/rc0_statement_l367/doors/residual_middle/_index|residual middle
door]].

The executed ROI leg converts the map into a purchase order: the
one certified-live odd count R* = 72,057,431,991 at floor 2^71 dies
already at floor 2^74 - 1 with ratio 4.33, so a single verification
purchase at 2^74 - 1 simultaneously retires the k-side singleton,
the m-side m = 92 clearing threshold, and the all-upper subclass
through m = 98 (the
[[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|purchase door]]).

## How to verify

Run `evidence/main.py` (exit 0 = green; `--quick` well under a
second, default full run one or two seconds). It re-proves the
machine-checkable spine in
exact integer and rational arithmetic: Theorem E exhaustively over
all parity words up to length 16; the twin-map sign receipts (the
formalism finds exactly the three known 3n - 1 cycles and cannot
prove the false twin statement); the coprimality sweep over all
rotations of all coprime-slope Christoffel words; the elementary
closures of 2^p - 3^q = +-1 by all recorded congruence routes plus
exhaustive sweep; the word-sum floor with its unique equality case;
the mod-4 pin; the K = 2 size kill; the slope envelope; and the
full R* certificate — continued-fraction structure of log2(3),
n_min = 114,208,327,604, the margin against the dead-test threshold
at floors 2^71 (live), 2^72 - 1 (dead) and 2^74 - 1 (dead, ratio
4.3339), all by directed rational log enclosures on the safe side.

Then read [[theory/g0_cycles/L367_rc0_statement/_proof]] for what is proved
here (Theorem E, the
exclusion chain, the dead-test criterion, Theorem RC and the
discharge mapping) and the clause-by-clause statement with its
consumption records.

**Dependency roles.** The two coordinate charts and their cycle
constraints come from
[[theory/g0_cycles/L1_cycle_bijection/_index|L1's C-to-T cycle bijection]] and
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3's product identity and
slope window]]. The shell imports
[[theory/g0_cycles/L46_records_are_rungs/_index|L46's rung-certified length
floor]],
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's m >= 92 Hercher
fence]], and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's repaired
Theorem-21 consumer chain]]. Its closed-relation and realized-class
clauses use
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153's
offset-sum telescope]],
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186's
sign-separated realized congruences]],
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224's Direction-B closure
through r = 6]], and
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245's independent
r <= 5 closure]]. The corner and census shell is supplied by
[[theory/g0_cycles/L229_w92_window/_index|L229's single surviving m = 92
window]],
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's exact closing
floor]],
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237's all-upper
firing thresholds]], and
[[theory/g0_cycles/L238_wedge_census_pin/_index|L238's certified
92 <= m <= 105 cell census]]. Finally, the conductor, word, and root
instruments are
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337's conductor
renormalization formulas]],
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346's
A-conditioned early-repetition cap]],
[[theory/g0_cycles/L349_ccet_order_leverage/_index|L349's S2 and
squarefree-conductor laws]],
[[theory/g0_cycles/L351_spine_hover_root_kills/_index|L351's anti-merge
root kill]], and
[[theory/g0_cycles/L375_c1_kernel/_index|L375's Christoffel coprimality and
cross-level divisor law]]. The
cycles shelf records the held [[library/hercher_2023_no_mcycles_91/_index|Hercher]] and [[library/knight_2026_high_cycles/_index|high-cycle (Knight 2026)]] sources behind the repaired-fence and prior-art provenance; the in-tree claims above, not the shelf alone, carry
the mathematical standing.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
cycle-equation, word, and finite-census lanes that RC-0 composes]].

## Standing

Proved at the stated scope, with the register kept honest: RC-0 is
a statement-of-target claim. The proved content is the statement
itself (fund-once, both charts, equivalence, discharge mapping),
the Christoffel-end exclusion, and the R* kill certificate; the
conditional clauses hold under premise stacks named in-statement
(the external verification floor at 2^71, the Hercher-repair chain
carried by L119 and L183, the corner-window stack carried by L229
and L230). Clauses whose named sources were not rebuilt in this
tree are carried at recorded standing and are not re-priceable
in-tree; the _proof.md's register of source standing draws the line
clause by clause. Nothing here closes the cycle face: the unbalanced
middle between the two dead ends is nonempty as a word class, and
closing it is downstream work that RC-0 prices but does not
perform. The claim holds at tier 1 by independent adversarial
verification. No record of that verification (revision, scope, verdict) is
retained in this repository; the tier rests on this card's assertion until a
record is filed under `evidence/verify/` or the tier is revised.

The corner cell (K, N) = (205632218873398596256,
325919355854421968365) and its window constants are certified on
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (this page consumes the window
statement through the L229/L230 interface); the fence-cell prime
17218217's canonical framing lives on
[[theory/g0_cycles/L372_area1_shell/_index|L372]].

**Provenance note.** Two old-corpus registry rows are absorbed by this
page's content: L359 (the T = F fused duty atlas) and the certified
window legs of L123 (whose additive-decomposition leg lands with
[[theory/g0_cycles/L187_rung_sum_completeness/_index|L187]]). The old ids are
retired, not refiled.

## Roadmap

Open work is exactly the two priced doors left by the standing
composition:

- [ ] The verification purchase at 2^74 - 1 — one floor raise
  retiring the R* singleton, the m = 92 clearing threshold, and the
  all-upper subclass through m = 98:
  [[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|h_2e74_purchase]].
- [ ] Close the unbalanced middle between the dead Hercher and
  Christoffel ends — the open war RC-0 maps but does not perform:
  [[research/g0_cycles/rc0_statement_l367/doors/residual_middle/_index|residual_middle]].

**Next:**

1. The 2^74 - 1 purchase: the efficient frontier (half the cost of
   the recorded 2^75 - 1 line), three targets retired at once; it
   waits only on a published, semantics-pinned computation.
2. The residual middle's priced fronts in the door's order: the
   0.617-bit corner window (C3), then the 92 <= m <= 105 census
   band (C4) with the outstanding fundable residue job (R2).
3. Honor the conductor sieve law (U7) when designing any residue
   attack: where the population criterion holds, no per-conductor
   kill exists.

## Research

Approaches and exploratory work concerning L367 are collected in
[[research/g0_cycles/rc0_statement_l367/_index|its research collection]].
