---
name: theory/models_computation/relational_induction/L8249_phase_offset_mergers
title: "Two finite merger seeds extend to arbitrary initial shadow length"
desc: "Two exact full-carry paired-word seeds yield original-priced merger families for every larger initial V-run length."
id: L8249
statement: >-
  Let V=OOOOEOOOEEE and take either finite seed (r0,c0,P,Q,R,d) from the formal_pumps field specified in Conventions, with (r0,c0)=(22,2^4*3^151) or (29,2^5*3^199). For every r>=r0, j=r-r0, and positive odd w satisfying 2^(11r+3)w=47 mod9 and 3^(7j)w=R mod2^d, set n=(2^(11r+3)w-47)/3 and h=2^(11j)c0*w-17. Then 0<h<n, the words OOE V^j P and V^j Q are native at n and h, and their endpoints agree. Such w exist for every r by ordinary CRT. The finite seed guards and both affine carries are retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# Two finite merger seeds extend to arbitrary initial shadow length

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8249_phase_offset_mergers/_proof|_proof]]: Two exact paired-word seeds extend to all longer initial V runs at the unchanged original price.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** Let V=OOOOEOOOEEE and take either finite seed (r0,c0,P,Q,R,d) from the formal_pumps field specified in Conventions, with (r0,c0)=(22,2^4*3^151) or (29,2^5*3^199). For every r>=r0, j=r-r0, and positive odd w satisfying 2^(11r+3)w=47 mod9 and 3^(7j)w=R mod2^d, set n=(2^(11r+3)w-47)/3 and h=2^(11j)c0*w-17. Then 0<h<n, the words OOE V^j P and V^j Q are native at n and h, and their endpoints agree. Such w exist for every r by ordinary CRT. The finite seed guards and both affine carries are retained.

**Conventions.** Each `formal_pumps` entry in the shared witness file defines
P=`source_tail`, Q=`head_tail`, c0=`coefficient0`, r0, R and d=`D`.
The proof shows explicitly how these finite seeds imply the unbounded
parameter statement.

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
