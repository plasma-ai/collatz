---
name: theory/g0_cycles/L116_sdw_ceiling_anatomy
desc: |
  L116 (SdW ceiling anatomy): in the Simons-de Weger ceiling family,
  delta^m (delta = log_2 3) enters only as the chaining exponent of
  the one-step height estimate -- the exponential-in-m character is
  real-admissibility of delta-geometric minima towers, the sole
  integrality input the run condition 2^(k_i) | z_i + 1. Flat-case
  ceiling proved above any published floor: K < m(log_2 R +
  14.3 log_2 K + c*), c* < 8.26; the residual gap after any total
  tower kill is quantified. Proved; map: T.
tags: []
sources: []
id: L116
statement: |
  SdW ceiling anatomy (shortcut map T(x) = (3x+1)/2 for odd x, x/2
  for even; delta := log_2 3; for a nontrivial positive T-cycle with
  K odd steps, n total steps, and m circuits with run-start minima
  z_1, ..., z_m, the margin is Lambda := n ln 2 - K ln 3 -- delta is
  the SdW exponent base, NOT the margin). (A) Anatomy/reduction: in
  the Simons-de Weger ceiling chain the factor delta^m enters solely
  as the chaining exponent of the one-step height estimate
  x_{i+1} < b^delta x_i^delta composed m times; the
  exponential-in-m character of the ceiling family is exactly the
  real-admissibility of delta-geometric minima towers (the profile
  family T-real(m)), and the chain's sole integrality input is the
  2-adic run condition 2^{k_i} | z_i + 1. (B) Flat-case ceiling,
  proved: any nontrivial positive T-cycle with least element
  x_min >= 3.3e4 -- in particular any cycle above a published
  verification floor (SdW's X_0 = 5*2^60, Barina's 2^68/2^71) --
  with minima spread R := z_max/z_min satisfies 2^{K/m} <
  (2/3) e^{13.3*0.46057} R K^{14.3}, equivalently K < m (log_2 R +
  14.3 log_2 K + c*) with c* := 13.3*(0.46057/ln 2) + 1 - log_2 3
  = 8.2523... < 8.26 (floor-free the same chain gives c*_free =
  13.3 + 1 - log_2 3 = 12.71503... < 12.72); hence
  polynomially confined spread R <= m^c forces K = O(m log m) -- a
  total tower kill converts the family ceiling m delta^m to
  m log m. (C) Residual gap, quantified: even a TOTAL tower kill
  leaves the window 1.7095 m < K < m (14.3 log_2 K + log_2 R + c*)
  open for all large m; closing it needs either (N1) floor growth
  K > ~14.3 m log_2 K or (N2) an m-aware margin lower bound, and
  polynomial-type linear-forms bounds Lambda > (cK)^{-A} always
  reproduce the log_2 K term; the flat crossing is sign-blind, so
  the +1 input must enter through tower realizability or floor
  growth. [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T17:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L116_sdw_ceiling_anatomy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_proof|_proof]]: Proof of L116: the anatomy reading of the printed SdW chain
(part A), the five-step flat-case derivation -- run-start minima,
the run-condition product bound, the margin bound from the cycle
product, the two-log lower bound at printed strength, the crossing
-- with the bootstrap on the corrected Theorem 3(d) range split
(part B), and the residual-gap quantification with the min-form
remark (part C).

[[theory/g0_cycles/L116_sdw_ceiling_anatomy/evidence/_index|evidence/]]: Machine evidence for L116: certified two-sided enclosures of the
constants of record (c*, c_2, the intermediate line, with the
pre-correction transcription values falling outside), the 0.46057
rounding-direction certificate and part-B floor-hypothesis
arithmetic, the seeded run-condition chain,
the cousin sign audit, the m = 100 flat-fixpoint and tower-ceiling
enclosures, the corrected range-split bootstrap certificates, and
the two-sided floor-window crossover. Exact arithmetic only.

***

**Significance.** This claim is the pricing anatomy of the entire
Simons-de Weger ceiling lineage -- the family of bounds
K < k m delta^m that every downstream quantitative argument in this
area consumes (the Hercher ladder stall of
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]] and, through it,
the W92* endgame's C8 input). It answers, exactly, the question
"where does the exponential in m come from, and what would it take
to remove it": the exponential is not a lattice count and not a
per-block product but the m-fold composition of one real one-step
height estimate, whose only integrality input is the run condition
2^{k_i} | z_i + 1. Everything else in the chain is real-variable and
sign-blind. Consequently the family ceiling is exactly as strong as
the realizability of delta-geometric minima towers: forbid them
(polynomially confine the spread R) and the ceiling collapses from
m delta^m to m log m -- part (B) proves this flat-case collapse as
a theorem about T-cycles above any published verification floor
(x_min >= 3.3e4 suffices; the floor enters only through printed
Lemma 12's fudge, and floor-free the collapse survives at the
weaker c* < 12.72). What no spread
confinement can do is close the remaining window; part (C)
quantifies that residual gap and names the only two inequality
shapes that would close it.

