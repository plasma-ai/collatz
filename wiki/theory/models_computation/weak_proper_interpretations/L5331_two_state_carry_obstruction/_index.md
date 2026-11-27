---
name: theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction
desc: "The complete nonnegative carry-comparison certificate is impossible in one or two dimensions."
tags: []
sources: []
id: L5331
statement: |
  No tuple of dimension one or two satisfies all the initial, carry, terminal and strict row-growth hypotheses of L5327, for any nonzero nonnegative initial row alpha and any strictly positive terminal column beta.
status: proved
tier: 0
depends_on: [L5327, L5330, L5322]
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/two_state_algebra|two_state_algebra]]: An elementary two-state classification and the obstruction for weighted affine canonical numeral values.

***

## Proof

For one state the actual 3->5 comparison gives t>=f*t; strict row growth
requires f,t>1, a contradiction. For two states and irreducible F+T,
either both digits are invertible or one has rank one, since their row
sums are positive. Both cases are excluded by [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|L5330]].

For reducible F+T, the following direct argument uses the full
[[theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/_index|carry criterion]], including its boundary inequalities. The
finite path used below is the one in
[[theory/models_computation/weak_proper_interpretations/L5322_strict_extension_obstruction/_index|L5322]].

After a simultaneous coordinate permutation take F,T upper triangular.
If both are diagonal, their diagonal entries exceed one, so appending any
digit strictly raises W. This contradicts the actual trajectory from 27
to 445, whose canonical binary word is b(27) followed by ttft.

Otherwise M12>0. The (2,2) entry of the nonnegative commutator MS-SM
is -M12*S21, so every Bc is upper triangular too. Each individual carry
slack has zero diagonal (their nonnegative diagonal entries sum to the
zero trace of a commutator). Write F's diagonal (a,d0), T's (b,d1);
d0,d1>1. If alpha1=0, W is a scalar positive product of d0,d1, again
strict under append, a contradiction.

Let alpha1>0. Initial top entries give (B0)11>=b and (B1)11>=a^2.
The diagonal carry equalities prohibit exactly one of a,b being zero.
If both are zero, every nonempty digit product sends alpha into the second
coordinate, where appends strictly raise W; the same 27-to-445 path applies.

Otherwise a=b>0 and all top carry entries equal p>0. If a>1, T beta>beta
componentwise and F beta>=beta, so the appended ttft still gives a strict
increase. Thus it remains to consider 0<a<=1.

The bottom carry equalities say either all bottom carry entries are zero,
or they are a common q>0 and d0=d1=d>1. In the first case the (1,2) entry
of FB0-B0F is (a-d0)*(B0)12-F12*p<0, since F12>=lambda-a>0.
This is impossible.

In the second case put f=F12>0,t=T12>0. The exact readout is

    W(n)=alpha1*beta1*a^L + beta2*d^L*(alpha2
         +(alpha1/d)*sum_{j=1}^L (a/d)^(j-1)*e_j),

where e_j=f or t according to the actual j-th binary digit. For the
same-length odd steps starting at 2^L+1, divide weakness by d^L and let
L increase. The limit difference is alpha1*beta2*(f-t)/d, so f>=t.
For steps 2^(L+1)-1 -> 3*2^L-1, the limit difference is

    beta2*((1-d)*alpha2 + alpha1*((1-a)*t/(d-a)-f)).

It is strictly negative because d>1, 0<a<=1, f>=t>0, alpha1>0 and
alpha2>=0. Contradiction.

This excludes the reducible two-state case, without entry boxes, fixed
beta, or a normalization of alpha.
This does not exclude arbitrary two-state interpretations without these
carry comparisons, nor signed/quadratic interpretations.

An independent elementary analysis of the irreducible two-state case,
including the weighted affine numeral obstruction, is retained in
[[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/two_state_algebra|the two-state algebra note]].


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
The proof is given here; no numerical search is a premise.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
