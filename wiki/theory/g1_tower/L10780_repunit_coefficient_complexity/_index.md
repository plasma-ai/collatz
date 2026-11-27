---
name: theory/g1_tower/L10780_repunit_coefficient_complexity
desc: |
  Fixed prime support or bounded signed binary complexity of the repunit coefficient permits only finitely many large-depth candidates.
tags: []
sources: []
id: L10780
statement: |
  Consider the partial prime-power repunit candidates of L10778 with d>=max(512,2h), signed clock window, integer v>=1 satisfying 3^(du-k)|2v*2^(2e)-s*2^e+s2, and z<=Z. For every fixed finite prime set P, only finitely many such parameter tuples (s,d,h,u,e,v) have all prime factors of v in P. For every fixed r>=1, only finitely many such tuples have v expressible as a sum of at most r distinct nonnegative powers of two with coefficients in {-1,1}. The latter remains true with any one fixed positive denominator in that representation. Neither cutoff is asserted effective or uniform in growing prime sets, term counts or denominators. Full decoder success is not required for these finiteness statements.
status: proved
tier: 0
depends_on: [L10778, L10779]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:35:06Z
---

# theory/g1_tower/L10780_repunit_coefficient_complexity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10780_repunit_coefficient_complexity/_proof|_proof]]: Fixed prime support or bounded signed binary complexity of the repunit coefficient permits only finitely many large-depth candidates.

***

The exact coefficient must escape every fixed prime support and every fixed
budget of signed binary terms along an unbounded-depth repunit family.
These statements allow arbitrary new primes in the separate repunit factor
$2^e+s_1$; they are distinct from a fixed-prime restriction on all cycle run
cofactors. A coefficient such as $2^a-1$ has bounded signed complexity even
though its usual binary digit count grows.

**Dependency roles.**
[[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 supplies
the exact divisibility and clock domain]];
[[theory/g1_tower/L10779_repunit_coefficient_height/_index|L10779 supplies
the upper coefficient bound and exponent comparisons]]. The finiteness
premise is the published
[[../library/levin_2019_gcd_vojta_blowups/_index|Subspace Theorem in Levin
(2019), Theorem 2.6]], with the normalization of section 2.3. The proof fixes
the field, places, dimension and forms and disposes of every exceptional
subspace. No varying-dimension conclusion is inferred.


**Standing.** Proved at author-recorded tier 0 by the complete argument in
[_proof.md](_proof.md), with the published premises stated there. No independent
review or Lean verification is claimed.

**How to verify.** Read the proof and its exact scope, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The finite checks test identities, integer anchors and specified controls.
They do not replace the infinite arguments or prove an unbounded cycle family.

## Roadmap

The stated claim has no remaining mathematical gap at author standing. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|unbounded-depth arithmetic selection and full decoder]]
remain open.
