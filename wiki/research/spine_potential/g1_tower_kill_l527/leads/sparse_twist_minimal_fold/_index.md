---
name: research/spine_potential/g1_tower_kill_l527/leads/sparse_twist_minimal_fold
desc: |
  Lead: the minimal q-Pade vanishing demand of the drift tower's first
  rung -- 2-adic irrationality of the twisted ramp series F_S for every
  infinite density-zero insertion set S -- kills the family through
  L601's iff. Split: eventual ratio >= 9 follows from the standing VW
  measure by an elementary pairing (conditional on that import); the
  sub-geometric band (S = {2^k}) needs a genuinely new fold --
  coefficient-tolerant q-Pade at log-height o(n), unclaimed in print.
  Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:00:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sparse_twist_minimal_fold

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open.** Tier-0 throughout; a lead in reformulation-entry
form. Rung 1 of the drift tower (rung 2 is the telescoping-Pade shelf,
rung 3 the census word), stated as the minimal instance so the demand
is well-posed before the harder rungs are assessed.

## The demand (rung 1, minimal well-posed form)

For every integer c >= 1, ramp base (b, g), u = 2/3, and every INFINITE
density-zero set S = {s_1 < s_2 < ...} in N:

> F_S(z) = Sigma_n z^n Q^{-C(n,2)} u^{D(n)} is irrational in Q_2
> (Q = (3/2)^c, z = 2^{b+c+g} 3^{-(b+c)}, C(n,2) the binomial, D(n) =
> #(S intersect [0, n))),

hence (twist identity + L601, tier 0) nu(w_S) is not a nonnegative
integer: no positive integer realizes the sparsely-twisted ramp word,
and the same for every word eventually agreeing with a shift (tail
transport as on the ramp ground). The TIF*-consumable weakening is
per-word non-integrality; irrationality is the legal overshoot, uniform
in the multiplier.

## Regime split (the cost analysis that makes this the minimal fold)

- **1a -- measure-covered regime.** If liminf s_{K+1}/s_K >
  sqrt(mu L3), where mu = 1 + theta is any 2-adic
  irrationality-measure exponent for T_Q(z) in linear-form format and
  L3 = log2 3, the demand FOLLOWS from the measure by an elementary
  defect-split pairing -- no new vanishing theorem. With the printed VW
  exponent (theta in (47.9253, 47.9254), certified enclosure on
  [[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]):
  threshold sqrt(48.93 x 1.58496) ~ 8.806, so every insertion set with
  s_{K+1} >= 9 s_K eventually is killed. Conditionality: exactly the
  standing VW import (proof unaudited; hypothesis fidelity checked on
  the ramp ground) plus the pairing's own bookkeeping, whose evidence
  leg and independent review remain outstanding. A precise conditional
  claim may be recorded at author standing with those obligations
  explicit; recording or provisional reuse does not itself trigger
  review or confer a higher tier.
- **1b -- the minimal fold (the genuine new-theorem target).** For
  liminf s_{K+1}/s_K <= sqrt(mu L3) ~ 8.806 -- canonical test object
  S = {2^k}, ratio 2 -- the pairing is structurally out of reach of the
  whole printed lane: the dyadic set needs measure exponent
  mu < r^2/L3 = 4/L3 ~ 2.52
  at ratio r = 2, against the structural cap ~ 48.9 of the printed
  construction (the corridor-top variant misses by about 7 percent in
  ratio). The demand becomes: a q-Pade/Hankel construction of quality
  multiplier > L3 at the 2-adic place for the TWISTED function F_S
  itself, tolerant of coefficient streams u^{D(n)} of log-height
  O(D(n)) = o(n) -- for the dyadic set only O(log n). This conjunction
  (coefficient-tolerance of the Andrews-Krattenthaler-type q-algebra
  with place/q flexibility of the Rochev-type construction) is
  UNCLAIMED IN PRINT at this coefficient class -- the searched shelf
  came back empty -- and is one polynomial order below the general
  fold demand (o(n) against o(n^2)).

## Reformulation-entry contract

- *Implication direction:* per covered word, STRONGER than needed
  (irrationality => non-integrality => tape-infinite via L601 + L687,
  both tier 0); toward L527 as a whole, weaker-but-informative -- a
  family kill inside the residual cell, never the cell. The
  general-word transfer is the standing honest residual, assessed as
  genuinely new mathematics elsewhere and unchanged here.
- *Bridge obligation, with its cost stated:* (i) the twisted collapse
  identity at general (c, b, g, S) -- exact algebra, machine leg, a
  modest self-contained computation (the defect-split instance is
  verified on the
  sparse-insertion ramp family: tail valuations exact, race exponents
  convergent, verdicts split at mu = 48.93, mutation control fires);
  (ii) DIV*-and-H1 membership of the twisted family -- L577(B)/(C)/(E)
  positional computation (tier 0, read live), finite exact check per
  family plus an eventual argument; (iii) the held tape form
  L601/L687 (tier 0). With (i)-(iii) filed, 1a's kill is one
  measure-import plus the pairing lemma; 1b remains open mathematics.
- *Would-deliver:* the first proved-candidate family kill STRICTLY
  OUTSIDE the eventually-quasi-affine class (L602, tier 0) -- the first
  annexation of collapse-complement ground beyond the corridor's
  stratum, and the template rung for the drift tower above it.
- *Ceiling, stated at entry:* per-word family currency; no cell-wide
  law; no substitute for the digit-forcing program's event-dictionary
  bar.
- *Upgrade:* the windowed-Hankel valuation probe -- the first runnable
  increment on 1b: compute the 2-adic valuations of the windowed Hankel
  determinants of F_{S={2^k}} at small windows and test whether the
  construction's quality survives the u^{D(n)} twist.

## Map (the family-kill chain)

Not an end-to-end L527 kill -- a family-kill chain annexing the first
collapse-complement stratum beyond the corridor, with the honest
residual named.

1. HELD -- L601 + L687 (tier 0, read live; scope: the tape form and its
   minimal H1-conditioned variant). L527 is equivalent to TIF*/TIF*min:
   integrality of nu(w) is the single non-positional input, so a
   per-word non-integrality kill is exactly consumable.
2. HELD -- L577 (tier 0, read live; scope: anchor-only record, closed
   clearance forms, positional pd). Supplies the DIV*-and-H1 membership
   criteria placing the twisted ramp families inside the quarry; the
   (B)/(C)/(E) forms are finite exact computations per family.
3. GAP -- the general twisted collapse identity as an evidence-backed
   corpus statement (a self-contained exact computation, not yet
   recorded). What must exist: the (c, b, g, S)-general identity +
   defect-split + exact
   tail-valuation law with mutation-controlled machine legs. Delivered:
   the exact-algebra floor under both regimes.
4. GAP -- the pairing lemma as a corpus claim (not yet recorded).
   What must exist: the cleared-form bookkeeping (heights, valuations,
   the race) written as a precise argument, the VW
   import carried as the same conditionality the theta flank already
   holds, plus the transport-no-go positioning check on the
   fold-program route. Delivered: every insertion family of
   eventual ratio >= 9 on every covered ramp base dies -- the first
   family kill outside the quasi-affine class.
5. GAP -- rung 1b, the sparse-twist fold lemma, posed by this entry as
   its sub-problem. What must exist: EITHER the
   coefficient-tolerance x place/q conjunction at class u^{D(n)},
   D(n) = o(n) (first construction step: the windowed-Hankel valuation
   probe), OR any 2-adic measure mu < r^2/L3 for T_Q(z) at the relevant
   base. Delivered: the dyadic canonical word and the whole
   sub-geometric sparse band -- the drift tower's first rung closed
   whole.
6. HONEST RESIDUAL (not a link) -- the general H1 word: sparse twists
   of ramps are a measure-zero sliver of the residual cell; the
   transfer gap is untouched, and no statement here erodes it. The
   chain's value is the annexation pattern (exact identity + imported
   measure/fold), exactly what the next rung's telescoping-Pade probe
   attempts one level up.

Composed warrant: links 1-2 held, minimum tier 0 over the held prefix;
everything else gap -- the chain warrants nothing about L527 and is
filed to navigate.

## Lens

Sign-site -- three named entries, all deposit-stream presentations of
L146(P3)'s rho (tier 0, read live): (a) the telescope's boundary 1 and
the Mersenne weights 2^{g_i} - 1 are the normalized deposits; (b) the
q-inhomogeneity constant 1 of T_Q(z) = 1 + z T_Q(z/Q), which seeds
every approximant construction and every partial-sum/tail split the
pairing uses; (c) the twist ratio itself: u = 2/3 is the per-defect
deposit rescaling -- one added depth unit routes one more halving
through the (3x+1)/2 branch, multiplying every later deposit by exactly
2/3. Twin: at 3n - 1 the node identity runs verbatim with re-signed
deposits (nu^- = -nu, linear in the telescope); the twist factor is
unchanged; the conclusion is divergence-side realizer exclusion, so
twin transport is lawful -- the sign is spent at realization, not in
the series algebra; no cycle content anywhere. Ghost: the conclusion
consumes INTEGER REALIZATION through L601's iff -- the exact input the
L34 ghost ray lacks (tier 1, read live) -- and the pairing's engine is
the two-place fundamental inequality on nonzero integers
(|N|_2 |N|_inf >= 1), a statement with no analog on the ray's
abstract points.
