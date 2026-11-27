---
name: theory/g0_cycles/shifted_gcd/L10111_binary_context_floor/_proof
title: "A binary valley and period floor \u2014 proof"
desc: "Exact scope and argument for the author-recorded claim."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A binary valley and period floor — proof

***

Let u_min<=2^154. A forward logarithmic increment is at most

    A=14ln3-22ln2+1/(8*16874602496-1),

and a backward increment is at most C=21ln2-13ln3. The positive
correction in log(R_t(u)/u) is smaller than the reciprocal of
8R_t(u)-1, so the L10106 floor makes A valid at every phase.
The backward bound follows by discarding that positive correction.

At least 1+floor(33ln2/A)+floor(33ln2/C)=258 distinct phases
therefore lie below 2^187. L10110 guarantees that these two finite
neighborhoods of the cyclic minimum do not wrap or overlap.
The exact binary count in L10109 is f(187)=257. This is a
contradiction, so u_min>2^154.

Use the ordinary floor F=2^154+1 in the reciprocal majorant. Exact
rational logarithm intervals and the explicit omitted tail give
Lambda<7.006948989e-46. The same one-sided continued-fraction
certificate as in L10110 has its first admissible denominator

    m=168434045292995556058742473466917631816142893,
    T=2303519218211026048951128000081467917491738645.

Its positive logarithmic gap is below 4.859152842e-46; the preceding
lower record has gap above 2.467126630e-45. The evidence checks every
intervening record against exact rational intervals. Hence every
ordinary binary return cycle has at least the stated period.

No unrestricted finite-perturbation or bounded-discrepancy exclusion is
part of this statement. A prescribed discrepancy bound can be combined
with a separate qualified logarithm lower bound only with its length
and discrepancy quantifiers retained.
