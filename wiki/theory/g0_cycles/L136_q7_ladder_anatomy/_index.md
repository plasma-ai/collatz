---
name: theory/g0_cycles/L136_q7_ladder_anatomy
desc: |
  L136 (q7 ladder anatomy): exact anatomy of the Q7/Hercher per-m
  ladder -- epsilon floor, flip threshold exponential in m,
  unconditional per-round cap, monotone weakening of every per-m
  input -- plus the R4 no-go in witness form (explicit convergents of
  log_2 3 satisfy the entire published input family for EVERY
  m >= 92, exceptions empty; the two escapes it names are floor
  growth and inputs that see the parity word), the m = 92 stall
  postdiction, and the certified exponential floor-growth law.
  Proved; map: T.
tags: []
sources: []
id: L136
statement: |
  Shortcut map T; margin Lambda = n ln 2 - K ln 3; delta = log_2 3
  (the ceiling base); X_0 = 695*2^60, entry E = 7*10^11,
  LG = log_2((162/97) X_0), S(j) = (delta^j - 1)/(delta - 1);
  Q7 round map (m2*, B1, v, eps) as on _proof.md. Parts A-D, exact
  anatomy of the per-m ladder: (A) epsilon floor: below the flip
  with 1 <= m2* <= m - 1 (equivalently K >= m LG),
  eps >= B1/(3 K ln 2) >= 73/(162 ln 2 * K X_0). (B) flip threshold:
  m2* = m iff K >= T_flip(m) = S(m) LG >= delta^(m-1) LG,
  exponential in m. (C) unconditional per-round cap: the Lemma-22
  output obeys K' <= floor(1/eps) + 1, so one round multiplies K by
  at most ~1.16 X_0/(m - m2*) (and <= ln 2 * X_0 at m2* = m - 1),
  and reaching the flip needs Omega(m) rounds; the gap between this
  cap and the observed sqrt-scale gains is a calibration
  observation, not a claim. (D) monotone weakening: every input of
  the per-m system (Cor-5 margin, Thm-21/Q7 B1 floor, ceiling,
  entry, floor, any true margin lower bound f(K)) weakens or stays
  fixed as m grows at fixed floor. Implementation acceptance-gated:
  all seven printed [H] Thm 23 rounds reproduced exactly. Part E, R4
  no-go theorem (witness form): at X_0 and E as published, explicit
  upper-side convergents of delta below T_flip(92) satisfy the
  ENTIRE published per-m input family F simultaneously for EVERY
  m >= 92, exceptions EMPTY -- q = 77692117359936589403 (the m = 92
  ladder's own stall value) and q = 205632218873398596256 each cover
  all m >= 92 (certified checks W1-W3 + monotone transfer);
  F = {any true two-log margin lower bound f(K); Cor-5 + Thm-21/Q7
  margin upper bounds; floor; m-free entry; SdW ceiling with range
  anatomy; CF/denominator quantization; the L5 real chain layer}.
  Hence NO derivation within F excludes ANY m >= 92 at this floor --
  a fortiori "all but finitely many m" is unreachable within F. Two
  kinds of input outside F are named: (N1) floor growth and (N2)
  inputs that see the parity word or the run profile. The list is
  not claimed to be complete. Rhin-tail
  corollary: witnesses exist unconditionally (no CF computation) for
  all m >= 18823 at this floor. Part F, postdiction (exact runs):
  the ladder STALLS at m = 92 at the published floor -- rounds 1-5
  identical to m = 91, round 6 fixpoints at K = 7.769e19, ~3.9 below
  T_flip(92), ~4.4 below ceiling(92); the stall K falls as m grows
  (2.74e19 at m = 100-110, 4.64e18 at 120-200). Hercher's frontier
  m <= 91 is the mechanism's exact stall boundary at this floor, one
  CF cell of delta from the wall. Floor-growth law (F'): excluding m
  within F requires X_0(m) > (73/(162 ln 2))
  (T_flip(m)/C^14.3)^(1/176.89) = delta^(m/176.89 (1+o(1)))
  (certified constants, Rhin exponent chain); the exact runs show
  the true need is delta^m-scale, verification cost 2^(0.66 m).
  [map: T]
status: proved
tier: 0
depends_on: [L2, L3, L5, L116, L183]
created: 2026-07-23T16:50:00Z
updated: 2026-11-30T19:38:10Z
---

# theory/g0_cycles/L136_q7_ladder_anatomy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L136_q7_ladder_anatomy/_proof|_proof]]: Proof of L136: the exact anatomy of the Q7/Hercher per-m ladder --
the epsilon floor (A), the exponential flip threshold (B), the
unconditional per-round cap (C), monotone weakening of the whole
per-m input family (D), the witness-form R4 no-go with empty
exception list (E), the stall postdiction (F), and the certified
floor-growth law (F').

[[theory/g0_cycles/L136_q7_ladder_anatomy/evidence/_index|evidence/]]: Machine evidence for L136: the seven-round calibration gate
reproduced exactly, the Part A floor, the corrected flip-vs-ceiling
band, the Lemma-22 mechanism against Stern--Brocot, the m = 92
stall replay, witness checks W1-W3 with the m = 91 negative
control, the Part D transfer leg, four coverage tails certified
minimal, the F' boundary M_1 = 18823 two-sided, and mutation
falsifiability. Certified interval arithmetic, no floats; ~7 s
(--quick ~2 s).

***

**Conventions.** Shortcut map T; a cycle traversal has n steps, K odd
members, and m maximal odd runs (local minima);
Lambda = n ln 2 - K ln 3 is the natural-log margin;
delta = log_2 3 = 1.58496... is the Simons--de Weger ceiling base
(letter trap: delta is NOT the margin). X_0 = 695 * 2^60 is the
verification floor this claim runs, E = 7 * 10^11 the m-free entry
bound, LG = log_2((162/97) X_0) (certified 70.18...), and
S(j) = (delta^j - 1)/(delta - 1). The Q7 round map -- the published
per-m exclusion machinery as a formula -- is displayed on
[_proof.md](_proof.md). Floor provenance: the held arXiv v3 of
Hercher's paper prints X_0 = 704 * 2^60 (Definition 4, p. 2, and the
proof of Theorem 23, p. 15); 695 * 2^60 is the floor
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] attributes
to the journal version, which the held copy does not show, so
"published floor" on this page means that attribution.

**Significance.** Parts A-D dissect the machinery that produced the strongest
published per-m cycle exclusions and expose why its reach in m is
frontier-shaped: the interval width has an unconditional floor below the flip
(A), the flip threshold is exponential in m (B), each round's gain is capped
(C), and -- the structural core -- every single input of the per-m system loses
strength as m grows (D). Part E converts that anatomy into a theorem-grade
no-go: an explicit pair of 20- and 21-digit convergents of delta satisfies
every constraint the published family F can bring to bear, simultaneously for
every m >= 92, so NO derivation inside F -- including one using any future
improvement of two-log margin constants -- excludes any single m >= 92 at the
published floor. The exceptions are empty. So an exclusion of any m >= 92 at
this floor must use an input outside F, for the whole transfer family and not
for the flat case only. The page names two kinds of such input, (N1) floor
growth and (N2) inputs that see the parity word or the run profile, and does
not show that there is no other.
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0)]]
uses one: a ceiling on K at m = 92, about 5.29 * 10^19, from exhaustive
finite checks on pairs of consecutive runs, in place of the published ceiling
that F contains. It lies below both witnesses of Part E. It sees the run
profile, so it is of kind (N2) as the proof page defines it, though it is a
ceiling on K and not a bound on the margin.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0)]]
has such ceilings, all below 5.55 * 10^19, for every m from 92 to 98. Part F closes the loop with a
postdiction: the published frontier m <= 91 is reproduced to the round as the
mechanism's exact stall boundary, one continued-fraction cell of delta from the
wall. F' prices escape (N1): certified exponential floor growth, with the exact
runs showing the true cost is delta^m-scale (verification cost 2^(0.66 m) per
unit of frontier). The doors record the two escapes:
[[research/g0_cycles/q7_ladder_anatomy_l136/doors/floor_growth/_index|floor_growth]]
(dormant: possible in principle, priced exponential) and
[[research/g0_cycles/q7_ladder_anatomy_l136/doors/word_aware_margin/_index|word_aware_margin]]
(open: the one lane the no-go does not touch).

