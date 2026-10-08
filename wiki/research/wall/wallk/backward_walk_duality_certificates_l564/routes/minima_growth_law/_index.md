---
name: research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law
desc: |
  Open route: the 3-adic Lower Bound Hypothesis — off-stem census
  minima grow at the average gap, min rep >= tau^(-C') (3/2)^tau,
  the exact mirror of Rozier's published LBH. Probe legs: c'(tau)
  boundedness, one-defect/F1 closed forms with the balancing, the
  Berg–Krüppel model vs the 52-row table. An ansatz import, not a
  proof import. Leg 1 ran integer-exact: BOUNDED-TREND through
  tau = 61 (the C=1 envelope holds at every certified depth);
  legs 2-3 unrun.
tags: []
sources: []
status: open
created: 2026-07-31T09:20:00Z
updated: 2026-10-07T20:57:13Z
---

# research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law

[[research/wall/wallk/backward_walk_duality_certificates_l564/routes/_index|..]]

[[research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/evidence/_index|evidence/]]: Leg-1 evidence: the fresh exact off-stem census driver
(run_census.py, analyze.py) with its pre-registered classifier
(FORMULATION.md), certified minima and c'(tau) through tau = 61
(deepening_verdict.json, cprime_table_deepening.txt,
breadth_verdict.json) — the BOUNDED-TREND record behind the
route's leg-1 block.

***

**Status: open.** Recorded by its author; tier 0. Lead language throughout.

**The ansatz.** Pose, as the growth law behind clause (4)'s single
certificate and clause (5)'s 52-row table:

    min{ rep_{3^tau}(gamma_w) : w in {1,2}^tau off the two stems }
      >= tau^(-C') (3/2)^tau    for some C' >= 0 and all tau >= 2.

This is the exact 3-adic mirror of Rozier's published Lower Bound
Hypothesis (Rozier's
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.3]],
at the prime 2; carded as a conjecture, statement checked against the
journal print) under the dictionary
{surviving classes mod 3^tau on the binary alphabet, count 2^tau by
clause (1), average gap 3^tau/2^tau = (3/2)^tau} <-> {Rozier's classes mod 2^j
at fixed ones-count, average gap 2^((1-H(r))j)} — minima at the average
gap within polynomial corrections. The minima-law SHAPE is thereby
published territory (citation obligation: Rozier's LBH paper), while the
3-adic instance and everything below is unproved ansatz.

**Support, read from the committed census data.** (i) The certificate's
optimal pair sits exactly at the equidistribution edge: (3/2)^55 =
4.84e9 against the threshold 5e9 — log_{3/2}(5e9) = 55.079 — precisely
where the average-gap heuristic puts the first all-off-stem-clear depth;
(ii) the tabulated off-stem minima lie within [0.30, 12.9] of (3/2)^tau
across the certified depths sampled at tau = 20..54 — consistent with
tau^(±C') corrections and nothing stronger; (iii) at tau = 21 the
retained fraction below threshold matches the uniform prediction to five
significant digits (0.4779987 vs 0.4779953), and successive retained
counts decay at ~2/3, the walk's death rate. (Support pattern, not
evidence of the law.)

**What proving it would give.** Through the walk-survival equivalence, the law
is a census certificate at EVERY threshold simultaneously — survival
depth S(y) <= log_{3/2} y + C' log_{3/2} log y + O(1) — flooring the
f=1 pointwise objects at every depth (not just tau >= 55) where the
neighboring
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/f1_off_stem_census_floor/_index|f1_off_stem_census_floor]]
lead now has a single-threshold floor, and handing the
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/four_move_supply_weld/_index|four_move_supply_weld]]
lead an exponential-in-tau floor generator in place of a constant one.

