---
name: theory/g2_divergence/b1/L189_regime1_window_discrepancy
desc: |
  L189 (Regime-I theorem): every divergent positive Syracuse orbit
  has prefix ratios R_j = 3^j/2^{e_j} unbounded above -- any
  one-sided band R_j <= 6^W is contradictory past a certified
  p*(x_0, W), and the running max obeys the corridor
  max_{j<p} R_j > p^(5/6)/((4947/1000) x_0) at every p. Consequence:
  no divergent positive C-orbit has window discrepancy bounded
  above -- every divergent positive C-orbit is regime I. Proved;
  map: Syr, C consequences via the bridge lemma.
tags: []
sources: []
id: L189
statement: |
  Syracuse map on odd positive integers: Syr(n) = (3n + 1)/2^{v(n)}
  with v(n) = v_2(3n + 1). Along the orbit x_0, x_1, ... write v_j
  for the j-th block valuation, e_j = v_0 + ... + v_{j-1} (e_0 = 0),
  and R_j = 3^j/2^{e_j} (exact rational; R_0 = 1); R_j = 6^{D_j}
  defines the prefix discrepancy D_j (display only -- every
  load-bearing comparison is between rationals by integer
  cross-multiplication). Let x_0 be an odd positive integer whose
  Syracuse orbit is divergent (equivalently: whose orbit values are
  pairwise distinct; equivalently: not eventually periodic).
  (1) One-sided band kill, explicit: for every integer W >= 0 let
  p*(x_0, W) be the least integer p >= 1 with
  p^5 1000^6 > (4947 x_0 6^W)^6 (integers). Then for every
  p >= p*(x_0, W) the hypothesis "R_j <= 6^W for all j < p" is
  FALSE. Hence sup_j R_j = +infinity. The hypothesis bounds R_j
  from ABOVE only -- no floor on R_j is used -- so the kill covers
  orbits with arbitrarily deep downward excursions.
  (2) Quantitative corridor: for every p >= 1, with
  B_p := max_{j<p} R_j: B_p > p^(5/6)/((4947/1000) x_0) (certified
  form; analytic form B_p > p^(5/6)/(3 e^(1/2) x_0)). Integer
  certificate form: (num(B_p) 4947 x_0)^6 > p^5 (1000 den(B_p))^6.
  (2b) Prefix-scoped remark: (2) holds verbatim for ANY p >= 1
  pairwise-distinct odd positive integers x_0, ..., x_{p-1} forming
  a Syr orbit prefix -- divergence of the full orbit is not needed.
  (3) Consequences on the charter map C (C(n) = n/2 for even n,
  3n + 1 for odd n; window multiplier M = 3^k/2^e = 6^D at a cut
  with k odd and e even steps done; window discrepancy quantifies
  over ALL windows of the itinerary): no divergent positive C-orbit
  has window discrepancy bounded above. In the regime trichotomy of
  L44, every divergent positive C-orbit is REGIME I: the two
  bounded-above strata (regime II proper and the crash stratum) are
  empty of divergent orbits. [map: Syr for (1)-(2b); C for (3), via
  the bridge Lemma S of _proof.md]
status: proved
tier: 0
depends_on:
  - L92
  - L29
  - L63
  - L44
created: 2026-07-23T21:41:19Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L189_regime1_window_discrepancy

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_proof|_proof]]: Proof of L189 (the Regime-I theorem): the bridge Lemma S between
divergent C-orbits and divergent Syracuse traces; the linear floor
on the orbit product under a one-sided band (L92 identities); the
sublinear packing cap over pairwise-distinct odd positive values
(L29 + L63); the certified contradiction threshold p*(x_0, W) with
the exact e^(1/2) < 1649/1000 chain; the corridor and its
prefix-scoped fence; and the regime consequences on C.

[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/_index|evidence/]]: Machine evidence for L189: L92-identity replays and corridor
integer certificates at every prefix of the 27 and 703 orbits
(the (2b) form), the exact e^(1/2) < 1649/1000 chain, p*
minimality and assembled contradictions at four (x_0, W) samples,
the level-1 marginal-band control (p_cross = 22 <= p* = 59), the
3x-1 and 5x+1 sign controls, and the packing-cap transcription
range. 38 checks, exact arithmetic, no floats.

***

**Significance.** This is the divergence-shape theorem of the area: it
does not exclude divergence, it constrains what divergence must look
like. A divergent Syracuse orbit cannot ride inside any fixed
multiplicative band -- its prefix ratios R_j = 3^j/2^{e_j} must break
above every ceiling 6^W, at an explicitly certified block index
p*(x_0, W), and the running max must dominate the growing corridor
curve p^(5/6)/((4947/1000) x_0) forever. On the charter map this
empties two of the three strata of the regime trichotomy of
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44]] (whose
frame defines regime I as window discrepancy
unbounded above): divergence confined to a two-sided band (regime II
proper) and divergence with discrepancy bounded above but not below
(the crash shapes) are both unrealizable by positive orbits -- every
divergent positive C-orbit is regime I.