**Provenance and constants.** The printed inputs are from the
Simons-de Weger m-cycle theorem lineage (the paper's Lemma 4 /
Corollary 5, Lemma 6, Lemma 7, Lemma 12, Theorem 3(d), and the
continued-fraction champion table; the two-log lower bound is
Rhin's). Each printed constant is carried exactly: the one-step base
b = (1 + X_0^{-1})/2^{1/delta} = 0.64576..., the chained-ceiling
constant c_m < 0.30577 for m >= 30, the two-log exponent constant
13.3 with 0.46057 rounded up from ln delta (the rounding direction
absorbs the printed 1.000001-grade fudge), the asymptotic ceiling
slope k_1(m) decreasing to 15.107..., and the Theorem 3(d) range
anatomy: ceilings 1.3993 m delta^m (78 <= m <= 90, the one
floor-DEPENDENT range -- lattice survivors die as the verification
floor grows), 1.4784 m delta^m (91 <= m <= 515619), 15.109 m delta^m
(515620 <= m <= 527875034), 15.108 m delta^m (m >= 527875035), all
three later ranges floor-free up to negligible fudges; lower bounds
1.1173e17, 7.5311e11, 9.0240e8 per range, and K > 1.7095 m as the
only m-GROWING floor (last range). The m-free floors are
conditionality-split: K > 1.375e11 is conditional on BOTH the 2^71
verification floor and Hercher's Corollary-29 computation, a
program-reliance leg (L4 territory; L4's conditionality is dual),
K > 7.20e10 stands on the published Hercher corollary
(arXiv:2201.00406v3 = JIS 26 art. 23.3.5, Cor 24 last row).

**Border provenance (the paper's own commentary).** The closing
section of the Simons-de Weger preprint (Sec. 8, p. 16) prices each
range border of Theorem 3: the 75/76 border tracks the size of the
verification floor X_0, the 77/78 border only the space spent
listing candidate solutions, the 90/91 border both X_0 and the
lattice computation spent on finding small points, and the
515619/515620 border how far the continued-fraction expansion of
delta is computed. So every border -- unlike the three later
ceilings themselves -- moves with floor or computation. The same
section mentions a border "m = 343 118 772/343 118 773 in Theorem
3(d)" that appears nowhere in the printed theorem or its corollary
(the corresponding printed border is 527 875 034/527 875 035): a
leftover from an earlier version's floor, an internal inconsistency
of the preprint, immaterial to every bound consumed here.

**Correction history folded in.** Two errata are folded silently
into the proof, in corrected form. First, the bootstrap in part (B)
originally cited the constant 1.4784 for ALL m >= 91, but its
printed range is 91 <= m <= 515619 only; the corrected bootstrap
splits the range (1.4784 m delta^m below the border, 15.109 m
delta^m above) and in both ranges K < 2^{2m}, so log_2 K < 2m and
the O(m^2) -> O(m log m) bootstrap conclusion is unchanged -- the
theorem and corollary statements were never affected. The range
anatomy above records the border as a boundary fact. Second, an
intermediate line for c* once printed 8.837337/8.252375, a
sixth-significant-figure transcription slip; the certified values
are 8.837345.../8.252382..., and the evidence pins both two-sidedly
(the slipped value falls outside the enclosure). The claim-level
bound c* < 8.26 was always safe.

**Dependency reconciliation.** The registry carries this claim with
no in-tree dependencies and the printed inputs named in-statement;
the proof page consumed the cycle-equation admissibility fragment
(the minimum odd element) and the product identity fragment. Both
fragments are one-paragraph derivations, so the proof here
re-derives them inline and keeps `depends_on` empty; the kinship is
to [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] and
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]], and the
discipline frame (which layer may see which input) is L5's. The
conditional cycle-length floor K > 1.375e11 used in the window
arithmetic below is L4 territory and enters only prose-conditionally.

**The floor window (standing arithmetic).** Against the flat ceiling
at maximal polynomial confinement R = m, the conditional floor
1.375e11 keeps the window K in (1.375e11, m(15.3 log_2 K + c*))
empty for small m -- the floor exceeds the flat ceiling -- and the
crossover m*, where the window first opens, is certified two-sidedly:
2.3e8 < m* < 2.6e8 (i.e. between 10^8.36 and 10^8.42; the coarser
"roughly 10^8.5" reading is about 0.1 dex generous). Above m* even
the conditional floor leaves the flat window open, which is part
(C)'s point: floors of fixed size cannot close a window whose lower
edge grows only linearly in m.

**The window coefficient across the corpus.** Part (C)'s lower edge
K > 1.7095 m enters this page purely as the printed Theorem 3(d)
last-range constant; the same four decimals are elsewhere in the corpus
the certified floor of the supercritical-supply rate 1/(delta - 1) --
odd steps per net unit of 2-adic budget.
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|L546(a)
certifies the strict bracket 1.7095 < 1/(delta - 1) < 1.7096 by exact
integer powers and proves the divergence face's gap-forced floor --
g > (j - 1)/(delta - 1) for any expensive returned window (excess
D >= 2, an antecedent L546 fences as having no known witness) --
whose carry-capacity pinch is the divergence-side mirror of part
(B)'s sign-blind flat crossing]];
[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544(c)
records the same floor as the AM-9 complexity-slope kill, reconciled
to L402's canonicalization threshold as the supercritical word-supply
rate]]; on the tower front,
[[theory/g1_tower/L379_break_rewrite_dissolved/break_ledger|L379's break
ledger carries the same rate as the twin mean-depth floor, with its
certified 41/24 downward rounding]]. The identification is
navigation, not standing: it hands the
window coefficient an in-corpus, transcendence-free certificate of
value beyond the printed decimal, and flags that any m-aware
sharpening at the N1 and N2 doors has a j-aware candidate mirror on
the divergence face's gap floor — a margin instrument beating the
rate on one front names its target shape on the others.