**Why the published proof does not transfer (what the bridge needs).**
Rozier's proved fragment (Rozier's
[[../library/rozier_2017_lower_bound_hypothesis/theorem_2_6|Thm 2.6]], stated
for distinct-term windows with ones-ratio at most log_3 2; statement
checked against the print, proof not verified) controls the harmonic
product along the walk exactly as the mirror telescope would here (the
carry telescope of the mirror package's slack identity supplies the
3-adic half), but Rozier's deterministic drift term has no analog the class
membership controls: here 3^tau 2^(-A) ranges over [(3/4)^tau,
(3/2)^tau] on the binary alphabet and is small precisely at the minima
(the tabulated subcritical exceptions at tau = 39..43 are exactly the
drift-critical words). The residual needed input is growth of the walk
values from a small survivor — the same residual the walk-survival
reformulation already isolates. The equidistribution input is a
short-interval statement about an explicitly generated 3-adic Cantor set
(2^tau classes in modulus 3^tau read in [1, Y], Y ~ (3/2)^tau) — the
unavailable-locality wall; Rozier's own §6 discrete-log remarks
(display (36), page 22: a lower bound on 2^(-l) mod 3^k, related there
to the distribution of discrete logarithms modulo 3^k) name the
difficulty of its simplest stratum.

**The posed sub-problem (three legs, cheapest first).**
1. Compute c'(tau) = log_{3/2}((3/2)^tau / min_offstem(tau)) /
   log_{3/2}(tau) over the committed table 2 <= tau <= 53, and extend
   the census past 53 at a raised threshold (the claim's roadmap already
   carries the extension). Bounded, slowly varying c' is the 3-adic
   mirror of Rozier's C ~ 1; a drifting c' KILLS the ansatz as posed.
2. Derive closed forms for the one-defect/F1 words by the carry
   telescope (the stems' method; the F1 identity m(w)+5 = 3^(2k2+1) M
   on the neighboring census-floor lead supplies the 3-adic
   divisibility half) and run the Archimedean/3-adic balancing — either
   an unconditional tau-exponential floor on that sub-family (a proved
   fragment of the law) or the discrete-log obstruction, filed with
   Rozier's §6 display as its published name.
3. Fit the Berg–Krüppel asymptotics (J. Anal. Appl. 17 (1998), the
   explicit t -> 0 law for Wirsching's W_3 invariant density, whose
   state variable is the normalized excess — the binary/low-excess
   corner is exactly this chapter's stratum) against the 52-row minima
   table: a falsifiable predicted curve even unbridged; the uniformity
   leg files heuristic-until-bridged, exactly as Wirsching's book files its
   conjectures.

**Leg-1 record (integer-exact, finite; lead language).** The census was
freshly recomputed — never read from the committed table — to threshold
5e9 / depth 56 and then 1e11 / depth 70 (evidence/: FORMULATION.md
pre-registers the finite classifier before computation; run_census.py +
analyze.py; deepening_verdict.json + cprime_table_deepening.txt). Exact
off-stem minima certified for every 2 <= tau <= 61 (m_54 = 971,546,410
is the first depth past the committed 2..53; m_61 = 79,985,151,334);
every certified row satisfies the pre-registered integer-exact C=1
envelope m_tau 2^tau tau >= 3^tau; and c'(tau) on 55..61 ranges
approximately -0.315..0.031 against the known high point
c'(54) ~ 0.301, with no upward record drift — the pre-registered
verdict is BOUNDED-TREND at range 61. The ansatz as posed survives its
cheapest trend killer. This is finite backward-census evidence only: it
neither proves the infinite law nor changes the sign-site analysis below.
Legs 2 and 3 remain unrun.

**Sign-site, tagged plainly.** The SHAPE (minima at the average gap) is
sign-blind — the mirror family has its own surviving classes and the
same counting; what consumes the +1 is the stems' closed forms, the
carry c_w, and the witness arithmetic (the slack identity's Q_w >= 0 is
the plus-side datum). L34 one-liner, answered although no kill is
claimed: the instrument consumes the genuine map's mod-3^tau class
arithmetic, which the constant-stride ghost lacks — but its outputs are
backward-census facts, not forward-orbit exclusions, which caps what
any success here can establish about the wall on its own.
