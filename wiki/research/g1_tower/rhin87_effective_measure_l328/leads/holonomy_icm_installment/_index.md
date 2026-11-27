---
name: research/g1_tower/rhin87_effective_measure_l328/leads/holonomy_icm_installment
desc: |-
  Open lead: the Calegari-Dimitrov-Tang ICM proceedings installment
  (doi 10.1137/25M1806776, unchecked here), the published form of the
  held survey, shows polynomial-shape effectivity with printed
  exponents -- |L(2, chi_-3) - p/q| > q^(-24781) outside a finite
  computable list, mu_eff of r-th roots << sqrt(r (log r)^3),
  mu(pi) <= 15.086 -- but no (mu, kappa, q0) for the (ln 2, ln 3)
  plane; the survey defers the full development, so the ledger's
  re-check stays open. Tier 0.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-11-25T13:40:52Z
---

# research/g1_tower/rhin87_effective_measure_l328/leads/holonomy_icm_installment

[[research/g1_tower/rhin87_effective_measure_l328/leads/_index|..]]

***

**Status: open.**

**Where it points.**
[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|The
L328 source ledger's holonomy row]] excludes the
Calegari-Dimitrov-Tang program with the exact reason "no named
(mu, kappa, q0) for the (ln 2, ln 3) plane" and leaves its re-check
open -- the re-check charge (reading for a named measure) carried on
the two Calegari-Dimitrov-Tang cards of the rational-approximation
shelf: [[../library/calegari_dimitrov_tang_2024_holonomy_bounds/_index|the 2024 paper]] and [[../library/calegari_dimitrov_tang_2025_holonomy_bounds/_index|the 2025 survey]]. Neither
held text is the full development of the effective method: the
survey's abstract defers that development to future work, and the
2024 paper (arXiv:2408.15403) is the earlier paper on the linear
independence of 1, zeta(2) and L(2, chi_-3), whose holonomy bounds are
qualitative.
So the re-check waits on the deferred development, read for a named
(mu, kappa, q0) in the (ln 2, ln 3) plane. The ICM proceedings
publication of the held survey is a separate literature-watch fact --
it confirms the machinery's polynomial output shape, but it is not the
charge's trigger and not its discharge.

**What it rests on.** The published installment is Frank Calegari,
Vesselin Dimitrov, and Yunqing Tang, "Arithmetic Holonomy Bounds
and Effective Diophantine Approximation", Proceedings of the
International Congress of Mathematicians 2026, Vol. 3 (Invited
Lectures), SIAM, doi 10.1137/25M1806776 -- the SIAM-copyrighted
published form of
[[../library/calegari_dimitrov_tang_2025_holonomy_bounds/calegari_dimitrov_tang_2025_holonomy_bounds.pdf|the
held survey text (arXiv:2510.04156), whose shelf card carries the
ledger's re-check charge]], trailing
[[../library/calegari_dimitrov_tang_2024_holonomy_bounds/calegari_dimitrov_tang_2024_holonomy_bounds.pdf|the
held 2024 irrationality paper (arXiv:2408.15403), the other card under
the same charge]]. Its announced effective measures -- tier-0 context,
read in the held survey text (arXiv:2510.04156v1, whose pages print
the "Copyright (c) 2026 by SIAM" line; the proceedings volume itself
is not held, so its volume and doi are unchecked here), verified
nowhere in this tree -- are |L(2, chi_-3) - p/q| > q^(-24781) for
every rational p/q except possibly a finite and computable list
(Theorem 5.1, Section 5.1, PDF page 15), effective irrationality
measures mu_eff(2^(1/r)) << sqrt(r (log r)^3), applying as well to
any binomial root (a/b)^(1/r) (Section 3.2, PDF page 11), and the
explicit mu(pi) <= 15.086 (Section 3.3, PDF page 13). These confirm
that the holonomy machinery yields polynomial-shape effective
measures with printed exponents -- exactly the 1/(kappa q^mu)
shape the ledger's one published input must have -- but the
installment names no (mu, kappa, q0) for the (ln 2, ln 3) plane,
so the ledger's exclusion stands at this installment: the program
remains a sharpening source, not a source.

**What it buys toward G1.** An effective measure (mu, kappa, q0)
for L3 = log2(3) extracted from this program would sharpen
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the anchored
depth law whose named constants set the u = 1 kill threshold at
X_f >= 2^295]] only where it improves on (14.3, 360, 1) in L328's
depth-reduction formula; mu < 14.3 alone does not decide this, since
kappa and q0 enter the threshold too. The ledger's sharpening bench
prices the payoff as floors, before the constant and the eps: at mu
around 8.62 the u = 1 kill threshold would drop from 2^295 to no less
than roughly 2^173, and at Wu and Wang's 5.1163051 to no less than
roughly 2^103. The lowered threshold would reach the
claims that read the depth law beyond the fences:
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376's far clause, which
consumes the depth law at (14.3, 360, 1) for every O, while its fenced
clause kills at 2^47 below Q_57 with no transcendence input]], and
[[theory/g1_tower/L381_u2_collar/_index|L381's collar, which extends the
kill to u != 1 mantissa ratios and cites L328 only for the unfenced
comparison beyond q_217]].
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377's censuses]]
are pure integer and rest on L376, not on the depth law's constants,
so they do not move.

**Release-manuscript note.** An unrefereed OpenAI release
preprint,
[[../library/openai_2026_irrationality_exponent_of_pi_is_2/_index|the
card for "The irrationality exponent of pi is 2" (claims checked; Theorem
1.1 formally verified by a Lean build)]], claims mu(pi) = 2 exactly: for every nu > 2 a
threshold Q(nu) beyond which |pi - p/q| >= q^(-nu) for all integers p
and q, proved by an interpolation determinant on logarithmic curves --
a machinery unrelated to the holonomy bounds. It changes the gauge
above without changing the lead: the holonomy installment's
mu(pi) <= 15.086 is an effective measure with a printed exponent, the
shape this ledger needs, while the release exponent 2 is, as the paper
itself states, ineffective -- no Q(nu) is computed -- so for this
ledger the smaller figure is the less usable one, and the two are not
comparable as sources. The paper names no (mu, kappa, q0) for the
(ln 2, ln 3) plane and no linear form in log 2 and log 3; the ledger's
exclusion of the holonomy program stands as written, the re-check
charge is untouched, and
[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|the
ledger]] records the paper as a non-source, with the question whether
its method gives any exponent for log2(3).
[[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Chudnovsky's
two-torus Theorem 11.1 (arXiv:2610.28079, unrefereed)]] claims one,
mu(log2(3)) <= 3, and
[[../library/chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1|his
Theorem 1.1 (arXiv:2611.30820, unrefereed)]] claims the best possible
exponent 2 + eps for linear forms in 1, ln 2 and ln 3. Neither computes a
constant, and the second states that its constant is not effective, so,
like the release exponent, they are not figures of the kind this gauge
counts, and the re-check charge is untouched. Nothing here moves
standing.

**Upgrade condition.** Discharge the ledger's re-check by reading
the full effective development, once it is published, for a named
(mu, kappa, q0) in the (ln 2, ln 3) plane and recording the
outcome on the holonomy row; the ICM citation lands on that row
only as a supplementary watch reference, not as the discharge.
Any measure the reading yields enters the corpus as its own
claim, never as an edit to L328.
