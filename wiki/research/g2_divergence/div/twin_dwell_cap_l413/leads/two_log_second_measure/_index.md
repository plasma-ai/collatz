---
name: research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure
desc: |
  Open lead (literature): the j >= 4500 leg of the chain-avoidance
  lemma rides L328's Rhin chain alone; its demand curve is
  exponentially small in q, the shape the two-log genre beats.
  Gouillon 2006's Corollary 2.3 at (2, 3) reads as a constant
  floor exp(-~4.05e7) out to about q = e^996, clearing the demand past
  q0 ~ 4e7, and L188's certified CF ladder closes the
  3001 < q < q0 strip -- a Rhin-independent second cover of the
  leg, the measure the roadmap names. Tier-0 context.
tags: []
sources: []
research_state: blocked
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:33:36Z
---

# research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure

[[research/g2_divergence/div/twin_dwell_cap_l413/leads/_index|..]]

***

**Status: open.** A literature lead: the two-log linear-forms genre,
excluded from L328's source ledger by shape for the headline measure,
is the right shape for the one leg of this claim that rides L328
alone -- and its provenance chain is disjoint from Rhin's. Literature
is tier-0 context throughout; nothing below asserts standing.
Corrected on 2026-10-07: Gouillon 2006 is held on its library card
(this page had recorded it as held nowhere), its constant floor is
c0 ~ 4.05e7 out to about q = e^996 with the print's b, L566 is no
longer listed among the declarers of L343's cap, and Yamada 2025 is
described as bounding a unit-circle form rather than sharpening
Laurent's bound.

**The observation.** The chain-avoidance lemma prices a window hit at
depth k as the Diophantine event
||(k+2) log2 3|| <= (3(k+2) - 2) 2^{-(j+2)} -- the claim's statement
(b), the window-hit price, with the two-leg chain-avoidance theorem
in [_proof.md](../../../../../../theory/g2_divergence/div/L413_twin_dwell_cap/_proof.md). Writing q = k + 2, the law consumes
depths k <= L*(j) - 2, so the leg must refute the event for every
q <= L*(j) ~ (2/3) j, and the binding case at fixed q is the
shallowest block that consumes it, j ~ (3/2) q: the demand curve is
exponentially small in q, roughly 3q 2^{-3q/2} -- NOT the polynomial
1/(kappa q^mu) of an effective irrationality measure. The exact
integer table settles every block 3 <= j <= 4499 import-free
(q <= 3001), and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
whole j >= 95 range through its polynomial measure
EIM(14.3, 360, 1), at tier 1, read live]] -- far more than the leg
needs at deep blocks, and the leg's sole supplier for j >= 4500.
[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger excludes the two-log Baker genre:
Laurent-Mignotte-Nesterenko "by shape, not constants", since
exp-quadratic in log B can never give a polynomial measure, and
Matveev's Corollary 2.3, first power in ln(eB), by the size of its
exponent, not its shape]]. But
that exclusion is scoped to the headline EIM shape. Here the demand
is exponential, and a lower bound of shape exp(-C (log B)^2) with
B ~ q clears 3q 2^{-3q/2} for every q past an explicit crossover,
since C (log q)^2 grows slower than (3/2) q log 2. The explicit
two-log bounds are therefore of the right shape for exactly this
leg -- and their derivation (interpolation determinants) shares no
method, no authorship, and no primary text with Rhin's Pade-approximant
chain: an independent second measure of precisely the kind the
claim's roadmap names. The claim's significance prose measures the
same gap from the polynomial side -- the trivial |3^q - 2^p| >= 1
bound reaches only q <~ 0.63 j against the law's ~(2/3) j, and any
effective irrationality measure closes it past an explicit
crossover in j (L328's 14.3 crosses at j = 95); the two-log route
closes it from the other side, with no polynomial measure at all.

**Citation.** M. Laurent, M. Mignotte, Y. Nesterenko, "Formes
lineaires en deux logarithmes et determinants d'interpolation",
J. Number Theory 55 (1995), 285-321 -- the explicit two-logarithm
lower bound with every constant printed. Refined explicit constants:
N. Gouillon, "Explicit lower bounds for linear forms in two
logarithms", Journal de theorie des nombres de Bordeaux 18 (2006),
no. 1, 125-146, doi 10.5802/jtnb.537 -- open access at the journal;
main result Theorem 2.1, real-pair specialization Corollary 2.3,
proved by interpolation determinants in Schneider's method: no Pade
approximants, no shared author, no shared primary with the
Rhin 1987 / Wu 2000 chain. Gouillon 2006 is held on
[[../library/gouillon_2006_two_logarithms/_index|its library card,
which reads Corollary 2.3 on the page images of page 128]]; LMN 1995
is not held. The other nearest held texts sit on
[[../library/diophantine_linear_forms|the
linear-forms shelf -- Yamada 2025 deduces from Laurent's two-log
bound a bound for the unit-circle form b2 log alpha - b1 pi i / 2,
not the real form at (2, 3), the Mignotte-Voutier three-log kit
carries the genre's sharpest worked three-log constants, and the
Laurent 2008 card holds the PDF with Corollary 2 claims checked]].

**The floor, read at the pair.** Gouillon's Corollary 2.3 (alpha1,
alpha2 multiplicatively independent positive reals) specializes at
(2, 3), degree D = 1, to
log |b2 ln 3 - b1 ln 2| >= -7200 (3.409 + 1.705) log A1 log A2 h
with h = max{log b + 3.1, 1000} (the print's third entry is 768
at D = 1), and at this pair log A1 = 1 and log A2 = ln 3 -- every
constant a printed number. The print's b is b1/ln 3 + b2, about
2.44 q when the form is small (b1 = p ~ q log2 3, b2 = q). The
height term h is FLOORED: for every q with log b + 3.1 <= 1000 --
all q up to about e^996, past any scale this leg can meet -- the
bound is one CONSTANT, |q ln 3 - p ln 2| >= exp(-c0) with
c0 = 7200 x 5.114 x ln 3 x 1000 ~ 4.05e7; beyond that range it
decays only polynomially (exponent ~4.05e4, h growing like
log q). Against the leg's demand ~3q 2^{-3q/2}, the constant floor
wins for every q >= q0 ~ c0 / ((3/2) ln 2) ~ 4e7, and the polynomial tail wins
everywhere beyond. This is an author-recorded reading of the
printed constants, checked against the print on the Gouillon card,
not a certified specialization -- deriving it exactly, with a
computed q0, is the upgrade below.

