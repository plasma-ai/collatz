---
name: theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion
desc: "Finite entrywise carry comparisons and strict row growth are a sufficient weak proper mixed-numeral certificate."
tags: []
sources: []
id: L5327
statement: |
  Let F,T,B0,B1,B2 be nonnegative d-by-d real matrices, alpha a nonzero nonnegative row, beta a strictly positive column, and lambda>1. Suppose alpha*T<=alpha*B0, alpha*F^2<=alpha*B1, alpha*F*T<=alpha*B2; B0*F<=F*B0, B0*T<=F*B1, B1*F<=F*B2, B1*T<=T*B0, B2*F<=T*B1, B2*T<=T*B2; F*beta>=beta and B2*beta<=T*beta; and F*1,T*1>=lambda*1, all entrywise. Then W(n)=alpha A_b(n) beta is weak for every shortcut step from n>=2 and W(n)>=min(beta)*(alpha*1)*lambda^|b(n)|. These matrices also weakly orient all eleven literal mixed-numeral rules in nonnegative contexts.
status: proved
tier: 0
lean: Collatz.L5327.claim
depends_on: [L5326]
created: 2026-10-26T21:45:00Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5327; no numerical solver or cached success is used.

***

## Criterion and proof

Use row products with A_0=F,A_1=T and b(n) the actual binary word below
its leading 1. Group the hypotheses as initial comparisons (I), the six
carry comparisons (C), terminal comparisons (D), and row growth (P).

The initial comparisons establish z(3m+c)<=z(m)B_c at m=1. The two
transitions of [[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|the reduced joint system]] and the six carry
comparisons propagate these three row inequalities on appending either bit.
Nonnegativity is what allows the existing row inequality to be multiplied
on the right. Thus

    W(3m+2)<=z(m)B_2 beta<=z(m)T beta=W(2m+1).

Also z(m)F beta>=z(m)beta, giving the even comparison. Write
epsilon=min_i beta_i>0. Each digit multiplies the row sum by at least
lambda, so

    W(n)>=epsilon (alpha 1) lambda^|b(n)|.

This proves properness uniformly over all canonical words. The reduced
consumer in [[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326]] then proves boundedness if such data exist.

Interpret the three ternary symbols by B_0,B_1,B_2. The six (C)
comparisons are precisely the carry orientations; (I) gives the three
leading-digit rules and (D) the two terminal rules. Every allowable
nonnegative row or column context preserves these entrywise inequalities.
Hence the criterion supplies the stronger mixed-word interpretation too.
Its hypotheses are incompatible by [[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|the positive-terminal spectral theorem]].
The conditional consumer remains valid. It is not a strictly weaker keystone.

## General odd image and controls

For the odd image a*m+b, with odd a>=1 and 0<=b<a, use carries B_c for
0<=c<a. The corresponding comparisons are

    alpha A_b(a+c)<=alpha B_c,
    B_floor((a*x+c)/2) A_((a*x+c) mod 2)<=A_x B_c,
    B_b beta<=T beta,

for x in {0,1}, together with the same even and row-growth conditions.
Here A_b(a+c) means the product for the binary word of a+c below its
leading 1. The identical induction proves the general consumer.

The evidence accepts F=T=2I, B_0=I, beta=(1,8), alpha=e1 for the
halving map with odd image m and 1 terminal. It rejects using these data
as a Collatz certificate. For 3x-1 and 5x+1 the odd-image parameters are
(3,1) and (5,3); a valid certificate would prove boundedness for that map.
No divergence claim for 5x+1 is assumed. Bounded cycles are allowed.


## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5327.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states every part of the statement field, weakness at every shortcut step, the
growth bound, and the orientation of the eleven literal rules in nonnegative
contexts. Its proof uses the row-series definitions of
[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326]]. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
