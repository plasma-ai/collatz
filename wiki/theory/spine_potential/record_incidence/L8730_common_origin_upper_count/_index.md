---
name: theory/spine_potential/record_incidence/L8730_common_origin_upper_count
title: "A sufficient common-origin upper count"
desc: "A sufficient common-origin upper count."
tags: []
sources: []
id: L8730
statement: "For the partial positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, let C_n(Y) count positive sources at most Y admitting n literal steps. There exist fixed real constants K>0 and C such that C_n(K(3/2)^n)<=n+C for arbitrarily large integers n."
status: open
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# A sufficient common-origin upper count

[[theory/spine_potential/record_incidence/_index|..]]

***

## Statement and conventions

For the partial positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, let C_n(Y) count positive sources at most Y admitting n literal steps. There exist fixed real constants K>0 and C such that C_n(K(3/2)^n)<=n+C for arbitrarily large integers n.

The constants are chosen once. The cutoff is at the actual positive origin;
a translated interval chosen separately for each word or letter count is a
different statement.

## Standing

Open, with no asymptotic counterexample. By [[theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/_index|the lower consumer]],
this assertion would imply [[theory/spine_potential/record_incidence/L8723_positive_path_exclusion/_index|positive A/B exclusion]]. The reverse
implication is not established, and no classification as a weaker keystone
is asserted.

## Roadmap

[[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_index|Fixed letter-count clearance]] removes each fixed number of
edge strata. The [[research/spine_potential/record_incidence/counting_repairs|tested
counting repairs]] leave the unbounded middle strata untreated. An estimate
for their total count at the common positive origin is still required.
