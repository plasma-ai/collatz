---
name: theory/models_computation/L8429_paired_word_cycle_surgery
desc: "A paired-word grammar pays the original-source divisor and all phase heights for complete cyclic surgery at two halving clocks."
tags: []
sources: []
id: L8429
statement: "Let T_q(x)=x/2 for even integers and (3x+q)/2 for odd integers, with q positive and odd. Fix j in {1,3}, s=2^j. Build equal-length words Q,R,S by concatenating common tokens (0,0,0), (1,1,1), and move tokens (10^(2j),0^(2j)1,0^j10^j), with at least one move. If their common length p and odd count k satisfy B=2^p<A=3^k<sB, then any positive ordinary integer T_q cycle with word W=QR0^(2j), starting at y with actual row z=T_Q(y), supplies the positive ordinary integer T_q cycle V=S0^j at x=(s*y+z)/(s+1), whose whole maximum is strictly smaller. VV and W have equal length and odd count. If q=1 and the source is nonterminal, the output is nonterminal. This is conditional on the displayed source word; universal occurrence is not asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:22:03Z
---

# theory/models_computation/L8429_paired_word_cycle_surgery

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8429_paired_word_cycle_surgery/_proof|_proof]]: Carry identities, source congruences and convex phase bounds give a smaller closed ordinary cycle without changing the offset.

[[theory/models_computation/L8429_paired_word_cycle_surgery/evidence/_index|evidence/]]: Finite paired-word instances, native guard checks, whole-cycle heights, and counterexamples to broader clock and carry rules.

***

## Roadmap

The [proof](_proof.md) uses two actual entrances of one source cycle.
Their congruence pays the denominator of a weighted mean; paired word
identities then pay every intermediate height and the final join.
The output uses the same original offset and its own physical parity.

The affine reference is negative and may be rational. The actual source
and output are ordinary integers. Repeating the output twice preserves
the complete source type, so literal unit nonterminality is preserved.

This is a conditional splice. The
[[theory/models_computation/L8430_paired_word_winding_obstruction/_index|winding obstruction]]
shows why arbitrary repeated source traversals cannot supply its grammar.
The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/cycle_averaging|cyclic averaging analysis]]
separates the successful construction from failed guard and height relaxations.

## Evidence and standing

Author-recorded, tier 0. No independent examination or proof of L526 is
claimed. The [evidence](evidence/_index.md) checks exact finite instances,
the symbolic identities through their integer coefficients, and controls.
The written induction proves the unbounded grammar.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L8429_paired_word_cycle_surgery/evidence/main.py
```
