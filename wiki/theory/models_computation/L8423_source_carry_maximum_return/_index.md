---
name: theory/models_computation/L8423_source_carry_maximum_return
desc: "Two actual incoming source blocks pay a denominator of 729 for a complete maximum-descending return with chart (721x-296)/729."
tags: []
sources: []
id: L8423
statement: "For the shortcut Collatz map T, suppose a positive integer T-cycle, possibly traversed more than once, admits a cyclic decomposition into N=11011100011 and P=011100011. Applying F(x)=(721x-296)/729 at block boundaries, replacing N by N and P by U=011010101, and following literal T-steps produces a positive integer nonterminal T-cycle of the same total length and odd count and strictly smaller whole maximum. The two actual incoming source blocks pay the odd denominator at every boundary, including the cyclic first boundary. Thus an extremal nonterminal unit cycle of least whole maximum cannot admit this decomposition."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:35:28Z
---

# theory/models_computation/L8423_source_carry_maximum_return

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8423_source_carry_maximum_return/_proof|_proof]]: Two actual incoming source blocks pay a denominator of 729 for a complete maximum-descending return with chart (721x-296)/729.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L8423_source_carry_maximum_return/_proof|full conditional proof]] supplies the original-source guards,
all cyclic joins, positivity, nonterminality and every output height bound.
It does not claim that every ordinary source has the required decomposition.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|negative-template sketch]] uses this result to construct
a smaller whole maximum when its source-language hypothesis holds. Its
universal source-selection step is still open. No smaller-minimum conclusion
is asserted here.

## Verification

From the repository root, run

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py
```

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|evidence contract]] specifies the exact finite
checks, their domains and their limitations. The written proof supplies
the infinite conditional statement; execution does not confer review standing.

## Roadmap

No obligation remains in this author-recorded conditional construction.
The linked sketch retains the missing rule selecting a complete guarded
return chain from an arbitrary original ordinary source.