**How to verify.** [_proof.md](_proof.md) contains the full five-step
derivation and the sign audit. `evidence/main.py` re-verifies every
numerical claim with exact arithmetic (int/Fraction; certified
ln 2 / ln 3 enclosures; all delta^m comparisons as integer power
comparisons): the c*/c_2 enclosures, the rounding-direction
certificate for 0.46057 with the part-B floor-hypothesis
arithmetic (budget, x_min thresholds, c*_free), the step-2 chain
on seeded run-condition
tuples, the cousin sign audit (the -1, -5, -17 cycles), the flat
fixpoint enclosure at m = 100 (crossover K* in (20900, 21700)
against the tower ceiling ~1.48e22 at the same m), the range-split
bootstrap certificates, and the floor-window crossover enclosure.
Runtime is seconds.

**Standing.** Proved (parts A-C as stated). Holding at tier 1: an
independent fresh-context refutation review -- constant-identity and
rounding-budget re-quantification, a from-scratch cousin audit
(-1/-5/-17), integrality-input stress that surfaced and repaired the
part-B floor-hypothesis statement, m = 1 validity of the five steps, and
the printed range labels and erratum enclosures re-checked against
v1.44 -- failed to refute the claim. The anatomy is a
theorem about the printed chain; the flat-case ceiling holds above
any published verification floor (x_min >= 3.3e4 suffices,
floor-free at c* < 12.72), matching the floor discipline the page
applies to every other conditional input; the residual gap is
exactly quantified. The three
doors carry what remains: killing the towers (which
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] proves cannot
be done by the joint local layer -- any kill must consume the
closure congruence), growing the floor past linear, or an m-aware
margin bound no current linear-forms technology provides. No record of
that verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.

**Literature.** The printed chain this anatomy dissects is
shelf-held:
[[library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger 2010 card grounds the whole printed inventory --
Lemma 4/Corollary 5, Lemmas 6, 7, and 12, Theorem 3(d) with its
range anatomy, and the champion table -- consumed at printed
strength as the object of parts A and C]]; the two-log exponent
constant 13.3 is Rhin's measure, reaching this page through
[[library/rhin_1987_pade_effective_measures/_index|the Rhin 1987 card (claims checked; proof not verified), reached here only through SdW's Lemma 12 at printed strength, with its held secondary chain (Wu's thesis, Waldschmidt's notes)]]. On the floor side,
the cycles shelf's [[library/hercher_2023_no_mcycles_91/_index|Hercher card]] grounds the published Corollary-24 floor K > 7.20e10, and its [[library/barina_2020_convergence_verification/_index|Barina card]] the verification-floor provenance behind the 2^68/2^71 conditional inputs.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
ladder-anatomy stratum this claim opens: the exact pricing of where
the SdW ceiling's exponential in m comes from and what any collapse
must consume]].

## Roadmap

- [x] Parts A-C proved: the anatomy reading of the printed chain,
  the flat-case ceiling above any published verification floor
  (floor-free at c* < 12.72), the residual gap quantified exactly.
- [x] Tier 1: an independent fresh-context refutation review
  survived (the part-B floor-hypothesis statement repaired in the
  process, as disclosed above).
- [x] Evidence green: every constant of record enclosed two-sidedly
  in exact arithmetic; both errata folded in corrected form.
- [ ] [[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|tower_kill]]
  -- forbid delta-geometric minima towers and collapse the family
  ceiling from m delta^m to m log m.
- [ ]
  [[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/floor_growth/_index|floor_growth]]
  (route N1) -- a superlinear m-growing cycle-length floor K > ~14.3 m log_2 K.
- [ ]
  [[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound/_index|m_aware_margin_bound]]
  (route N2, priced) -- an m-aware margin lower bound beyond current
  linear-forms technology.

**Next:**

1. Push the tower kill through L118's closure-coupled route -- the
   only layer left standing: any kill must consume the closure
   congruence together with the size window.
2. Hunt a superlinear floor (N1): every known m-growing floor is
   linear, so the target is a counting mechanism the printed record
   does not contain.
3. Leave N2 parked at its recorded price: polynomial-type
   linear-forms bounds structurally reproduce the log_2 K term;
   only an eta^{-K/m}-aware bound would close the window.

## Research

Approaches and exploratory work concerning L116 are collected in
[[research/g0_cycles/sdw_ceiling_anatomy_l116/_index|its research collection]].
