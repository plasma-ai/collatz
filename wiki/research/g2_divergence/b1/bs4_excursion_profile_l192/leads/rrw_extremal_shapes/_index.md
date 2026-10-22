---
name: research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes
desc: |-
  Open literature lead: the repeated-random-walk model prints
  described excursion profiles -- the Lagarias-Weiss /
  Kontorovich-Lagarias maximum-excursion constant (limsup log
  t(n;omega)/log n = 2 a.s.) and stratum-density law
  x^{alpha(1-o(1))}, both theorems, and the explicit two-segment
  extremal trajectory shape, an unproved prediction -- exactly the
  test inputs L192's kill-only demand gate asks for, with Sinai's
  sqrt(p) CLT scale calibrating which strata the p^{5/6} bar can
  bite. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-19T01:45:17Z
---

# research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes

[[research/g2_divergence/b1/bs4_excursion_profile_l192/leads/_index|..]]

***

**Status: open.** A literature lead: the repeated-random-walk model's
excursion laws (theorems) and extremal-shape prediction (unproved in
both papers) are described profiles for the bar. Everything cited here
is tier-0 context — a stochastic-model theorem is a statement about the
model, never about any 3x+1 orbit, and the gate it would feed can only
kill, never admit.

**The observation.** The parent instrument's open face asks for
described divergence candidates' excursion profiles to test against the
necessary bar max_{j<p} R_j > p^{5/6}/((4947/1000) x_0), checkable on
the candidate's finite description alone. The repeated-random-walk model
literature prints exactly such described profiles, with theorem-grade
laws attached to all but the shape. J. C. Lagarias and A. Weiss, "The
3x+1 problem: two stochastic models", Annals of Applied Probability
2(1) (1992), 229-261, prove (Theorem 2.3, p. 238) the model's
maximum-excursion law: limsup_n
log t(n; omega)/log n = 2 almost surely, t(n; omega) the walk's maximum
value from seed n; their Theorems 2.1-2.2 are the stopping-time laws and
Theorem 2.4 the stratum-density law. A. V. Kontorovich and J. C.
Lagarias, "Stochastic models for the 3x+1 and 5x+1 problems",
arXiv:0910.1944 (in "The Ultimate Challenge: The 3x+1 Problem", AMS,
2010), restate Theorems 2.1-2.4 as Theorems 4.1-4.4 — Theorem 4.3 the
excursion constant, Theorem 4.4 the stratum-density law E|{n <= x : log
t(n; omega)/log n >= 2 - alpha}| = x^{alpha(1 - o(1))} for fixed
0 < alpha < 1 — and print (p. 26, as an unproved prediction, not a
theorem) the extremal-trajectory SHAPE: scaled trajectories (k/log n, log
T^{(k)}(n)/log n) of near-extremal seeds approximate two line segments,
ascent at slope (3/4) log 3 - log 2 ~ 0.1308 from (0, 1) to the peak
(7.645, 2), then descent down to (21.55, 0). The descent slope is printed
as (1/2 log 3/4)^{-1} ~ -0.1453 in both papers, a misprint: the printed
vertices give -2/13.905 ~ -0.1438 = (1/2) log(3/4), the walk's mean
drift, and this page reads the descent at -0.1438. Ya. G.
Sinai, "Statistical (3x+1) problem", Comm. Pure Appl. Math. 56 (2003),
Theorem 3.1 ([[../library/sinai_2003_statistical_3x1_problem/_index|its
card]], read in arXiv v2), supplies the typical scale. Page 2 states it
as a Wiener limit with some diffusion constant sigma > 0 for the
drift-removed log trajectory normalized by sqrt(M), but Section 3
proves only the single-time case (page 3 says the general case "can
be obtained in a similar way"), and the theorem as proved (page 8) is
a central limit theorem: under natural density over starts x_0 prime
to 6, (log(T^m x_0/x_0) + m(2 log 2 - log 3))/sqrt(sigma m) tends to
the standard normal law as m grows. It concerns Sinai's odd-to-odd map
T itself, the independent geometric exponents coming from the density
of the realizer progressions (display (3.1)), not a separate model,
and the print does not compute sigma. That one-time statement fixes
the CLT-typical fluctuation scale sqrt(p) that separates typical
profiles from the large-deviation extremal strata. Since the parent's
R_j = 3^j/2^{e_j} tracks x_j/x_0 up to the (1 + 1/(3x)) block
corrections, every such described profile is directly a demand-table
test input: the two-segment shape is an excursion profile with
explicit peak height and cadence, the stratum parameter sweeps out a
whole family of them, and the Sinai scale calibrates which strata the
p^{5/6} bar can and cannot bite.

**Later claims for actual orbits (2026; low trust).** Eleven Zenodo
deposits by David Leen, all of 2026-10-09 under CC BY 4.0 (ten
preprints and a dataset, read at the level of their abstracts only),
claim that parts of the model hold for actual orbits.
"Brownian motion in Collatz orbits" (DOI 10.5281/zenodo.23252394)
claims that for n uniform in [2, X] the time to fall to or below
n^(1-s), or to reach the orbit minimum if sooner, centered at
mu s log n with mu = 2/log(4/3) and scaled by sigma sqrt(log n),
converges as a process in s in [0, 1] to standard Brownian motion,
independently of the minimum, assuming nothing about the conjecture.
"Extremal stopping-time coefficients for the Collatz map" (DOI
10.5281/zenodo.23268828) claims that for every c < 7.626913 there is
an exponent e > 0, depending on c, such that every large octave
[X, 2X) holds at least X^e starts reaching 1 whose shortcut total
stopping time is at least c log n, above
[[../library/applegate_lagarias_2003_total_stopping_time/theorem_1_1|Applegate-Lagarias's
coefficient 6.14316 for infinitely many n]] and far below the model's
41.677647. The coefficient 7.626913 rests on an exact certificate
over the unit residues modulo 3^16 (without it the paper gets every
c < 7.503325), and the Lean development the author calls not yet
public proves only that some coefficient above mu occurs infinitely
often. Other deposits in the
batch treat the stopping-time histogram, the density of Tao's Syracuse
random variable and the coalescence of consecutive starts. If the
descent law holds, the Brownian scale, proved under density at fixed
m (at a single time by Sinai, and at several times jointly by
Kontorovich-Sinai's Theorem 3.2, named under Upgrade below), extends
to a process-level theorem about typical orbits; it still describes no
divergent candidate, which is what the demand gate tests. Low trust: one
author, eleven deposits in one day, no referee and no corpus check.
Reading the extremal-coefficient paper against the Applegate-Lagarias
card, with its certificate rerun, is the first step if either result
is to be used.

**Where it points.** The BS-4 corridor confrontation toward G2'. The
bar instruments the corridor part (2) of
[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189]] (the
parent claim's whole content); downstream, the gate's verdicts on
described profiles feed the named open face of
[[theory/wall/wallb/d1/L225_bs4_corridor_bar/_index|L225]], whose door
[[research/wall/wallb/d1/bs4_corridor_bar_l225/doors/corridor_band/_index|corridor_band]]
asks realizability or emptiness of the density-depth regime
(delta*_3, ~1/L3] x Theta(log p), and through it the top-density H2
horn of the end-to-end map
[[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304]], whose exhaustive
H1/H2 dichotomy leaves H2 (= G2', sharpened there) as the
divergence-side survivor. The model's extremal family is the natural
population to run at that whole chain: profiles the bar kills are dead
as candidate shapes unconditionally, and profiles that survive land in
the corridor band, where the realizability-or-emptiness question lives.

**What it rests on.** The bar is L189's corridor part (2) read as an
instrument — the parent claim's whole content; the model laws are
published theorems about the repeated random walk, tier-0 context
throughout. Twin honesty is built in: the same modeling heuristics, run
for the 5x+1 twin, predict divergence — the
negative-control reading the
[[../library/collatz_stochastic_models|stochastic_models shelf]]
card records for the Kontorovich-Lagarias survey
([[../library/kontorovich_lagarias_2009_stochastic_models/_index|its card]]) — so a model profile
satisfying the demand admits nothing, exactly the necessary-only rider.
Nothing here asserts standing: a model trajectory is not a Syracuse
orbit, and a finite described profile neither satisfies nor violates a
demand quantified over all p; the laws calibrate where the model's
extremal frontier sits under the growing curve, no more.

**Upgrade.** Run the parent's demand-curve gate in exact arithmetic
over the Kontorovich-Lagarias extremal family parametrized by peak
exponent c in (0, 2] — the two-segment profile with peak n^c at the
ascent slope 0.1308 and the vertex-consistent descent slope -0.1438 —
and file which profile strata die at the bar at which p and which land
in the corridor band's density-depth regime, recording the census on L225's corridor-band
door: that turns the open face's profiles-to-test from empty to a
censused table.
[[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias-Weiss
(1992) is on the stochastic_models shelf beside the Kontorovich-Lagarias
survey, its scan read and claims checked there for Theorems 2.1-2.4, the
two-segment passage (p. 239) and Theorem 3.1]]. Sinai (2003) is carded
with Theorem 3.1 checked in its stated and proved forms; it proves only
the one-time scale and leaves sigma uncomputed. A calibration that
consumes the Wiener form beyond that single scale can rest on
Kontorovich-Sinai (2002), Theorem 3.2 (page 6 of their arXiv text;
[[../library/kontorovich_sinai_2002_structure_theorem_dgh_maps/_index|its
card]]): for the (d, g, h)-maps, Sinai's odd-to-odd map at d = 2,
g = 3, the increments of ln T^{m_i}(x) at m_i = floor(t_i m), centred
by the drift and divided by sqrt(2m) ln 2 at d = 2, converge jointly
under natural density to independent Gaussians, a Brownian limit with
drift ln 3 - 2 ln 2. Its card's caveats: the displayed limit has unit
variances, although increment i should have variance t_{i+1} - t_i,
so the Wiener-measure reading in words is the consistent one; the
statement is checked on the 2006 arXiv posting, not the journal
print; and the proof is not verified.
