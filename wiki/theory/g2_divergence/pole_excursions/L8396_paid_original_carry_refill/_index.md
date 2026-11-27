---
name: theory/g2_divergence/pole_excursions/L8396_paid_original_carry_refill
title: "The original carry pays a refill beyond integer-cycle contact"
desc: "The original carry pays a refill beyond integer-cycle contact."
tags: []
sources: []
id: "L8396"
statement: "Let B=111111111111010010101001001110111000, U=11110111000, and H be the length-348 weight-212 inherited suffix defined in the proof. For every q>=0 and positive ordinary n whose actual prefix is B U^q H, put b=(2187n+30859)/2^(36+11q), choose delta=-5,-9,-7 for q=0,1,2 mod3, and j=7q+16-delta. Then a=-1+2^(j-2)b is a positive integer congruent to 4 mod9, m=(8a-5)/9 satisfies 0<m<n, and T^(3+j+346)(m)=T^(36+11q+348)(n). The full multiplier ratio is 243/2^(19+delta+4q)<=243/16384. If n diverges with H2, so does m and the same ratio equals kappa(m)/kappa(n)."
status: "proved"
tier: 0
depends_on: ["L8390"]
created: "2026-10-28T00:20:00Z"
updated: 2026-10-28T00:28:46Z
---

# The original carry pays a refill beyond integer-cycle contact

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** Let B=111111111111010010101001001110111000, U=11110111000, and H be the length-348 weight-212 inherited suffix defined in the proof. For every q>=0 and positive ordinary n whose actual prefix is B U^q H, put b=(2187n+30859)/2^(36+11q), choose delta=-5,-9,-7 for q=0,1,2 mod3, and j=7q+16-delta. Then a=-1+2^(j-2)b is a positive integer congruent to 4 mod9, m=(8a-5)/9 satisfies 0<m<n, and T^(3+j+346)(m)=T^(36+11q+348)(n). The full multiplier ratio is 243/2^(19+delta+4q)<=243/16384. If n diverges with H2, so does m and the same ratio equals kappa(m)/kappa(n).

**Standing.** Author-recorded proof, tier 0. No independent review, Lean
warrant, or proof of L528 is claimed. The finite and formal scopes in the
statement are essential.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/contact_accounting|The complete proof is in the section “A paid refill from the complete original carry” and its following deductions]]. Three exact retained collision words and the original carry modulo nine supply every inverse guard. The construction extends the integer-reference contact calculation but gives no arbitrary-source occurrence theorem.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the ordinary merging multiplier identity and divergence/H2 transfer]].

## How to verify

Read the complete argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/_index|the exact evidence contract]]. The owned main.py reruns the declared arithmetic and finite
certificates. The written reductions carry all-length and all-parameter
quantifiers; successful finite examples alone do not supply those reductions.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|The source-descent sketch retains the missing actual-source occurrence link]].
