---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep
title: "Deep sources and the scope of the failed repairs"
desc: "Exact larger-exit and delayed-record examples, limits of free rational completions, and the surviving integer profile question."
tags: []
sources: []
created: 2026-10-27T13:06:13Z
updated: 2026-10-27T16:03:29Z
---

# Deep sources and the scope of the failed repairs

A source is called deep here when its last prefix inside the original
\(H(m)=\lfloor\log_2(m^{16})\rfloor\) horizon contains no 1 and
the sharp
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721 envelope]]
certifies no allowed rank drop from that prefix. Earlier observed
prefixes cannot do better, by monotonicity of the envelope.
The definition is a finite property of one actual integer.

## Exact hard instances

The first envelope column minimizes the observed prefix length, then
gives the first certified time at that prefix. Its extra valuation is
measured from \(H(m)\); it is not the actual first rank-drop time.

| Source \(m\) | First actual drop | First envelope: extra valuation, candidate time |
| --- | ---: | --- |
| 3542887 | 1 | 3, 1 |
| 30957503 | 14 | 7, 225 |
| 21146727 | 3 | 13, 3 |
| 1224961663 | 27 | 89, 293 |
| 1837442495 | 17 | 76, 292 |
| 3743559068799 | 1 | 2, 1 |
| 51173735510107 | 6 | 10, 13 |
| 100759293214567 | 58 | 81, 65 |
| 104899295810901231 | 1 | 10, 1 |
| 268360655214719480367 | 4 | 20, 5 |
| 6852539645233079741799 | 135 | 143, 138 |
| 7219136416377236271195 | 140 | 150, 143 |
| 2081751768559 | 28 | 142, 28 |

The first twelve entries are recomputed by the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|deep-source replay]].
The six large original seed integers starting with 3743559068799,
100759293214567, 104899295810901231, 268360655214719480367,
6852539645233079741799 and 7219136416377236271195 are numerical inputs
from Table 1 of
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|the stochastic-model source]].
The additional source 2081751768559 is replayed by the
joint-source group and refutes
[[theory/models_computation/annular_gluing/L5733_critical_height_comparison/_index|the separated support-height supplier]].
No record-holder or stochastic assertion from that work is a premise;
only their recomputed finite literal trajectories are used. The other
sources were selected from exact finite trajectories.

For \(m=1224961663\), the original exit is \(e=294\),
\(A_e=484\), \(n_e=4607\), while \(H(m)=483\), \(j_0=293\),
and \(T=302\). The supporting maxima move as follows:

| Comparison times | Support \(s\) | \(A_s\) | \(n_s\) | \(\mu_t-\mu_0\) |
| --- | ---: | ---: | ---: | ---: |
| 1 | 302 | 492 | 118097 | 29 |
| 2 | 309 | 502 | 252233 | 62 |
| 3–8 | 312 | 506 | 425645 | 79 |
| 9–27 | 339 | 557 | 1457 | 82 |

Every comparison through 26 fails, and time 27 drops. Later supports
lie beyond the first shifted shell; a support index can exceed \(T\)
because the comparison still uses its own shifted horizon. Thus a
single-shell closure and a uniform extra-depth bound of 17 are false.

Conversely one maximum may support many nondescents. At 30957503,
the same support 249 serves comparisons 1 through 13; the first
drop is 14. The claim that every comparison needs a fresh maximum
is false. The first exit letter is one at 21146727, 30957503 and
1224961663, so a forced non-one exit is false as well.

At the two largest sources in the table, the first ordinary dips are
133 and 138, while the first rank drops are 135 and 140. An ordinary
dip cannot silently replace a rank comparison.
[[theory/models_computation/annular_gluing/L5726_exit_height_descent/_index|L5726 gives the stronger conditional exit-height counterexample]]:
a first comparison can fail while the exit exceeds the original source.

## What shared-prefix blindness actually establishes

On a nonterminal segment, if a nondescending comparison had a maximizing
support inside the original horizon, then \(\mu_t\le\mu_0\).
But
\[
b_t/m=\prod_{i<t}(3+1/n_i)\le(10/3)^t,\qquad
(10/3)^{10}<2^{19},
\]
would give strict rank descent. Every support of a nondescending
comparison is therefore beyond \(j_0\). This does not require a
new maximum at each successive comparison.

For distinct positive odd \(m,y<2^{k+1}\), with \(m\) in annulus
\(k\ge1\), let \(v=v_2(m-y)\le k\).
Their common actual prefix has cumulative valuation \(A<v\);
at the first unequal letters \(a,b\),
\(\min(a,b)=v-A\). If its index is \(\ell+1\), then
\(\ell+1\le v\le k\), and the letter of \(m\) still ends inside
its original horizon, because
\[
2^{A_{\ell+1}}\le b_{\ell+1}\le4^{\ell+1}m
 <2^{3k+1}\le2^{16k}\le m^{16}.
\]
This proves a common-prefix limit, not the absence of arithmetic
relations between different sources or unequal times.

The rational completions in L5721 and
[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_index|L5722's stronger closed-window obstruction]]
defeat arguments that remain valid on their free rational completion
class. They do not defeat an additional integer invariant, a relation
at unequal times, or exact information from later states. The original
integer is already fixed by its early singleton residue.

Likewise the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/transport|paired carry change of coordinates]]
does not prove useful estimates impossible. A uniform bound for the
whole discrepancy is open; the stated simpler bounds are false.

## Repair and its limits

[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|Terminal padding constructs a positive infinite family]]
from any specified finite orbit to 1. Its sufficiently large binary
padding gives an in-horizon certificate and therefore does not cover
the deep remainder.

The surviving main test is the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|critical inverse source/profile construction]].
It retains all original constraints and now has
[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|two complete fixed-anchor certificates]].
The [[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_index|same-anchor rational bridges]]
show why both the integer anchor and the original binary source must remain in the state. The global affine majorant is refuted by
[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/_index|L5725]],
but no general impossibility of mixed-base source-height induction is
proved. The exact missing input is uniform coverage of the surviving
integer cells, not a replacement of the fixed source by word rarity.
