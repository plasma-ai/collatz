---
name: research/wall/wallb/d1/bs4_corridor_bar_l225/leads/rrw_band_pricing
desc: |-
  Open lead (literature): the printed RRW large-deviations
  apparatus prices the corridor band. K-L eqs. 4.3-4.4's rate
  function g(a), M_RRW(theta) = (1/2)(2^theta + (2/3)^theta),
  costs a length-L window at tilted drift a at e^{-g(a)L} per
  seed, so band strata sustained for L = c log x carry model
  count x^{1 - c g(a) + o(1)} -- positive exactly when
  c g(a) < 1, throughout the band for c below about 28.8.
  Verdict: inhabited in the model at those window constants; an
  emptiness proof must consume input the model lacks. Tier-0
  context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:06:15Z
---

# research/wall/wallb/d1/bs4_corridor_bar_l225/leads/rrw_band_pricing

[[research/wall/wallb/d1/bs4_corridor_bar_l225/leads/_index|..]]

***

**Status: open.** A literature lead: the claim's one open face asks
for corridor band realizability or emptiness, and the printed
large-deviations apparatus of the Kontorovich-Lagarias
stochastic-models paper prices exactly that regime — in the model
the band is inhabited. Literature is tier-0 context throughout;
nothing below asserts standing, and the band's face closes only under
the door's own law, never by this lead existing. On 2026-10-07 the
model verdict was corrected to the window constants at which the
model count's exponent is positive; an earlier text asserted
positivity at every Theta(log p) window length.

**The observation.**
[[research/wall/wallb/d1/bs4_corridor_bar_l225/doors/corridor_band/_index|The
corridor_band door names the density-depth regime (delta*_3, ~1/L3] x
Theta(log p) cadence as the surviving confrontation regime and asks
for realizability or emptiness]]. The RRW model prices it. Read from
the shelf copy
([[../library/kontorovich_lagarias_2009_stochastic_models/kontorovich_lagarias_2009_stochastic_models.pdf|the
Kontorovich-Lagarias card the corpus already holds as its canonical
negative control]]): A. V. Kontorovich and J. C. Lagarias, "Stochastic
models for the 3x+1 and 5x+1 problems", arXiv:0910.1944 (published in
"The Ultimate Challenge: The 3x+1 Problem", AMS, 2010), define the
repeated-random-walk rate function g(a) := sup_theta (theta a -
log M_RRW(theta)) with moment generating function M_RRW(theta) =
(1/2)(2^theta + (2/3)^theta) (their eqs. 4.3-4.4). The apparatus
prices a length-L window at tilted word-drift a at model cost
e^{-g(a) L} per seed, so seeds <= x sustaining a band stratum over
windows of length L = c log x carry model count x^{1 - c g(a) + o(1)}
— and the exponent is POSITIVE exactly when c g(a) < 1. At odd
density delta the drift is a = log 2 - delta log 3 and g(a) is the
binary relative entropy log 2 - H(delta) in natural logarithms, about
0.0115 at delta*_3 and 0.0347 at 1/L3 (display only), so the exponent
is positive throughout the band for window constants c below about
28.8; this lead has not fixed the band's Theta(log p) cadence
constant against that bound. Their Theorem 4.2 (the 3x+1 RRW scaled
stopping time distribution, two-sided per their eqs. 4.6-4.7: E|{n <= x :
S_infty(n)/log n >= alpha}| = x^{1 - alpha g(1/alpha) + o(1)} for
alpha between ((1/2) log(4/3))^{-1} and the extremal constant
gamma_RRW (their eq. 4.5); attributed there to J. C. Lagarias and A.
Weiss, "The 3x+1 problem: two stochastic models", Ann. Appl. Probab.
2 (1992), Theorem 2.2) is the stopping-time instance of
exactly this pricing — the multifractal bound. Model verdict: the band
is inhabited, as a model count, at window constants c < 1/g(a).

**Why that redirects the confrontation.** A model-inhabited band
cannot be emptied by arguments the model satisfies: any emptiness
proof must consume input the RRW model lacks — integrality,
realization at integral scale — which is the same falsifier discipline
the b2 class-A no-gos enforce, where
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34's ghost-ray
witness keeps Ax1-Ax3 and all their consequences consistent with a
nonempty divergent set]] and
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49's two-track
members prove the axioms yield no nontrivial density bound on the bad
set]]: statistically lawful members realize the forbidden behavior, so
a kill names the non-model input it consumes or it proves too much.
Conversely the same apparatus steers a realizability hunt: the
model-optimal tilted profile — the argmax theta of eq. 4.3 at the
band's drift — is the shape an integral family occupying the band
would have to shadow.

**What it chains toward.** G2': the band is where
[[theory/wall/wallb/d1/L304_end_to_end_map/_index|the end-to-end map's
Theorem AF dichotomy sends persistent funded escape — its H2
top-density horn names the same confrontation from the amortization
side]], and the claim's roadmap already reads the band against that
horn. The lead's yield is a direction call on that shared face: direct
the next work at realization-consuming instruments, because further
analytic sharpening inside the model class is assessed here as unable
to empty the band.

**What it rests on.** The endpoint pages as they stand: the
corridor_band door's open face with the claim index's band constants —
density in (delta*_3, ~1/L3], checkpoint-depth cadence Theta(log p),
with [[theory/wall/wallb/d1/L242_cascade_or_descend/_index|L242 fixing
delta*_3 = 1/log2(10/3) and localizing the cascade horn strictly below
the band]]; the b2 no-go rows for the falsifier discipline; the shelf
copy cited in full above. The paper is tier-0 literature context — the
model count is a model fact, never an integral one; the corpus wields
this same paper as the 5x+1 negative control, which is exactly why its
predictions carry falsifier weight and no evidentiary weight.

**What would upgrade it.** Compute g(a) in exact arithmetic at the
drifts the band's density endpoints induce — a(delta) = log 2 -
delta log 3, so a = log 2 - log 3/log2(10/3) at delta*_3 and a = 0
at 1/L3 — via certified rational enclosures in the house style of
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142's integer
wedge certificates (10^4 < 3^4 2^7 certifying log2(10/3) < 7/4)]], and
file the per-cell model-count exponents as evidence under this lead.
With those constants on record the fork binds either way: a band
kill proved in the corpus must name its model-breaking input
explicitly, or a realizability hunt targets the model-optimal tilted
profile.

**Fence.** Navigation and possibility only: literature is tier-0
context, never verification; nothing here moves standing, asserts a
tier, or decides the door — the band's realizability-or-emptiness face
closes only under the door's own law.