**Part labels are frozen.** The E-part (the witness no-go) is cited
by the wedge/EffPow lineage under exactly this label; consumers
reference "L136 Part E" and the check names W1-W3. Do not renumber.

**Honesty: what this claim does and does not exclude.** Parts A-D and
F are exact anatomy of ONE mechanism at ONE floor: they exclude
nothing and assert nothing about other derivations. Part E is the
negative that does the work, and it is scoped precisely: it
quantifies over derivations consuming only the named family F --
margin lower bounds that see K alone, the published margin upper
bounds, floor, entry, ceiling, CF quantization, and the real chain
layer. Word- and profile-resolved inputs are outside F by
construction; nothing here bears on them. The no-go is proved against
the integer system (the witness satisfies the quantization layer),
not merely a real relaxation. No CF-regularity assumption on delta
appears anywhere: the calibration-vs-cap gap observation in Part C is
explicitly logged as a non-claim.

**Statement provenance and reconciliation.** The registry statement
(Parts A-F above) is the claim, taken verbatim from the author ledger
at the source; the proof-page prose at the source carried three
confirmed errata, all display-level and none touching the registry
statement: a "flip below ceiling for every m >= 80" aside (false at
80..85; the certified first m is 86, in the 1.3993 ceiling band --
Part B here states the corrected fact), an LG parenthetical printed
as 69.86 (certified 70.18, pinned by the evidence), and a T_flip(91)
display of 1.905e20 (certified 1.90905e20). This rewrite states only
the certified values. One display difference between row and page is
harmless and resolved toward the stronger form: the row lower-bounds
T_flip(m) by delta^(m-1) log_2 X_0, the proof gives
delta^(m-1) LG >= delta^(m-1) log_2 X_0 (LG > log_2 X_0); Part B
states the latter. The Hercher Thm 21 input is consumed at printed
strength, which L183's part C proves (the author's corrigendum,
re-derived); L183's Thm 21' repair also covers this consumer per its
machine-checked consumer map (Thm 23 and Cor 24 rows 1-3 are the
only Thm-21 consumers), though Thm 21' alone does not formally imply
printed Thm 21. Two non-blocking display notes from
the source review (a Part C display constant; a part-label locus)
are absorbed here by stating the certified constants directly.

