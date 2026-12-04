---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/adaptive_mergers
title: "Adaptive incoming roots and the remaining coverage input"
desc: "Six exact joint CRT sources pass source-order replay; no uniform merger or natural root-rank inequality is proved."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Adaptive incoming roots and the remaining coverage input

***

Use the root A of
[[theory/models_computation/L12009_incoming_odd_root_coordinates/_index|L12009]]
and the constructor and window of
[[theory/models_computation/L12006_source_ordered_natural_reserve/_index|L12006]].

The formula A supplies a cheap growing incoming head, without an
independent inverse-state variable. Define the conditional induction
test

```text
mu_A(n)=least j with A(T^j(n))<n.
```

For units n>1, finding mu_A(n)<=w(n) gives the literal merger of
L12007. The hypothesis that this occurs for every unit n>=2^25, together
with the retained finite base and its 27 certificate, would imply
COV_U by strong induction. This is a sufficient input, not a form known
to follow from C. General incoming heads such as the Mersenne head in
L12007 remain another option when this special odd-head test misses.

The first test uses six explicit joint CRT sources with exact
J=v2(n+1), D=v3(n-1); each source satisfies n=1 mod3^D and
n=2^J-1 mod2^(J+1). The least congruence representative is adjusted
only to make the ternary valuation exact. These are individual integer
inputs, not a density experiment or an enlarged census.

| J | D | h(n) | mu_A | incoming odd length | first descent |
| --- | --- | --- | --- | --- | --- |
| 7 | 5 | 12 | 13 | 0 | 13 |
| 15 | 11 | 34 | 53 | 1 | 53 |
| 31 | 23 | 69 | 87 | 1 | 88 |
| 63 | 47 | 139 | 213 | 0 | 213 |
| 127 | 95 | 279 | 668 | 0 | 668 |
| 255 | 191 | 557 | 956 | 0 | 956 |

Every tested merger is inside 2h(n)^2. None occurs in the obstructed
initial odd run. Most coincide with first descent, so this test alone
does not show a uniform advantage of the added head. The smaller unit
anchors and the six sources were then certified by literal finite
prefixes and independently replayed in source order: 1444 anchor
certificates, 7098 stored vertices. This establishes actual K membership
for these six inputs; it does not establish their infinite joint domains.
At 31 the odd-head test still misses its window 50, retaining the need
for the already explicit stage-27 certificate.

**Exact open point after the repairs:** show that every fresh unit above
the finite base admits an actual earlier-unit merger within w(n), or
construct F on the full weighted root graph with its natural bound and
all-input payment. Neither the joint shadow obstruction nor the passing
tests provide an amortized inequality after arbitrary forward creation
and incoming-root switching. No such inequality is proved here. The
global COV_U input, the special mu_A input and the full natural F remain
open; no necessity or K status is asserted for either sufficient input.
