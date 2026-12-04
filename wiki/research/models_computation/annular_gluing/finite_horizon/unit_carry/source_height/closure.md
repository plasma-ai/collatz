---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure
title: "Finite anchor construction and the uniform closure gap"
desc: "A first-crossing normal form, finite profile construction, exact failed height and residue transfers, and the remaining original-source exclusion problem."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# Finite anchor construction and the uniform closure gap

The target is convergence for the literal positive integer shortcut. The
selected supplier P16 asks for a rank drop in the original finite window
\(1\le t\le T=j_1\), using \(R(n)=n^{10}2^{F_n(H(n))}\),
\(H(n)=\lfloor\log_2(n^{16})\rfloor\). The
[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|finite rank-jump consumer]]
then gives convergence. Exact exclusion of all original failing source cells
is P16 in these coordinates. Its converse from Collatz and its strictness
relative to Collatz are unknown. No weaker-keystone designation is claimed.

## The construction and its open implication

The [[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|exact source cells]]
retain one unchanged integer \(m\), its original interval, parity, every
valuation, and the absolute carry
\(C_{t+1}=3C_t+2^{A_t}\), with \(2^{A_t}n_t=3^tm+C_t\).
The [[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|finite core]]
gives \(m\ge3080831\) and \(n_t\ge33\) through the failure window.

The [[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_index|first gain-four crossing]]
selects an actual integer anchor \(z=n_s\) with common gain
\(4\le g\le12\), overshoot \(1\le h=A_s-H(m)\le11\), and
\[
m^{225}z^{15}<2^{8(\lambda(z)+g)},\qquad 3s<\lambda(z)+g.
\]
Every failed comparison before that crossing contains the same anchor and
has the exact shared profile
\(\mu_t-\mu_0=g+F_z(K_t-A_s)\). This avoids choosing an independent
support for each comparison.

For each fixed anchor the
[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|finite profile construction]]
uses only budget \(Q=\max(H(z),17D)\), where
\(D=\lfloor(\lambda(z)+G-1)/3\rfloor\). It does not follow an unknown
orbit to 1. The
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|signed-shell guard]]
partitions the bounded original source interval, and
[[theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/_index|three complete first-crossing partitions]]
exclude the anchors 32428961494589, 28825743550745 and 102328708446629.
Separately, the original maximizing-anchor class has the
[[theory/models_computation/annular_gluing/L5739_finite_anchor_floor/_index|complete finite floor at 2^29]].

**Open implication:** every such exact finite evaluator excludes a failure,
uniformly over all integer anchors and their actual profiles. Neither the
constructor's termination nor the finite anchor floor proves this. The
required new input must control the joint source interval/residue and the
carried horizon, or supply a well-founded relation on this enlarged state.

## The attempted height induction and its precise failure

An earliest crossing need not lower ordinary height, even when the original
first comparison fails. At \(m=2081751768559\), the crossing has
\((s,z,g,h)=(416,2643040165985,5,5)\), with \(z>m\); the actual first
rank drop is 28. At \(m=51173735510107\), the data are
\((460,54194779318049,9,1)\), again \(z>m\), with first drop 6.
These are counterexamples to a proposed supplier on the larger
first-comparison-failure domain, not P16 counterexamples.

The literal predecessor \(x=(2z-1)/3<z\) does lower endpoint height,
but its gain becomes \(g-9\in[-5,3]\) and its overshoot becomes \(h-1\).
It leaves the crossing class. Enlarging the class to allow that shifted
gain still fails the raw cap comparison, as
[[theory/models_computation/annular_gluing/L5740_carried_horizon_transport/_index|the exact horizon-reset counterexamples]]
show. At predecessors 1224961663 and 2081751768559, resetting the required
budget \(H(z)+1\) to \(H(x)\) loses respectively 29 and 21 profile units;
the corresponding cap \(M(z,12)\) exceeds \(M(x,3)\).

Carrying the horizon repairs the identity:
\[
F_x(B+a)=\max(0,19-10a+F_z(B)).
\]
For literal \(x\ge33\), the associated extended ranks have ratio
greater than 8. This gives no comparison to the native rank at the smaller
integer: the budget overhang remains. The native \(3n-1\) cycle through
5 returns to the same height while \(F_5(37+3r)=105+8r\). The identity
alone therefore supplies neither a well-founded decrease nor a
literal-plus-three exclusion. No source-conditioned payment for the
overhang is established.

## Why real and profile constraints do not finish the construction

The [[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_index|retained rational failures]]
remain failures under the sharper selection, with their original sources
unchanged:

| Source floor | Denominator | s | Integer z | g | h | A_s | H(m) | lambda(m) | lambda(z) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3316597 | 3^230 | 236 | 28825743550745 | 7 | 5 | 351 | 346 | 967 | 745 |
| 3488477 | 3^232 | 239 | 102328708446629 | 4 | 7 | 354 | 347 | 997 | 872 |

All complete rank comparisons fail. Every pre-anchor window includes its
anchor and satisfies the exact common-profile identity. The anchors and
their futures are ordinary integers. Yet the source moduli are \(2^{352}\)
and \(2^{355}\), whose least residues have 352 and 354 bits, outside the
original annulus 21. Only original integer occupancy rejects these words.
Thus a real/profile-only exclusion at this stated scope is false. It does
not refute the fully integral construction.

## Two-ended residues and the incomplete-period term

