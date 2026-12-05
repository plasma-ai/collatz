---
name: research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton
desc: |
  Route candidate: kill the sub-L3 ray skeleton by two converging
  lanes on one finite family. The forced collar (R > sqrt(L3))
  collapses all seed freedom -- realizer mantissas are explicit
  minimal residues -- and the finitely many Pisot-recurrence rays
  (root in (1, L3)) all sit inside it; a Mahler-type value-theory
  lane and a digit-vanishing lane aim at the same cells. Posed
  sub-problems P1-P3; Q2, the forced-residue equivalence, is the
  reformulation face. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T01:00:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open.** Route candidate, tier-0 throughout. Nothing here
supports anything until the posed sub-problems land and are audited. Natural
sibling of [[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|sturmian_corridor_annex]],
one degree of numeration up: the corridor annexes the slope-irrational
(CF-driven) stratum; this route targets the ray skeleton (geometric-type
run growth at ratio R in (1, L3)) through its arithmetically exact
members.

## The forced collar (the seed-freedom collapse)

Write L3 = log2 3 and let a ray schedule have run lengths d_r with
d_{r+1}/d_r -> R and gaps g_r. From the hop law, the mantissa stream of
any realizer satisfies m_r = 3^{-d_r}(1 - 2^{g_r}) (mod
2^{d_{r+1}+g_r}), while log2 m_r = s_r - d_r ~ d_r (L3 - R)/(R - 1) on
the ray. The modulus outruns the mantissa exactly when

    R > sqrt(L3) ~ 1.25895    (theta-quality > 1/sqrt(L3) ~ 0.794),

and then, for EVERY seed after finitely many anchors, the mantissa IS
the minimal residue [3^{-d_r}(1 - 2^{g_r})]_{2^{d_{r+1}+g_r}} -- a
zero-free-parameter explicit integer stream. Realization of a collar
ray by any positive integer is therefore EQUIVALENT to an infinite
conspiracy of digit-window vanishings in explicit powers of 3 modulo
powers of 2: the minimal residue must have bit-length <=
(L3-R)/(R-1) d_r + O(1) at every large r. No almost-all/all gap
remains: every seed forces the same stream, so the gap is closed on the
collar by arithmetic, not measure. Below the collar the word still
forces the bottom theta R/(1-theta) fraction of each mantissa's digits
-- a graded freedom dial hitting zero at R = sqrt(L3).