**How the proof works.** Two forces collide on the product
P_p = prod_{j<p} (1 + 1/(3 x_j)). The renormalized value identity
([[theory/spine_potential/L92_renormalized_value_identity/_index|L92]], the
exact additive and product identities this proof replays and
re-derives in full) converts a one-sided band R_j <= 6^W into a floor
on P_p that is LINEAR in p. Distinctness of the orbit values (the
value-repeat dichotomy of
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]) feeds the
packing cap of
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]: P_p over p
pairwise-distinct odd
positive integers is at most the product over the p smallest odd
positive integers, which is SUBLINEAR (at most e^(1/2) p^(1/6)).
Linear beats sublinear at an explicit, certified index -- the
contradiction. The corridor (2) is the same tension read
quantitatively, and the C-side consequence (3) rides a bridge lemma
(Lemma S in [_proof.md](_proof.md)) identifying divergent C-orbits with
divergent Syracuse traces and anchored-window multipliers with the
R_j.

**The excursion profile (the theorem as an instrument).** Part (2) is
a NECESSARY excursion demand every divergent orbit must satisfy, and
it is usable as a kill-only bar against any described divergence
candidate:
[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_index|L192]] is that
demand extracted as its own instrument claim -- the tabulated demand
curve, its multiplicative cadence, worked kill shapes, and the
honesty rider (the bar can only kill, never admit -- it is sign-blind
by shape).

**Honesty: what this claim does not say.** No statement about
eventually periodic (in particular convergent) orbits -- they exit via
the distinctness hypothesis, exactly where the 3x-1 Syracuse cycles
{1, 5, 17} and every convergent 3x+1 orbit live; no cycle exclusion is
attempted or implied. No emptiness of regime I: divergence is not
excluded, its shape is constrained. No transport of any exclusion to
3n-1 or 5n+1: the -1 analog dies by positivity (the additive channel
points down, no linear floor forms), and genuine 5x+1 divergence is
drift-driven with unbounded-above discrepancy, correctly untouched.
The corridor constants are certified, not sharp (at x_0 = 1, W = 1 the
true linear-floor/packing crossing is p = 22 against the certificate
p* = 59).

**Where order and integrality enter.** Exactly once: the packing step
consumes "p pairwise-distinct odd positive integers are, sorted, at
least 1, 3, 5, ..., 2p - 1". Every other step -- the identities, the
band algebra, the threshold arithmetic -- holds over the reals. This
is the discreteness consumption the real-relaxation barrier mandates
for any uniform exclusion (L5's mandate, cited in plain text; context,
not load-bearing).

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained up to its cited ingredient claims (L92, L29, L63 --
all filed in this corpus and consumed at their stated content, linked
above at their consumption sites).
`evidence/main.py` replays the identities and the corridor's integer
certificate at every prefix of the Syracuse orbits of 27 and 703,
certifies the e^(1/2) < 1649/1000 chain, computes p* minimality and
the assembled contradiction for four (x_0, W) samples, runs a
synthetic marginal-band control (a level-1 band word whose forced
linear floor crosses the exact packing product at p = 22 <= p* = 59),
runs the sign controls (3x-1 cycles, b = -1 identity, 5x+1 ratio
blowup), and verifies the packing-cap transcription on a range.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L189 as the regime synthesis of its bad-set lane: every divergent
positive orbit is Regime I, the crash stratum empty]].

**Standing.** Proved by the self-contained composition in
[_proof.md](_proof.md): the ingredient claims are consumed at their stated
interfaces, the joins are re-derived in full, and the machine leg is green. The
claim is recorded by its author (tier 0). This card describes a fresh-context
refutation review that matched the filed statement to the registry row on every
constant and clause (part (2b) verified as verbatim page-of-record content, not
silent strengthening); re-derived every load-bearing step (both L92 identities
by induction, the exact e-certificate chain, the Lemma-S anchored interleaving,
the Step-5 trichotomy discharge); confirmed both evidence modes green with
mutation probes convicting red and fast on the e-constant, identity-replay, p*,
and band constants; and mounted original attacks (a 3.2-million-certificate
fresh-region corridor sweep, a new band-persistence attack shape with worst
run/p* = 0.0385, eight record climbers, and a p* second route by pure bisection)
that failed to refute the claim. One evidence-tightness note stands: the
corridor EXPONENT's teeth live in evidence leg 6's packing-range certification,
not in the orbit-ride leg (any orbit reaching 1 has p far below the corridor
scale, so a strictly-stronger-exponent mutant of leg 2 stays green by structural
data slack; leg 6's constant is mutation-convicted). The review's harness is
retained verbatim under
[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade; no record of the review (subject
revision, paths read, verdict, grade) is retained, so it confers no tier.

## Roadmap

The delivered band kill, the corridor, the Regime-I consequence, the
described scrutiny, and the L192 instrument extraction are folded
into the standing prose. The verification record and one note stand:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader. The review described in Standing has none; its retained
  harness is a leg, not a report.
- [ ] Evidence-tightness note stands: the corridor EXPONENT's
  mutation teeth live in evidence leg 6's packing-range
  certification, not in the orbit-ride leg (structural data slack).

**Next:**

1. Close the evidence-tightness note: give the orbit-ride leg
   exponent teeth of its own, or record why leg 6's coverage
   suffices.
2. Sharpen the certified corridor constants toward the analytic
   boundary -- the record shows the true crossing p = 22 against the
   certificate p* = 59 at (x_0, W) = (1, 1); certified, not sharp.
