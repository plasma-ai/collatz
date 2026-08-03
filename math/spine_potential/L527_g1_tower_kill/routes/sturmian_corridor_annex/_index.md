---
name: spine_potential/L527_g1_tower_kill/routes/sturmian_corridor_annex
desc: |
  Open route: annex the slope-irrational (Sturmian) stratum via
  Hecke-Mahler -- CF-driven functional systems with hyperbolic
  substitution matrices. Obligations: B1 summed-Beatty functional
  system; B2 2-adic admissibility + P-5 check (p-adic Mahler input
  print status verification-owed); B3 H1-cell nonemptiness via
  L577(E) -- a candidate witness cell (alpha = sqrt(3), c = 1) with
  an elementary eventual argument is held at tier 0, independent
  verification owed; retarget clause corrected to the DRIFTED
  critical class (pure balanced Sturmian is dichotomy-dead). Tier 0.
tags: []
sources: []
status: open
created: 2026-07-31T20:56:00Z
updated: 2026-08-01T01:29:08Z
---

# spine_potential/L527_g1_tower_kill/routes/sturmian_corridor_annex

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/sturmian_corridor_annex/evidence/_index|evidence/]]: Machine face of the B3 candidate witness: two independent
deterministic exact-integer checks of the corridor's H1-and-DIV*
cell (alpha = sqrt(3), c = 1, b = 3, e = 1) -- the 401-block pd
inventory with the eventual identities and DIV* sign certificates,
and the word-free 1,000-anchor recomputation of L577(E)'s clearance
closed form Q = 3d_{i+1} - 2g_i with mutation control. Exit 0 =
green on each.

***

**Status: open.** Tier-0 throughout; nothing here supports anything
until the posed sub-problems land and are audited.

## The stratum

The eventually-quasi-affine class (L602, tier 0, cited as candidate)
carries four structural walls: run/gap growth O(i); asymptotic
1-density always rational; DIV\* members diverge exponentially; the
class is countable against a co-countable complement. Slope-irrational
schedules d_i = floor(alpha i) + b (alpha irrational; canonical
instance alpha = log2 3, floors computed as integer power comparisons),
gaps eventually affine, escape the class at EVERY residue of EVERY
period -- first differences along any arithmetic progression take
exactly two values, both with positive density (three-distance/Weyl),
while an affine track needs an eventually constant difference. The
certificates are finite and exact: at every (K <= 6, prefix <= 50) the
two-value pattern is witnessed explicitly. The same mechanism defeats
every fixed polynomial degree (the summed-Beatty exponent
W_i = Sigma floor(alpha j) has an Ostrowski discrepancy term that is
polynomial on no arithmetic progression), so the stratum survives the
entire quasi-polynomial hierarchy.

Geometry: linear runs at super-linearly growing positions give rent
slope L/t -> 0 -- deep sub-critical, where the archimedean
surplus-vs-rent channel is provably empty. The stratum is therefore
invisible to growth-rate walls AND to the archimedean kill; it is
un-priced enemy ground inside the H1-candidate wedge.

## The instrument

On this stratum the universal block telescope (fielded algebra) gives
-nu(w) = 1 + Sigma_i (2^{g_i} - 1) 2^{W_i + G_i} 3^{-W_i} with
summed-Beatty exponents: the seed is a point value of a two/three
variable Hecke-Mahler-type series (H(x,y) = Sigma x^n y^{floor(n
alpha)} and its summed variant G(x,y,z) = Sigma x^n y^{floor(n alpha)}
z^{Sigma_{j<=n} floor(alpha j)}), whose functional equations are driven
by the continued fraction of alpha. The substitution matrices are the
CF-convergent matrices -- spectral radius > 1, HYPERBOLIC -- i.e.
inside the admissibility hypotheses of the published several-variable
Mahler method (Mahler's treatment of the Hecke-Mahler series;
Loxton-van der Poorten; Adamczewski-Faverjon; p-adic variants exist).
The unipotent obstruction that blocks the quasi-polynomial tower does
not apply here. Library check precedes any web fetch
(math/library/ first).

