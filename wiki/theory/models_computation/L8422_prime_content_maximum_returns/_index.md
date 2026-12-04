---
name: theory/models_computation/L8422_prime_content_maximum_returns
desc: "Two explicit cyclic return languages have complete unit guards and strict whole-maximum descent with fixed prime-to-six slope content."
tags: []
sources: []
id: L8422
statement: "For the shortcut Collatz map T, let a positive integer T-cycle, possibly traversed more than once, have a cyclic decomposition into the N and P words of either parameter row in the proof: center -136 and slope 53/256, or center -91 and slope 1349/1458. At each boundary apply F(x)=v+rho*(x-v), replace N by N and P by the corresponding displayed U, and take literal T-steps. The resulting output is a positive integer nonterminal T-cycle of the same total length and odd count and with strictly smaller whole maximum. Every guard is supplied by that same original cyclic source. Consequently a nonterminal unit cycle of least whole maximum admits neither decomposition."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:35:28Z
---

# theory/models_computation/L8422_prime_content_maximum_returns

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8422_prime_content_maximum_returns/_proof|_proof]]: Two explicit cyclic return languages have complete unit guards and strict whole-maximum descent with fixed prime-to-six slope content.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L8422_prime_content_maximum_returns/_proof|full conditional proof]] supplies the original-source guards,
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