**How to verify.** [_proof.md](_proof.md) proves Parts A-E and F' and
specifies the exact-run content of Part F; A-C are elementary given
the round formula, D is the monotonicity chain, E composes W1-W3
with D's transfer, F' composes the printed Rhin form with the
convergent identity. `evidence/main.py` re-runs every machine leg in
certified exact arithmetic (outward-rounded dyadic intervals; no
floats on any claim-bearing path): the calibration gate -- all seven
printed [H] Thm 23 rounds reproduced exactly, the implementation's
acceptance condition -- plus the Part A floor, the corrected Part B
band comparison and pinned enclosures, the Lemma-22 least-denominator
mechanism against Stern--Brocot, the m = 92 stall replay and ratio
pins, W1-W3 for both witnesses with the m = 91 negative control, the
Part D transfer leg, the four coverage tails certified minimal, the
F' boundary M_1 = 18823 certified two-sided, and mutation
falsifiability of the harness. The default run, ~7 s, includes the
stall sweep to m = 200 and the F' floor samples; `--quick` omits
them (~2 s).

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
integer cycle-equation frame]] and
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 supplies the narrow
margin window]] used by the Q7 ladder.
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5 supplies the
scale-free real-chain witnesses]] in Part E,
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 pins the
Simons--de Weger ceiling constants and their range]], and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 supplies the
consumer-checked repair of Hercher's Theorem 21]]. The
[[../library/hercher_2023_no_mcycles_91/_index|cycles shelf holds Hercher's paper
behind the repaired Q7 provenance]], while the
linear-forms shelf lists [[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons--de Weger’s Lemma-12 source]] and [[../library/rhin_1987_pade_effective_measures/_index|the Rhin source chain (card: claims checked; proof not verified)]]
consumed by the ceiling and F' calculations.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
published per-m exclusion ladder and its two escape lanes]].

**Standing.** Proved: the proofs re-derived on this page's terms and the
evidence green. External inputs consumed at printed strength and not re-proved
here: the Q7 round formula's constants (Hercher Thm 21 as repaired by L183,
Lemma 22, Thm 23), [SdW] Lemma 12 in printed form, and the ceiling range anatomy
as pinned by L116. No tier on this claim certifies those printed inputs, as
everywhere in the ladder family. Author-recorded (tier 0): no independent
verification record (revision, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof and evidence named here.

## Roadmap

The delivered anatomy and no-go are recorded in Standing. The two
escapes it names remain:

- [ ]
  [[research/g0_cycles/q7_ladder_anatomy_l136/doors/word_aware_margin/_index|word_aware_margin]]
  -- escape (N2): margin lower bounds that see the parity word, an input
  class outside the family F.
- [ ]
  [[research/g0_cycles/q7_ladder_anatomy_l136/doors/floor_growth/_index|floor_growth]]
  (dormant) -- escape (N1), priced exponential by the F' law.

**Next:**

1. Word-aware margin: any true bound coupling Lambda to run
   structure rather than K alone is outside F and re-opens per-m
   transfer -- of the two lanes named, the one whose strength can
   grow with m.
2. Leave floor growth dormant at its recorded price: verification
   cost 2^(0.66 m) per unit of frontier.

## Research

Approaches and exploratory work concerning L136 are collected in
[[research/g0_cycles/q7_ladder_anatomy_l136/_index|its research collection]].