## Posed sub-problems (the route's work, in order)

- **B1 (load-bearing span).** Derive and 2-adically verify, exactly
  (mod 2^400 discipline), the functional system of G under one CF step
  of alpha at the schedule's own point. Pure exact algebra; a verified
  one-step system is the bridge's span, and a failure shape is itself a
  complement-shape datum.
- **B3 (decides the consumer).** H1 AND DIV\* nonemptiness of the
  Sturmian-modulated cell: an L577(E) (tier 1, read live)
  pd/clearance inventory over a grid of (alpha, b, gap parameters),
  floors via integer power comparison, plus an eventual argument for a
  winning cell. STATE: a candidate discharge is held — the witness
  cell and elementary argument of the section below, tier 0,
  independent fresh-context verification owed before the route
  consumes it. The retarget clause is CORRECTED (see the drifted-class
  section below): if the candidate fails audit and no cell holds H1,
  the retarget target is the DRIFTED critical class, never the pure
  balanced Sturmian words.
- **B2.** 2-adic admissibility of the system at the schedule's point
  (convergence domain, regularity), and the recorded P-5 obstruction
  datum checked against any Mahler-method variant before pricing.
  VERIFICATION OWED before B2 is priced: the candidate p-adic Mahler
  body must be checked at the 2-adic point in print — the named p-adic
  Mahler treatment appears to live in positive characteristic, and no
  2-adic-point analogue of the Nishioka-type value statement has been
  confirmed in print; a citation that does not survive this check
  re-prices B2 from library work to new mathematics.

## B3: the candidate witness (tier 0; verification owed)

On the route's block convention w = prod_i 1^{d_i} 0^{g_i},
d_i = floor(alpha i) + b, g_i = c i + e (all blocks nonempty), write
lambda = log2 3 and let s_i be the clock at the start of run i, with
run-start score B_i = 3 d_i - 2 s_i. Exact identities, elementary
throughout:

1. Delta_i := B_i - B_{i+1} = 5 d_i + 2 g_i - 3 d_{i+1}
   = 2(alpha + c) i + O(1) — run-start scores strictly decrease
   eventually.
2. Once 3 d_{i+1} - 2 g_i = (3 alpha - 2 c) i + O(1) > 0, the maximum
   score strictly after a point in run i is attained at the next run
   start, so s_i + ell is pd iff 5 ell <= Delta_i, and no point of the
   following zero-gap is pd.
3. Every late pd point in block i therefore has depth at least
   ceil((3 d_{i+1} - 2 g_i)/5), and the L577(E) clearance at run
   starts takes the closed form Q_{s_i} = 3 d_{i+1} - 2 g_i once the
   adjacent anchor is the future maximizer.
4. Under the corrected corridor condition — c = 0 or
   (lambda - 1) alpha > c — the depth floor tends to infinity over ALL
   late pd points (eventual-always H1, not merely unbounded depth),
   and log2 P_N = ((lambda - 1) alpha - c)/2 · m^2 + O(m) at block
   boundaries with blockwise-minimal boundary values, so P_N -> inf at
   every clock and DIV\* holds.

**The witness cell:** alpha = sqrt(3), c = 1, b = 3, e = 1. The
required sign is certified without floating point: lambda - 1 > 7/12
because 3^12 > 2^19, and sqrt(3) > 19/11 because 3·11^2 > 19^2; their
product exceeds 133/132 > 1, so (lambda - 1) alpha > c. An irrational
H1-and-DIV\* cell, exactly B3's demand.

