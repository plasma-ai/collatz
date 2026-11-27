---
name: theory/spine_potential/L11970_positive_occupation_comparison/_refutation
desc: "Complete author argument for L11970 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11970_positive_occupation_comparison/_refutation

***

[[theory/spine_potential/L11970_positive_occupation_comparison/_index|Claim L11970]]. All standing is author tier 0.


The laws and weighted push are those of L11969. Take K=9 and the
unchanged all-odd original E=1023. Its horizon image is
Y=39365=2*3^9-1, with mu_9(Y)>=p^9,
p=3^(1/4)/(1+3^(1/4)).

The complete support of nu_9 consists of 49,149 positive original
integers. The executable refutation reconstructs p_9(J) from all
512 originals and then follows every reference integer until 1,
recording all visits to Y. The last visit is at age 53, and all
references reach 1 by age 214. The subsequent 1,2 tails cannot
return to Y, so this is a complete occupation count, not a cutoff.
Integer fourth-root enclosures give

```text
mu_9(Y) / sum_(c>=0)(P_q^c nu_9)(Y) > 17/5,
(9/10)kappa^(-9) < 23/20.
```

For every B>=1 the left occupation mass at Y includes mu_9(Y),
whereas the right occupation is bounded by its fully counted
infinite occupation. This disproves the statement for every B.
The checker `evidence/util/occupation_obstruction.py` reconstructs
the band/odd-count histograms and the comparison visits; it reads
no success log or precomputed trajectory premise.

This obstruction has narrow scope. The actual scalar comparison
at K=9 already holds by
[[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]].
Positive occupation domination retains an expensive transient
atom at its old state even when its actual future has become cheap.
Moving the boundary forward and paying its preceding prefix is a
repair, formalized by
[[theory/spine_potential/L11971_stopped_green_boundary_consumer/_index|L11971]].
Moving the finite base beyond K=9 also avoids this particular
counterexample; no asymptotic occupation impossibility is proved.
