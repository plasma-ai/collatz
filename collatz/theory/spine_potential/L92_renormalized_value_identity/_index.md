---
name: theory/spine_potential/L92_renormalized_value_identity
desc: |
  L92 (renormalized value identity): along any Syracuse orbit the
  renormalized value y_p = x_p 2^{e_p}/3^p satisfies an exact
  additive identity; on a level-W marginal prefix the orbit grows
  linearly two-sided with explicit rational constants. Foundation
  of the entry-sequence family line. Proved; map: Syr.
tags: []
sources: []
id: L92
statement: |
  Let Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, a and b odd,
  v(n) = v2(an + b). Along an orbit x_0, x_1, ... write v_j for the
  j-th block valuation, e_p = v_0 + ... + v_{p-1} (e_0 = 0), and
  R_j = a^j/2^{e_j} (exact rational; R_0 = 1). Then: (i) the
  renormalized value y_j = x_j/R_j = x_j 2^{e_j}/a^j satisfies
  exactly y_p = x_0 + (b/a) sum_{j<p} R_j^{-1}; (i') exactly
  2^{e_p} x_p = a^p x_0 prod_{j<p} (1 + b/(a x_j)). For
  (a,b) = (3,1) and x_0 > 0, call a prefix of p blocks level-W
  marginal when R_j lies in [6^{-W}, 6^{W}] for every j <= p (W a
  nonnegative real; comparisons are rational for integer W, and the
  half-integer band is decided exactly by comparing squares, both
  sides positive). Then: (ii)
  x_0 + p 6^{-W}/3 <= y_p <= x_0 + p 6^{W}/3, and hence
  6^{-W}(x_0 + p 6^{-W}/3) <= x_p <= 6^{W}(x_0 + p 6^{W}/3); (iii)
  sum_{j<p} 1/x_j <= sum_{j<p} 1/(6^{-W}(x_0 + j 6^{-W}/3)).
  Consequently an orbit that is level-W marginal forever diverges,
  at exactly linear rate; and no cycle stays in any fixed band [map:
  Syr]
status: proved
tier: 0
lean: Collatz.L92.claim
depends_on: []
created: 2026-07-23T12:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L92_renormalized_value_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L92_renormalized_value_identity/_proof|_proof]]: Proof of L92 (renormalized value identity): one-block algebra and
telescoping for the identities, band inversion for the linear
window, parity for the cycle-drift consequence.

[[theory/spine_potential/L92_renormalized_value_identity/evidence/_index|evidence/]]: Machine evidence for L92: exact identity checks on high-excursion
and cousin orbits, a level-W marginal-prefix sweep with a
real-parameter band probe, the deep-shadow marginal witness, the
box-graph data, cycle drift, and mutation falsifiability.

***