For an incoming word of length \(s\), valuation \(A\) and carry \(C\),
and an actual outgoing word of valuation \(B\), the anchor must satisfy
\[
z\equiv C2^{-A}\pmod{3^s},\qquad
z\equiv r_{\rm out}\pmod{2^{B+1}}.
\]
CRT constructs one exact class modulo \(M=3^s2^{B+1}\). In a half-open
interval of length \(Z\), its count is at most \(Z/M+1\). Dropping
the final 1 is false, even with a live literal incoming gain shell and a
large actual outgoing profile.

At \(z=380975615\), a literal reverse word of length 40 reaches source
591924973145 with valuation 74. It has all predecessors at least 33,
strict ballot and credit at least 4 after reverse valuation 11. The outgoing
word through \(H(z)=456\) has length 275, valuation 456 and profile 739;
its maximizing record has valuation 384. The combined least residue is
exactly \(z\), so its occupancy in annulus 28 is one, while
\(2^{28}/(2^{457}3^{40})<1\). The checker regenerates both words.
The source is outside critical original height; the example refutes the
relaxed density rule, not a transfer conditioned on all P16 hypotheses.

The critical scale precludes averaging over complete periods. Put
\(L=\log_2(100/33)\). The exact comparison
\(100^{2000}<2^{3199}33^{2000}\) gives \(L<3199/2000\). For either
kind of critical anchor, \(16\log_2m<A_s\), \(A_s\ge s\), and
\[
16\log_2z<(16L-15)s<\frac{1324}{125}s.
\]
Thus \(s>(500/331)\log_2z\). Since \(3^{12}>2^{19}\),
\(3^s>z^{2375/993}\). Even the ternary period exceeds the real
anchor scale. The missing input is a joint source-conditioned control of
the incomplete-period term. CRT invertibility supplies no such estimate.

## Scope of shell, excursion and word-count tests

[[theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/_index|An explicit integer family survives every fixed reverse depth]].
It defeats bounded-depth congruence extinction without original height;
its sources have \(A_s<H(m)\). It does not rule out a finite symbolic
family retaining real height and actual profile. Finite shell frequencies
do not establish a positive limiting survival probability.

Likewise \(z_q=3\cdot2^q-1\) has
\(\lambda(z_q)\ge9(q-1)\), from its initial literal one-run. An
excursion upper bound with slope below \(1500/331\) therefore fails on
all eligible anchors. Restricting to anchors meeting the complete incoming
constraints is a different, open problem. At \(q=31\),
\(z=6442450943\), \(\lambda=270\) and
\(z^{211}>2^{25\cdot270}\); a uniform ratio lower bound \(211/25\)
on all \(q\ge22\) is false.

For the original maximizing anchor, the sound scalar bounds are
\[
\lambda(z)>\frac{1500}{331}\log_2z-99,
\qquad
A_t<\frac{227323}{135000}t+\frac{11}{15}\quad(34\le t<s).
\]
For the second bound, rank nondrop gives
\(\mu_t-\mu_0>(19-10L)t>99\). Its supporting window must extend beyond
the anchor, so
\((19-10L)t<g+9(K_t-A_s)\) and
\(K_t-A_s<16Lt-15A_t\). Rearranging gives
\((154L-19)t/135+11/15\), bounded by the displayed rational slope.
These are necessary shape constraints, obeyed by real relaxations too.

A word of valuation \(V\) specifies one odd class modulo \(2^{V+1}\).
Its exact occupancy in \([2^k,2^{k+1})\) is \(2^{k-V-1}\) when
\(V\le k-1\); at \(V=k\) it is zero or one. Thus after the original
source bits are fixed, more steps reveal a deterministic continuation of
that same integer. No independent new source bits appear.
Finite singleton fractions in two searches give no asymptotic running-time
lower bound. Word-rarity estimates and heuristic exponents supply no
pointwise exclusion on these short annuli.

## Carry compression and ordinary-height blocks

The affine identity alone does not provide a few-digit carry. On the actual
occupied words starting at 16408062403 and 10383226991, with lengths
320 and 318 and valuations 510 and 511, the carries have 229 of 328 and
213 of 325 nonzero ternary digits. Their low incoming-length endpoint
digits have counts 223 of 320 and 209 of 318. These finite tests do not
prove an asymptotic digit theorem. A special-family compression for
critical carries would be additional mathematics, not a known premise.

An ordinary-height block follows the actual orbit of its start \(x\)
until cumulative valuation first exceeds \(\lfloor\log_2x\rfloor\).
Sixteen such blocks end below each of the six tested sources
1723519, 1224961663, 2081751768559, 6852539645233079741799,
7219136416377236271195 and \(2^{3000}-1\). The test stops at literal 1
if reached sooner. Native cycle controls do not contract below their
chosen sources in these tests.

The bridge to P16 is false: at 2081751768559, the sixteen-block endpoint
has valuation 788, beyond the original allowed budget \(K_1=665\).
Ordinary contraction there is not an allowed rank comparison. After the
first block the original annular source cell already has at most one
integer, so later blocks do not restore independent occupancy.

Universal sixteen-block ordinary contraction remains an open sufficient
condition for convergence, in a different block-height descent frame.
Its possible use would require a direct pointwise contraction argument and
a different consumer. It is not an established repair of the source-window
induction. The evidence for these scoped tests is the `pinning` selection
in the local evidence driver.

All results here are author-recorded. No target refutation, independent
tier, impossibility of every symbolic certificate, or universal rejection
property is inferred from these failures.
