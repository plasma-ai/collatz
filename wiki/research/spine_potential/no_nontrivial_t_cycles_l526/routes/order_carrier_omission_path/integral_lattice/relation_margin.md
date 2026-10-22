---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin
title: "A fixed determinant margin suffices"
desc: |
  A signed relation modulo the original gcd, of determinant N at most
  AK, gives log2(g) < (A+N/K)/2+1. The margin N <= 3AK/4 contradicts
  the qualified conductor lower bound for A >= 2048; the published
  all-m period floor closes the smaller range. Extraction stays open.
tags: []
sources: []
created: 2026-10-20T20:00:00Z
updated: 2026-10-20T20:00:00Z
---

# A fixed determinant margin suffices

**Standing.** This elementary argument by Plasma AI is author-recorded.
It sharpens the quantitative consumer in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]]. It proves an implication from a supplied relation, not the
existence of one. The source qualifications of its cycle consequence
are stated below; L526 remains open.

## Reducing a supplied signed relation

Let \(A,K\) be positive integers with \(2^A>3^K\), and let
\(g>1\) divide \(\Delta=2^A-3^K\). Suppose
\[
 2^u3^v\equiv\sigma\pmod g,\qquad \sigma\in\{1,-1\},
 \qquad 0<N=|Av+Ku|\le AK.                                  \tag{1}
\]
The modulus is prime to 6, so negative exponents are legitimate.
Inverting the relation if needed makes \(Av+Ku=N>0\), without
changing \(\sigma\). Subtract a multiple of \((A,-K)\) and write
the resulting vector as \((r,s)\), where
\[
 0\le r<A,\qquad As+Kr=N,
 \qquad L=\frac{A+N/K}{2},\quad N/K\le L\le A.                 \tag{2}
\]
Both \((r,s)\) and \((r-A,s+K)\) have sign \(\sigma\) modulo
\(g\) and determinant \(N\).

If \(r\le L\), use \((r,s)\). When \(s\ge0\), its positive
monomial is at most
\[
 2^r3^s\le2^{r+(A/K)s}=2^{N/K}\le2^L.
\]
When \(s<0\), clearing denominators gives \(2^r\) and
\(3^{-s}\), and
\[
 3^{-s}\le2^{-(A/K)s}=2^{r-N/K}\le2^L.
\]
If \(r>L\), use \((r-A,s+K)\). Its first exponent is negative
and its second is positive. Clearing denominators gives
\(2^{A-r}\) and \(3^{s+K}\); both are at most
\[
                  2^{A+N/K-r}<2^L.                            \tag{3}
\]

In all cases there are positive integers \(P,Q\le2^L\) with
\(g\mid P-\sigma Q\). Their difference for sign \(+1\) is
nonzero by unique factorization: equality would force the exponent
vector to be zero, contradicting \(N>0\). The negative sign gives
a positive sum. Also \(P\ne Q\), so the sum is strictly smaller
than \(2^{L+1}\). Consequently
\[
 \begin{aligned}
 \sigma=+1 &: \quad \log_2 g<L,\\
 \sigma=-1 &: \quad \log_2 g<L+1.                              \tag{4}
 \end{aligned}
\]
For any fixed \(0<\eta<1\), the bound
\(N\le(1-\eta)AK\) therefore gives
\[
                  \log_2 g<(1-\eta/2)A+1.                     \tag{5}
\]
No multiplicative-group order estimate or doubling of the signed
relation is required. A merely unspecified quadratic bound on \(N\)
does not imply a useful margin in (5).

## A concrete conditional conclusion for cycles

Use exactly the domain \(\Omega\setminus\mathcal E\) of the
combined sketch: primitive positive words other than \((2)\), with
\(\Delta>0\) and \(\Delta\mid\rho\), after subtracting only the
stated, qualified exclusions. There is no new exclusion in this
definition. On an actual survivor, \(g=\Delta\) and \(K<A<2K\).
Also \(g>1\): if \(2^A-3^K=1\), reduction modulo 8 rules out
\(A\ge3\), leaving only \((A,K)=(2,1)\) and the excluded word
\((2)\).

The width derivation in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|one-defect
closure]] consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]] to give
\[
               \log_2\Delta>A-10-14\log_2K.                   \tag{6}
\]
L328 retains tier 1 for its recorded derivation and the qualification
that Rhin's published source proof and computation are not verified by
that tier.

If every such survivor supplied a relation (1) with
\[
                             N\le3AK/4,                       \tag{7}
\]
then (4) would give \(\log_2\Delta<7A/8+1\). This contradicts
(6) whenever
\[
                       A\ge88+112\log_2K.                     \tag{8}
\]
In particular \(A\ge2048\) suffices. To check this without decimal
logarithms, take \(2^j\le A<2^{j+1}\), where \(j\ge11\).
Since \(K<A\),
\[
 88+112\log_2K<88+112(j+1)<2^j\le A.
\]
The middle inequality holds at \(j=11\); doubling its right side
dominates the increment 112 at each successive \(j\).

If \(A<2048\), then \(K<2048\). The already consumed
[[../library/hercher_2023_no_mcycles_91/_index|Hercher all-cycle
odd-period floor]] excludes this range: Corollary 24, Table 1, the
final all-\(m\) row on printed page 16 of the JIS version gives more
than \(7.20\cdot10^{10}\) odd members for a nontrivial cycle.
This is the same statement used in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|seventeen-defect
comparison]], at claims-checked source standing with its cited proof
and computational inputs unverified here. The JIS Definition 4 uses
\(695\cdot2^{60}\), the held arXiv v3 uses \(704\cdot2^{60}\),
and the consumed all-\(m\) row agrees. Neither the at-most-91-minima
theorem nor a raised L4 or \(2^{71}\) premise is substituted.
If this published period floor is not consumed, \(A<2048\) remains
an explicit finite obligation.

Thus (7), **if extracted on the exact integral complement**, would
complete this cycle argument on its stated source premises. The
quantitative demand is a fixed fractional saving, rather than a
power saving in \(A\). No extraction is supplied by this argument
or by the [integer-firing construction](_index.md).

The same comparison gives a useful necessary condition: an actual
survivor and any supplied relation with \(N\le AK\) must satisfy
\[
             N>AK-(22+28\log_2K)K.                            \tag{9}
\]
For sign \(+1\), 22 improves to 20. This is a lower bound forced
by a hypothetical integral cycle, not the upper bound that the
extractor still owes.

The [exact evidence](evidence/_index.md) checks the reduction on a
finite box with both signs, inversions and shifts. The argument above,
not the sampled box, proves (4)--(9). No original denominator is
replaced by a subword, a cofactor or a normalized carry.
