---
name: theory/models_computation/relational_induction/L8244_unbounded_bank_separation
title: "A native departure separates the source from all seven companions"
desc: "An ordinary positive CRT family has unbounded source-to-bank ratio before source descent, even while every companion falls below the original induction parameter."
id: L8244
statement: >-
  In L8243 set r=13,q=5 and write the exit parameter as Y, so the original source is n=kappa*Y+beta with kappa,beta defined in Conventions. For every s>=84 there are arbitrarily large positive original sources with Y=5+4^s U, U positive odd and U=1 mod3. At 2s further native clocks the source equals 9^s U-1 and the seven companion values equal 3^(s+a_i)U+2, with a=(0,21,5,1,1,8,1). Every nonempty source prefix through this point exceeds n, while all seven companions are below (n+1)/2. The source-to-largest-companion ratio is unbounded as s grows. These are ordinary integer realizations of the full source guards, not a single infinite 2-adic path.
status: proved
tier: 0
depends_on: [L8243]
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T03:34:59Z
---

# A native departure separates the source from all seven companions

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_proof|_proof]]: An ordinary CRT family sends the source arbitrarily far above all seven supplied companions before source descent.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** In L8243 set r=13,q=5 and write the exit parameter as Y, so the original source is n=kappa*Y+beta with kappa,beta defined in Conventions. For every s>=84 there are arbitrarily large positive original sources with Y=5+4^s U, U positive odd and U=1 mod3. At 2s further native clocks the source equals 9^s U-1 and the seven companion values equal 3^(s+a_i)U+2, with a=(0,21,5,1,1,8,1). Every nonempty source prefix through this point exceeds n, while all seven companions are below (n+1)/2. The source-to-largest-companion ratio is unbounded as s grows. These are ordinary integer realizations of the full source guards, not a single infinite 2-adic path.

**Conventions.** Put A=3^36, D=2^57,
Cq=19*3^34*(A^5-D^5)/(A-D),
kappa=2^146*D^5/(3*A^5*3^91), and
beta=-2^146*Cq/(3*A^5*3^91)-47/3. These satisfy
1/2<kappa<1 and beta<-6. The proof specifies the full reachable
ternary progression and the seven finite native base words.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Dependency roles.** [[theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_index|L8243 supplies the seven original suppliers]].

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

This is an obstruction to a fixed synchronous bank envelope. Its r=13
sources already have a positive smaller head h0=3^91*w-6 joining
at the first V^13 exit, as the
[[theory/models_computation/relational_induction/L8251_original_price_half_ladder/_proof|original-price donor calculation]]
shows. The theorem does not furnish an uncovered convergence instance.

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