**Single-chain rider, stated exactly.** The claim's standing carries
L328's provenance grade with every j >= 4500 consumption. L328's own
page records the primary Rhin 1987 text held on the shelf and read
directly, so the transcription risk the grade once named is closed
there; what the leg still rides is a single chain -- one method
(Pade approximants), one primary, one derivation. The claim's
roadmap names the de-risk as improving L328's provenance or landing
a second measure; the first half is delivered on L328's page at its
recorded standing, and this lead is the second half: a bound whose
failure modes are uncorrelated with Rhin's.

**Adjacent, distinct.** The corpus assesses the two-log genre at two
other sites, and both set it aside:
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound/_index|L116's
m-aware-margin-bound door records that the genre's shape, whatever
the constants, cannot close the m-cycle residual window]], and
[[research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|L80's
coprime-base-points door instantiates Laurent's Corollary 2
literally and records it consumed nowhere on its proof path]].
Neither verdict transfers here: the demand curve, not the genre,
decides, and this leg's demand is the one an exp-quadratic bound
beats.

**What it chains toward.** The G2' dwell-cap chain: this claim is
the twin transport of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343, the
plus-map dwell cap (tier 0 in the live ledger; as of 2026-09-17 it read
tier 1) whose clause (c) reduces the DIV floor to the spray residual
through the run-mass identity]], and every sign-blind
DIV instrument that consumes a dwell cap consumes the twin's price
with it -- the standing weight is concrete:
[[theory/g2_divergence/L393_exact_factorization/_index|L393]] and
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|the
conditional KS-mass cashing lemma L565]] both declare L343's cap,
so the twin gate rides into each of their certificates -- the
claim's significance names DIV consumers as the leaning weight, and its Next list puts
adversarial verification first. A second measure removes the
single-source rider from the j >= 4500 leg ahead of that pass, so
the verification meets a two-chain leg instead of inheriting a
one-chain rider.

**What it rests on.** The endpoint pages as they stand: the claim's
statement (b) window-hit price and its L*(j) depth budget, the
two-leg chain-avoidance theorem in [_proof.md](../../../../../../theory/g2_divergence/div/L413_twin_dwell_cap/_proof.md), the
standing item pinning j >= 4500 as the L328-only region, and the
roadmap's second-measure item; L328's statement and recorded tier;
the source ledger's exclusion prose at its exact scope;
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188, whose
exact certified 202-term CF ladder of log2 3 supplies the
best-approximation floor the upgrade welds across the strip the
table does not cover]]; the linear-forms shelf cards read for what
is held and what is not. The LMN 1995 and Gouillon 2006 bounds
themselves are tier-0 literature context -- cited in prose above,
consumed by nothing; Gouillon 2006 is held on its card, LMN 1995
nowhere.

**What would upgrade it.** Derive the certified (2, 3)
specialization of Gouillon's Corollary 2.3 with a computed crossover
q0: the least q past which the printed floor clears the demand
(3q - 2) 2^{-(j+2)} for every j >= 4500 with q <= L*(j). The reading
above puts q0 near 4e7 -- far past the table's q = 3001 -- and no
table extension is needed to meet it: throughout the strip
3001 < q < q0 the leg's tolerance at j >= 4500 sits below 2^{-4475}
(3q - 2 < 2^{27} for q < 4.4e7, against 2^{-4502}), while best
approximation over L188's certified CF ladder (linked above) floors
||q log2 3|| above ~2^{-30} there -- the convergent denominators
bracketing q0 are 10781274 and 53715833 -- so the strip is vacuous
by an astronomical margin. The composed one-page statement --
integer table to q = 3001, CF-ladder floor to q0, Gouillon constant
floor beyond -- files as its own claim beside L328 with its own
provenance chain and wires into this claim as the leg's second supplier, turning the single-source rider
into a two-chain conjunction; fresh-context verification of that
derivation upgrades the leg. Its source, Gouillon 2006, is held on
the linear-forms shelf beside Rhin 1987; LMN 1995 is not held.

**Fence.** Navigation and possibility only: literature is tier-0
context, never verification; nothing here moves this claim's tier,
L328's tier, or the standing of any page named above, and the
j >= 4500 leg rides L328 alone until a second-measure claim is
proved, filed, and wired.