**Warrant, stated honestly.** Tier 0: the argument and witness are
recorded here with two independent same-chain machine checks — a
401-block exact inventory (identities 1–4 checked at blocks 21–350 in
four corrected-live cells including the witness; the (3/2, 1) cell
certified OUTSIDE DIV\* as scope control; minimum pd depth at blocks
21/51/101/201/350 respectively 16/35/67/131/226) and an independent
1,000-anchor clearance audit that recomputed L577(E)'s clearance
without materialized words (closed form Q = 3 d_{i+1} - 2 g_i exact at
every checked index 50–499 across 36 rational cells and three
irrational controls; coefficient mutation fires; witness-cell
clearances at blocks 51/100/200/400/500 = 175/329/651/1289/1608). The
machine face is [evidence/](evidence/_index.md), rerunnable. B3 is
DISCHARGED-CANDIDATE: an independent fresh-context adversarial
verification (including convention fidelity against L577's card) is
owed before any consumer treats B3 as met.

**Open item — the owed verification, commissioned.** The commission
shape: one independent fresh-context adversarial verifier cycle — a
non-author seat that re-derives identities 1–4 blind from this page's
statement, re-checks the witness cell's sign certificates, audits
convention fidelity against L577's card (tier read live at the audit),
and re-runs both machine faces from the committed scripts — sized as a
standard single-seat verify pass, the fleet pool's smallest
verification commission. Until that cycle survives, B3 stays
DISCHARGED-CANDIDATE and same-chain-only: no consumer outside this
route's own chain treats B3 as met, and the route's consumer clause
stays gated exactly as posed above.

## The drifted-class correction (retarget clause, corrected)

The pure balanced Sturmian critical words — placements
a_i = floor(i lambda), the retarget clause's original target — are
DICHOTOMY-DEAD as enemies: their theta_i = i lambda - a_i lies in
[0, 1) forever (bounded, not tending to infinity) and every deficit
term 2^{-theta_i} exceeds 1/2, so the deficit sum diverges linearly —
outside the summable-escape class E entirely. The live critical enemy
is the DRIFTED class only: a_i = floor(i lambda) - delta_i with
delta_i -> infinity, summable 2^{-delta_i}, delta = o(i). An explicit
admissible drifted word exists in closed form (the ascent-law greedy
tracker delta_{i+1} = min(tau_{i+1}, delta_i + b_i - 1) against
tau_i = 2 floor(log2(i+1)), which satisfies tau_i - 3 <= delta_i <=
tau_i always, giving the summable majorant 2^{-delta_i} <
32/(i+1)^2), so the drifted class is nonempty in explicit closed form
— retargeting there aims at real ground. Two standing pre-kills carry
over: fixed-rotation-coding bridges to the sub-linear band are dead at
statement level (band words are unbalanced), and the drifted slices —
not the pure class — are the only new ground for the twisted
Hecke-Mahler flank (the pure class is bridge ground already covered by
the dichotomy).

**Corridor deficit cap (instrument, tier 0).** Corridor words satisfy
S(M) >= (M - 3)/64, so infinite-corridor words have S_inf = infinity —
a quantitative form of middle-band emptiness on this ground — and a
divergent orbit spends total corridor time <= 64 S_inf + 4. Useful as
a cheap fence when pricing which words the annex's cells can even
contain.

## What landing buys

The first annexed stratum of the H1 AND DIV\* class beyond the
quasi-affine skeleton -- and the rehearsal, one drift rung below, for
the demand the sub-critical tower word makes (the drift-tower ladder:
sparse insertions, staircase drift, geometric drift). The wedge {gaps
bounded, run growth super-affine, rent sub-critical} between the
quasi-affine class and the archimedean kill remains the digit-support
bar's ground and is not annexed by this route.

## Fences

The sub-critical digit-support bar itself is owned ground
(digit-forcing program); this route prices the Sturmian stratum only
and routes anything landing on that bar to its owner. No anchored
effective engine anywhere (the CF/Ostrowski/three-distance and
Mahler/q-difference bodies are the non-anchored lanes); every log2(3)
decision is an integer power comparison; nothing here is a
finite-cylinder exclusion.

## Lens

Completion pair: Z_2-side integrality of nu(w) priced over an R-side
(density/rent) stratum. The +1 enters as the deposit stream of the
carry recursion -- the telescope's leading 1 and the (2^g - 1) weights
are the normalized deposits. Ghost: the conclusion is realizer
exclusion through the tape-form iff (consumed LOCK divisibilities on
actual orbit integers), never a re-coordinatization. Twin: the series
algebra runs verbatim at c = -1 with re-signed deposits -- the sign is
spent at realization; divergence-side, wall-scoped, no cycle content.
