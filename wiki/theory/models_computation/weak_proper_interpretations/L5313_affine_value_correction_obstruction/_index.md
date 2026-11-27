---
name: theory/models_computation/weak_proper_interpretations/L5313_affine_value_correction_obstruction
desc: "Adding a finite subsequence correction or one positive character to the arithmetic value cannot give a weak proper value."
tags: []
sources: []
id: L5313
statement: |
  For the canonical mixed numerals and eleven rules of L5300, no value of either form V(w)=a val(w)+P(w), where a is real and P is a finite-degree real scattered-subsequence potential, or V(w)=a val(w)+b chi(w)+c, where a,b,c are real and chi(w) is a product of positive letter weights, is both weak on all canonical rule instances and uniformly proper on binary words.
status: proved
tier: 0
depends_on: ["L5300", "L5309"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5313_affine_value_correction_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Dependency roles

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 supplies the rules and the actual arithmetic value]].
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|L5309 excludes the pure subsequence case]] once its arithmetic
coefficient has been removed.

## Finite-degree correction

If a<0, V(f^k)=a 2^k+O(k^D) tends to minus infinity, so properness fails.
If a>0, take odd n tending to infinity. Its literal step increases val
by (n+1)/2, while P at both binary endpoints is O((log n)^D). Thus
V(n)-V(C(n))<0 for all sufficiently large such n, contradicting weakness.
Therefore a=0, and L5309 makes P constant.

## One positive multiplicative character

Write chi(w)=product lambda_(w_i), lambda_a>0. If b=0, the same arithmetic
comparison excludes the claim immediately. If b!=0, A preserves val, and
the four count-changing carry ratios have product one. They all have the
same weak direction, for either sign of b, so each is equality. This gives

    lambda_f=lambda_t=nu,  lambda_0=lambda_1=lambda_2=mu.

The boundary rules imply

    b(mu-nu)>=0,  b(mu-nu^2)>=0,
    -2a+b(nu-mu)>=0.

The first and third give a<=0. If a<0, properness on f^k requires
b>0 and nu>=2; otherwise its negative arithmetic term cannot be overcome.
Then mu>=nu^2, and terminal odd D after f^k gives

    |a|(2^k+1) >= b nu^k(mu-nu) >= b nu^k nu(nu-1).

For nu>2 this is impossible as k grows. For nu=2 it implies |a|>=2b,
whereas V(f^k)=(b-|a|)2^k+c cannot tend to infinity. Finally, if a=0,
properness forces b>0 and nu>1. The boundaries require
nu>=mu>=nu^2, again impossible.

Several coupled characters and arbitrary matrix correction blocks are
outside this statement. The theorem uses the positive sign and the exact
terminal rule tR->2R, not a divergence assumption about another map.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