Numeric receipts (exact integer arithmetic, author-recorded; no script
is retained beside this page; the freedom exponent is (s-d) - (d'+g)): the exponent goes negative and diverges on the
plastic, supergolden, 3/2, and 5/3 rays; it stays positive and diverges
on the squares ray (theta = 0, free) -- the threshold sits where
computed.

**Q2, the forced-residue equivalence (reformulation face).** For a
collar ray (R > sqrt(L3)): some positive integer realizes the word iff
the explicit minimal-residue stream is eventually
(L3-R)/(R-1)-fraction small. Direction: EQUIVALENT per ray -- both
directions elementary from L577(D) (tier 0, read live) with L601
(tier 0) and the size bookkeeping. Bridge obligation: a one-page
exact-arithmetic
writeup plus independent verification -- cheap; the value is opening
equidistribution-of-3^k-mod-2^n tools, and the digit-forcing bar
machinery, on a statement with no orbit quantifier left.

## The Pisot skeleton (the collar's exact cells)

The arithmetically exact members of the ray skeleton are the
Pisot-recurrence rays: d_i satisfying an integer linear recurrence
whose dominant root rho lies in (1, L3) -- then d_i = round(c rho^i)
EXACTLY for large i (the conjugates decay), with no floor corrections.
The Pisot numbers below L3 form a FINITE explicit list (the Pisot set's
smallest accumulation point is phi ~ 1.618 > L3): plastic 1.32472
(x^3 = x + 1), 1.38028 (x^4 = x^3 + 1), 1.44327, supergolden 1.46557
(x^3 = x^2 + 1), 1.50159, 1.53416, 1.54522, 1.56175, 1.57015, 1.57368
-- ten recursion families in all. The Fibonacci rays (root phi > L3) already fall to
the elementary wall; the sub-L3 Pisot rays are the survivors that need
machinery. Every listed root exceeds sqrt(L3), so the ENTIRE Pisot
sub-stratum sits inside the forced collar: two independent lanes aim at
the same finite family, and whichever lands first kills it.

- **Lane A (value theory).** The seed's exponent stream W_i satisfies
  the same recurrence (plus root 1), so the generating object is a
  several-variable Mahler-type system under the monomial substitution
  of the recurrence's companion matrix -- a nonnegative integer matrix
  of spectral radius rho > 1: HYPERBOLIC, the same admissibility
  geometry that qualifies the corridor route's CF matrices, one degree
  up (the golden-ratio case is the classical Hecke-Mahler exemplar of
  that body).
- **Lane B (digit vanishing).** Each Pisot ray is a collar instance:
  its realizer-exclusion statement is the explicit residue stream's
  non-smallness -- a digit-support bar instance with a single
  parameter, no drift, no free fillers, and no seed quantifier.

## Posed sub-problems (in order; parallels the corridor's B1-B3)

- **P1 (load-bearing span; the first cheap probe).** Derive and
  2-adically verify, exactly (mod 2^400 discipline), the finite
  functional system for the plastic-ray seed under the companion
  substitution. Pure exact algebra; a FAILED derivation is itself a
  complement-shape datum (which structural feature blocks the system is
  recorded either way).
- **P2.** 2-adic admissibility at the schedule's own point, plus the
  recorded P-5 obstruction datum checked against any Mahler-method
  variant before use -- carried verbatim from the corridor route's
  fence.
- **P3 (the research-grade span).** The 2-adic value statement for the
  system's point value (p-adic Mahler variants are the candidate body;
  their print status at 2-adic points must be verified before use
  -- the corridor route carries the same verification-owed flag).

**Q1, the Pisot-ray seed statement (what landing gives, stated as the
family kill).** For each Pisot root rho in (1, L3) with its recursion
family, nu(w_rho) is not a nonnegative integer -- a finite list of
one-parameter families. Direction: WEAKER-but-informative for L527
(kills a named countable sub-stratum of the collapse complement; no
wedge statement implies L527). Bridge obligation: P1-P3 above. The
rehearsal value runs one drift rung below the census word's bar: a
landed Pisot kill exercises exactly the deposit-stream value theory the
harder drift towers demand.

## Map (the wedge face by collar and skeleton)

Not an end-to-end L527 kill: an end-to-end WEDGE-FACE closure sketch;
what remains of the tower horn afterwards is the non-wedge strata
(strip entropy cell, affine-aperiodic void, drift towers), named and
addressed elsewhere.

1. HELD -- L601 (tier 0, read live): L527 iff TIF*. Every link below is
   "nu(w) not a nonnegative integer" or realization-side on a named
   word class; this link makes the links count against the shell.
2. HELD-candidate -- the one-wall complex: the outer wedge wall is one
   pigeonhole (quality 1) read in four instrument vocabularies (shell
   lemma / block-height + LOCK / surplus-demand / exclusion-map link).
   The identification is one reconciliation sentence across the four
   records when any is next audited.
3. HELD-candidate -- the super-5/3 cone discharge, as filed on
   [[research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/_index|pd_free_stratum_discharge]],
   and the bounded-gap (L3, 5/3) corridor, killed by the block-height
   criterion on
   [[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]].
4. GAP -- the polynomial slice's value theorem.
   The degree-m cell d_i = i^2 + 1, g = 1 has every anchor eventually
   pd with rising clearances (exact positional check via L577(B)/(E),
   tier 0 read live), so the Pascal-tower extension is L527-side
   ground; the missing mathematics is a unipotent-tower value theorem
   (spectral radius 1, outside published Mahler admissibility) --
   strictly between the quasi-affine reach and the word-indexed hole.
5. GAP -- the Pisot skeleton (belongs to this route; P1-P3 above). Composes
   with the collar: both lanes aim at the same finite family.
6. GAP -- the forced collar whole (belongs to the digit-forcing program;
   this map only routes). All rays R in (sqrt(L3), L3) -- rational,
   Pisot, or irregular-with-ratio-limit -- are seed-free
   digit-vanishing statements; the collar is the bar's cleanest
   instance family, and any collar instance the bar machinery closes
   rehearses the census word's bar one drift level below.
7. GAP, the honest boundary -- the sub-collar residue
   (1 < R <= sqrt(L3)) and the structureless remainder (belongs to the
   exclusion map's terminal pose). No value-structure instrument can
   exhaust it (countability wall); the collar's freedom dial reaches
   zero at its edge, so the realization-side principle's cheapest first
   target is the collar boundary itself.

## Fences

The kill statement on any collar instance -- "the residue stream is not
conspiratorially small forever" -- is a digit-support bar instance and
belongs to the digit-forcing program: this route supplies instances,
never a bar substitute. No anchored effective engine anywhere (the
Mahler/q-difference bodies are the non-anchored lanes); every log2 3
decision is an integer power comparison. The rational-ratio rays
(canonical 3/2) are the recorded negative control: their exponent
streams live in rational-base numeration (Akiyama-Frougny-Sakarovitch
ground, Z-number-adjacent), the same shape with no Pisot exactness --
expect no import there, and use the 3/2 ray to falsify any claimed
Lane-A generality.

## Lens

Completion pair: Z_2-side integrality of nu(w) set against an R-side
(ray-ratio) stratum. Sign-site: the deposit 1 - 2^{g_r} is literally
the additive part of the forced residue (Lane B), and the
(2^{g_i} - 1) telescope weights are the normalized deposits of the
seed series (Lane A). Ghost: the statements are about residues and
2-adic addresses of actual integers -- ghost-separating by
construction (L34, tier 1, read live: the ray's abstract points carry
no 2-adic address); the conclusion is realizer exclusion through
L601's iff, never a re-coordinatization. Twin: the forced stream
negates at c = -1 and the series algebra runs verbatim with re-signed
weights -- the sign is spent at realization; divergence-side,
wall-scoped, no cycle content.
