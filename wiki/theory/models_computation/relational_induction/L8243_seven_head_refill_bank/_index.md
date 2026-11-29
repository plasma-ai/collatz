---
name: theory/models_computation/relational_induction/L8243_seven_head_refill_bank
title: "Seven smaller original heads supply every refill phase"
desc: "Seven explicit positive heads below the original source reach a complete cyclic companion bank after five native refill blocks."
id: L8243
statement: >-
  For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, f(Y)=3^34(9Y+19)/2^57, e=(2,18,9,2,2,3,2), p=(5,1,43277,37,7,10,17), and H_i(Y)=3^e_i Y-p_i. For every r>=13, positive odd w with 2^(11r+3)w=47 mod9, and q>=5 for which OOE V^r B^q is native at n=(2^(11r+3)w-47)/3, each of the seven H_i(f^q(3^(7r)w)) is reached by an explicit ordinary positive head h<n. The seven heads are the formulas in Conventions. Fixed native length-57 words carry H_i(Y) to H_(i+1 mod7)(f(Y)) on exactly the source B guard. This covers all seven phases during the refill run, without asserting merger coverage at every departure.
status: proved
tier: 0
lean: Collatz.L8243.claim
depends_on: []
created: 2026-10-28T01:11:29Z
updated: 2026-11-25T01:24:40Z
---

# Seven smaller original heads supply every refill phase

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_proof|_proof]]: Seven positive original heads supply every phase of a compound refill, with exact word guards and prices.

***

The [proof](_proof.md) is author-recorded at tier 0. The declaration named
in the `lean:` field, `Collatz.L8243.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
verification record is retained, so the tier stays as recorded (tier 0). No
independent verification or solution of the Collatz conjecture is claimed.

**Scope.** For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, f(Y)=3^34(9Y+19)/2^57, e=(2,18,9,2,2,3,2), p=(5,1,43277,37,7,10,17), and H_i(Y)=3^e_i Y-p_i. For every r>=13, positive odd w with 2^(11r+3)w=47 mod9, and q>=5 for which OOE V^r B^q is native at n=(2^(11r+3)w-47)/3, each of the seven H_i(f^q(3^(7r)w)) is reached by an explicit ordinary positive head h<n. The seven heads are the formulas in Conventions. Fixed native length-57 words carry H_i(Y) to H_(i+1 mod7)(f(Y)) on exactly the source B guard. This covers all seven phases during the refill run, without asserting merger coverage at every departure.

**Conventions.** The seven original heads, in order, are
2^(11r-4)*3^3*w-17; 2^(11r-5)*3^4*w-17;
2^(11r-139)*3^88*w-17; 2^(3l)*3^g*w-5 and
2^(3l)*3^g*w-7 with 7r+2=2l+g, g in {0,1};
2^(3l)*3^g*w-10 with 7r+3=2l+g; and 2^(7r+18)*w-1.
The `bank` and `suppliers` fields retain the native words. A bank member
is a tail of an original smaller head; it need not itself be below n.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

[[research/models_computation/relational_induction/paired_refill/evidence/_index|The exact evidence specification]]
distinguishes finite word certificates and calibrations from the mathematical
arguments that establish the unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research explains the remaining coverage and trace problem; this card
asserts no solution of that problem.
