---
name: research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b
desc: |-
  Open lead: the prior_art_positioning door's citation task, read
  against the held journal scan of Lagarias, Acta Arith. 56
  (1990). Cor. 2.1b (top of p. 38) plus the p. 37 dichotomy state
  exactly L172's back half for T = 3x+1 on Q[(2)] -- proved by
  2-adic injectivity of the parity map, not the valuation escape.
  Through T_k(x) = k T(x/k) and the fused halving they cover every
  odd k in both normalizations at a = 3; only a != 3 lies beyond.
  Sec.-7 sweep re-run: negative.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-12-05T03:44:34Z
---

# research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b

[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/_index|..]]

***

**Status: open.** A literature lead: the one citation the claim's only
open door asks to verify has been read against the paper itself, and
the reading confirms the reported positioning while sharpening it --
the prior art's mechanism is narrower than the recorded fence needs
to assume. Literature is tier-0 context
throughout; nothing below asserts standing, and the door closes only
by its own recorded tasks being absorbed, never by this lead existing.

**The observation.** The
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior_art_positioning
door's first task asks to verify the reported "Lagarias 1990
Cor. 2.1b + p. 37 dichotomy" citation against the paper]]. Read
against the held journal scan
([[../library/lagarias_1990_rational_cycles/_index|J. C. Lagarias,
"The set of rational cycles for the 3x+1 problem", Acta Arith. 56
(1990), no. 1, 33-53]]; doi 10.4064/aa-56-1-33-53), the citation
checks out at every declared point. Theorem 2.1 (p. 36) states: "Given any 0-1 vector v = (v_0,
..., v_{n-1}) there is a unique x in Q[(2)] which is periodic of
period n under iteration by the 3x+1 function T, and whose parity
sequence starts with v", with the explicit formula
x(v) = (2^n - 3^{v_0+...+v_{n-1}})^{-1} sum_j v_j
3^{v_{j+1}+...+v_{n-1}} 2^j; p. 34 credits the result: "Theorem 2.1
is essentially due to Böhm and Sontacchi [4] (who however only study
integer cycles), and is also proved in Gurwood [8]" ([[../library/bohm_sontacchi_1978_cycles_given_length/_index|C. Bohm and G.
Sontacchi (card claims checked)]],
"On the existence of cycles of given length in integer
sequences like x_{n+1} = x_n/2 if x_n even, and x_{n+1} = 3x_n + 1
otherwise", Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.
(8) 64 (1978), 260-264; C. Gurwood, "On periodicity in Collatz's
conjecture", preprint, Lagarias 1990 ref. 8). The dichotomy sits at
the bottom of p. 37: "It is easily checked that any trajectory is
either eventually periodic or divergent", with aperiodic defined as
not eventually periodic. Corollary 2.1b sits at the top of p. 38:
"Any divergent trajectory must have an aperiodic parity sequence" --
and its contrapositive plus the p. 37 dichotomy is exactly the
statement of L172's back half (an eventually periodic parity word
forces an eventually periodic orbit) for T = 3x+1 on Q[(2)].

**Mechanism and scope: the fence holds, and narrows.** Lagarias
proves the corollary via injectivity of the parity-sequence map
x -> b(x) on Q[(2)] -- "proved more generally for all x in the 2-adic
integers Z_2", citing the paper's ref. 10 (J. C. Lagarias, "The 3x+1 problem
and its generalizations", Amer. Math. Monthly 92 (1985), 3-23) --
plus Theorem 2.1's periodic-point realization, not via
[_proof.md](../../../../../../theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md)'s affine return map and 2-adic valuation
escape. As to scope, Lagarias states the corollary and the dichotomy
for T on Q[(2)] alone, and that already reaches every odd k: since
T_k(x) = k T(x/k), the map x -> x/k carries the T_k-orbit of an
integer n onto the T-orbit of n/k in Q[(2)], with the same parity
sequence -- the orbit form of the denominator-clearing
correspondence the paper states for cycles in its introduction and
at the start of section 3. So the two statements give Steps 4-6 for
every odd k at sigma = 1, and fusing the forced halving after each
odd step carries them to sigma = 0. Steps 4-6 of the
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|claim's
uniform (a, k, sigma) family -- every odd a >= 3, every odd k, both
normalizations, all integer seeds]] therefore go beyond Lagarias
1990 only at a != 3: at a = 3, the whole Bell-Lagarias family
included, they add only this elementary transport. At a != 3,
Lemma 4 of
[[../library/matthews_watts_1984_generalized_syracuse/_index|Matthews-Watts
1984 (card claims checked for Theorem 3 only)]] (p. 172, display
(3.2)), read with d = 2 for the map (ax + k)/2 on odd x and x/2 on
even x, is a candidate for the parity-map injectivity ingredient.
The card's read does not cover it, so it is not cited as checked,
and no prior statement of the back half at a != 3 is recorded. So
the pre-declared novelty fence in
[_proof.md](../../../../../../theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md)'s
attribution section holds exactly as recorded -- the content L172
contributes narrows to the front half (Fatou plus the mod-2
companion pigeonhole) plus the assembly, with its first appearance
and priority for the assembly not established. The in-corpus anchor is
untouched either way:
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260's schedule
rigidity holds the back half's rigidity object at tier 0 on the 3n+1
diagonal, independent of any citation check]].

**Consistency and the sweep.** Two checks agree.
Bell-Lagarias
2015 (arXiv v1) cite Lagarias 1990 (their ref. 14) and still state the
section-7 forward-orbit rationality problem as open -- consistent
with that paper stopping short of the front half, which leaves
priority unsettled. And the door's
second task, the post-2015 novelty sweep for a section-7 resolution,
stands re-run and negative: no theorem-grade published resolution of
forward-orbit generating-function rationality, only preprint or
self-published Collatz items, none addressing the question at
theorem grade -- dated evidence of novelty, never of correctness, per
the attribution section's own framing.

**What it chains toward.** G1/G2' through the generating-function
lane's entry claim: this reading supplies what the claim's only open
door needs before it can close, hardening the Bell-Lagarias-resolution novelty line -- the
door's own second task requires exactly this refreshed sweep before
any external claim of the resolution.

**What it rests on.** The endpoint pages as they stand: the door's
two recorded tasks and its fence (no outcome demotes the claim);
[_proof.md](../../../../../../theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md)'s attribution section with its
pre-declared novelty line; the claim statement's uniform
(a, k, sigma) scope; the Bell-Lagarias copy read for the consistency
check. Lagarias 1990 itself is tier-0 literature context -- read
from the held journal scan on its library card, whose claims-checked
read covers Theorem 2.1, the p. 37 dichotomy and Cor. 2.1b with its
proof read but not verified; consumed by no proof. The reading here
is author-recorded.

**What would upgrade it.** Absorb the citation as read here into
[_proof.md](../../../../../../theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md)'s attribution section as prior art,
citing the Lagarias 1990 library card, which records Cor. 2.1b's
page (38) and mechanism (2-adic injectivity with Theorem 2.1)
beside the p. 37 dichotomy (the door's first task); record the
refreshed negative section-7 sweep in the same motion -- the edits
that let the door close under its own law.

**Fence.** Navigation and possibility only: literature is tier-0
context, never verification; nothing here moves standing, asserts a
tier, or closes the door -- the door's status flips only when the
pages that own its tasks absorb them.
