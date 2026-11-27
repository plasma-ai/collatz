---
name: research/models_computation/m3_survival_upper_bound_l498/doors/tighten_the_relaxation
desc: |
  Dormant door: a certified upper rate below the entropy floor
  2^{H(log_3 2)}. Deeper convergents lower the endpoint-relaxation
  bound from r3 only to that floor, the rate Lagarias 1985 Theorem D
  proves, so a bound below it must re-consume prefix constraints of
  the survival condition. An author argument at L47's sharp_survival
  door puts the true rate at that floor, so no exponential rate below
  it exists if that argument stands. Candidate mechanisms and the
  honesty constraint are recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:40:00Z
updated: 2026-10-31T20:25:08Z
---

# research/models_computation/m3_survival_upper_bound_l498/doors/tighten_the_relaxation

[[research/models_computation/m3_survival_upper_bound_l498/doors/_index|..]]

***

**Dormant.** Nothing is wrong with the claim; this door is
the program for a certified upper rate below the entropy floor
2^{H(log_3 2)} that deeper convergents alone cannot pass. The floor
rate itself is published:
[[../library/lagarias_1985_generalizations/_index|Lagarias 1985
Theorem D bounds the survivor count by 2^{H(log_3 2) k} for every
k >= 1, by this endpoint relaxation and an entropy tail bound]], and a
remark after its proof asserts, without proof, the matching lower
bound for large k. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival author argument]]
proves N3(k) = Theta(k^(-3/2) 2^{H(log_3 2) k}) at author standing,
so the true rate equals the floor and the below-floor program is
impossible if that argument stands; what remains is a certified
polynomial saving k^(-3/2) under the floor, which that argument's
effective bounds already give.

**Where the mechanism saturates.** Steps 1-3 use one convergent
41/65 of log_3 2. Running the same route at a deeper convergent p/q
(with 3^p < 2^q) yields the envelope R(p, q)^(1/q) with
R(p, q) = q^q / (p^p (q - p)^(q - p)); the envelope is exactly
2^{H(p/q)} for the binary entropy H. As p/q -> log_3 2 the bound
decreases to 2^{H(log_3 2)} and no further: the endpoint relaxation genuinely
counts all words with the endpoint ones-count, and their number is
entropy-many. Theorem D takes the limit directly, applying the entropy
tail bound at log_3 2 itself. The gap between r3 and 2^{H(log_3 2)} is
convergent bookkeeping; the discarded prefix structure costs only the
polynomial factor k^(-3/2) under the author argument, not an
exponential gap.

**What an improvement must consume.** Any bound strictly below the
entropy floor must reject words that meet the endpoint constraint
but violate a prefix constraint -- that is, it must price the
survival condition's path structure, not its endpoint. Candidate
mechanisms, none filed as claims: (1) a two-constraint relaxation
(endpoint plus one interior level k/2, a doubly-tilted tail bound);
(2) transfer-operator norms along the true driving word (window
products in occurrence order, the upper-bound mirror of
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]'s
worst-window floor); (3) the periodic comparison route -- the
truncated CF-convergent systems carry exact algebraic Perron data
(the cf_spectral_family and truncated_spectral_ladder claims of
this cluster), but NO inequality between the periodic roots and the
aperiodic rate is proved in either direction, and that comparison
mechanism is precisely what this door lacks.

**Honesty constraint.** Whatever mechanism is used must keep the
all-k quantifier carried by proof, not by finite sweep, and must
not smuggle in a limit-existence assumption (see the
limit_existence door).