**Significance.** This is the foundation of the entry-sequence family line: the
exact bookkeeping that any attack on the Syracuse map's marginal regime --
"regime II", the divergence profile whose window ratios stay banded at a fixed
level W in the sense of the statement's level-W convention -- rests on. The
additive identity (i) isolates, per odd step, the exact rational increment (b/a)
R_j^{-1} that any potential hoping to certify descent must absorb; the product
identity (i') carries the valuation budget -- e_p is determined by x_0, x_p and
the product of per-step factors, so every halving-count bound is an integer
comparison against it. The level-W window (ii) converts a band hypothesis on the
prefix ratios into two-sided linear growth with explicit rational constants, and
(iii) is the harmonic-type budget it implies. The consequences fence the
marginal regime: an orbit that never leaves the band is forced to diverge at
exactly linear rate (so "kill the marginal regime" means: show no orbit stays
banded forever), and no cycle is banded forever, since its ratio drifts
geometrically by a^P/2^sigma per period.

**Scope honesty.** (i) and (i') are identities of every odd block map --
infrastructure, not a decrease certificate; no convergence conclusion transports
from any cousin map, and any descent candidate built on them must clear its own
transport gates. The episode-indexed depth-budget form (how many deep entries
fit inside the valuation budget) is deliberately not claimed here; it belongs to
the lock-in and budget claims downstream (L112). The prefix-band hypothesis of
(ii) is the weak form; see the
[[research/spine_potential/renormalized_value_identity_l92/doors/all_window_sharpening/_index|all-window
door]] for the sharper constants available under the stronger all-window
hypothesis.

**The level-W box (marginal-regime substrate).** For band levels paired
with trailing-ones and valuation caps (T, V) -- (5, 4) at W = 1, (9, 6) at
W = 2; the statements are parametric in (T, V) -- the box transition graph
has states t in {1..T}, forced spine edges t -> t-1 (v = 1) and branch
edges 1 -> t' with v in {2..V}, is strongly connected via explicit
connectors, and its cycles have exactly computable ratios: the
nearest-marginal ratio at length <= 5 is 243/256 (distance 13/256, unique
at that length, realized by 15 box words; next-nearest 1/8). The transition
facts are L37's; this page records the box data as the substrate the
family-line budget arguments index over, verified in `evidence/main.py`.

**How to verify.** [_proof.md](_proof.md) is self-contained one-block algebra
plus telescoping, band inversion, and a parity argument. `evidence/main.py`
checks the identities exactly at every prefix on high-excursion orbits and both
cousin maps, sweeps every level-W marginal prefix (integer W in {1,2,3} directly
and the 6^{1/2} band by squared comparisons, all exact) verifying (ii)/(iii),
constructs a deep shadow member of the 243/256 word that stays level-1 marginal
for 12 periods, checks the box data, verifies the cycle-drift consequence on ten
known cycles, and proves the harness mutation-falsifiable.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- 2,298 exact checks of the identities
(i)/(i') at every prefix on high-excursion orbits, both cousin maps, and
negative seeds; 33,011 pinch checks of (ii)/(iii) across the integer bands
W in {1, 2, 3} and the 6^{1/2} band, with a blindness control (a
deliberately falsified upper constant) tripped at all 28,051
opportunities; the cycle-drift consequence confirmed on nine cycles
including the trivial and negative ones, each leaving every finite band;
both box graphs rebuilt independently from the transition dichotomy alone
-- 19 edges at the level-1 box and 53 at the level-2, strong connectivity,
the nearest-marginal ratio 243/256 at distance 13/256 unique at its length
with exactly 15 realizing box words (hand count 1 + 8 + 6) and
next-nearest 1/8, in both parameter boxes, and the level-2 box's 45 branch
labels all realized by real orbits (worst minimal witness 27285);
two independently constructed deep-shadow members (2-adic fixed points at
about 112 bits of precision) following the 243/256 word for thirteen
periods with every prefix in-band; and the pure word's band exit pinned at
exactly step 175 (period 35) by integer cross-multiplication -- is
described here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record
is filed under `evidence/verify/`. Three scope facts stand recorded: the
statement's band parenthetical is scoped exactly (comparisons are
rational for integer W; the half-integer band is decided exactly on
squares, as the evidence does for 6^{1/2}); the depth of the filed shadow
witness is congruence-limited, not band-limited -- the 243/256 word itself
stays level-1 marginal through period 34 and exits at period 35, so deeper
shadow members exist at higher 2-adic precision; and prefix-marginality is
rotation-sensitive -- the descending rotation of the word is the marginal
one, while a branch-first rotation leaves the band within a few periods.

**Kernel surface.** The Lean triple `Collatz.L92.statement` /
`Collatz.L92.claim` (module
`Collatz.SpinePotential.L92_RenormalizedValueIdentity`) renders the whole
statement as nine named parts (`additiveIdentity`, `productIdentity`,
`valuationPinned`, `levelWWindow`, `budgetCorollary`,
`integerBandRational`, `halfIntegerBandSquares`, `marginalDivergence`,
`noBandedCycle`) and passes the axiom audit on the standard trio.
Rendering conventions, each licensed by the statement's own text: orbits
are universal witnesses -- an iterate sequence and a valuation sequence
constrained by oddness and the block recurrence -- with the setup's
"v(n) = v2(an + b)" carried by the dedicated part `valuationPinned` (the
recurrence plus oddness of the next iterate forces each v_j to be the
exact 2-adic valuation); the level-W band is real (`Real.rpow` edges
6^{±W} read on the cast of the exact rational R_j), and the statement's
exact-comparison parenthetical is the two band-bridge parts -- integer W
as an exact rational `zpow` comparison, the half-integer band decided on
squares with both sides positive; "diverges, at exactly linear rate" is
rendered two-sided as the filter divergence to infinity together with the
(ii) display's explicit linear ramps at every prefix; and "no cycle stays
in any fixed band" quantifies over every period P >= 1 and every
nonnegative real W. The fidelity file pins e_0 = 0, R_0 = 1, both
spellings of y_j, the orbit predicate and the band read literally, the
W = 0 band edges, and the setup objects run concretely on the fixed orbit
at 1. No independent whole-statement fidelity audit of the kernel proof is
retained in this repository, so it does not raise the tier; the card is
author-recorded.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the foundation of its entry-sequence family
line: the exact bookkeeping on which the machinery of the one
direction the impossibility theorems leave live rests]].

## Roadmap

- [x] Proved by the self-contained argument in [_proof.md](_proof.md);
  the machine legs are green and mutation-falsifiable.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (exact
  identity checks, band-pinch sweeps with a tripped blindness control,
  independent box-graph rebuilds, deep-shadow constructions) left none.
  Tier 2 would further need an independent whole-statement fidelity audit
  of `Collatz.L92.claim` with its own record and grade.
- [x] The band-boundary refutation route is walled -- the brick is the claim's
  own proof
  ([[research/spine_potential/renormalized_value_identity_l92/doors/refute_by_band_boundary/_index|refute_by_band_boundary]]).
- [ ] All-window sharpening of the linear constants by the factor 6^W --
  [[research/spine_potential/renormalized_value_identity_l92/doors/all_window_sharpening/_index|all_window_sharpening]]
  (dormant: no present consumer is constant-limited).
- [x] Kernel surface: `Collatz.L92.statement` / `Collatz.L92.claim`
  render the whole statement (nine named parts: the two identities over
  arbitrary odd block maps, the pinned block valuations, the level-W
  window and budget corollary at (3,1), the exact-comparison
  parenthetical as two band-bridge parts, and both consequences),
  passing the axiom audit on the standard trio.

**Next:**

1. Wake the all-window door the moment a downstream budget argument
   (the lock-in and wedge-price chain) becomes constant-limited; its
   trigger condition is stated on the door.
2. Deepen the filed shadow witness: its depth is congruence-limited,
   not band-limited -- higher 2-adic precision yields shadow members
   following the 243/256 word beyond thirteen periods.

## Research

Approaches and exploratory work concerning L92 are collected in
[[research/spine_potential/renormalized_value_identity_l92/_index|its research collection]].
