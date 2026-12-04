---
name: theory/models_computation/L8424_expanding_negative_one_returns
desc: "An expanding chart has two infinite return families and two additional returns whose full cyclic output stays below actual source peaks."
tags: []
sources: []
id: L8424
statement: "For the shortcut Collatz map T, suppose a positive integer T-cycle, possibly traversed more than once, has a cyclic decomposition into N=1, A_r=11000(10)^r0, B_r=11(01)^(r+1)00 for arbitrary integers r>=0, C=110011000100 and J=11011011010000111100. Apply F(x)=(5x+1)/4 at boundaries and replace these blocks by 1, 00(10)^r1100, 01(10)^r1100, 000111100100 and 01001111010011110100 respectively. The literal output is a positive integer nonterminal T-cycle with the same total length and odd count and strictly smaller whole maximum. Every divisor, parity and height bound is supplied by the same original cyclic source. In particular a nonterminal unit cycle of least whole maximum cannot admit this decomposition."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:35:28Z
---

# theory/models_computation/L8424_expanding_negative_one_returns

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8424_expanding_negative_one_returns/_proof|_proof]]: An expanding chart has two infinite return families and two additional returns whose full cyclic output stays below actual source peaks.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L8424_expanding_negative_one_returns/_proof|full conditional proof]] supplies the original-source guards,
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
