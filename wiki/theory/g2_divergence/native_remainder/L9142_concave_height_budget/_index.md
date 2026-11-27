---
name: theory/g2_divergence/native_remainder/L9142_concave_height_budget
title: L9142 Original-height concave clock budget
desc: An open binary native-source inequality allowing a concave clock with slopes between four fifths and one and error paid by the original integer.
tags: []
sources: []
id: L9142
statement: |
  For every N>=2 and binary word s of length N, let r be its least
  positive native shifted source modulo 128^N for blocks M_0=1101110
  and M_1=1110110 under S(z)=3z/2 for even z and (z+1)/2 for odd z.
  Set R=(13r-(172-36s_0))/128. Let U_k and V_k be the actual zero
  positions of r and R, indexed from zero. There exists a concave
  f:[0,infinity)->R, f(0)=0, whose every secant slope lies in [4/5,1],
  such that |V_k-f(U_k)|<=(log_2 r)/2 whenever both U_k and V_k
  are less than 7(N-1).
status: open
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9142 Original-height concave clock budget

[[theory/g2_divergence/native_remainder/_index|..]]

***

This proposed estimate is CC. The stronger
[[theory/g2_divergence/native_remainder/L9136_original_height_zero_budget/_index|fixed-slope budget HB]]
would imply it by $f(t)=6t/7$. The
[[theory/g2_divergence/native_remainder/L9146_concave_budget_facets/_index|exact facet formula]]
turns each finite instance into explicit rational inequalities.

**Standing.** Open. Every prefix through eighteen blocks and 544 retained
longer inputs passes the stronger fixed-slope tests at $4/5$, $5/6$,
and $6/7$. Sixty further 300-block sources pass CC; twenty have a
strictly better concave fit than every affine fit in the stated slope
range. The [[research/g2_native_remainder/height_suppliers/evidence/_index|evidence]]
states the exact coverage. No finite bank proves this all-length claim.

## Conditional use on one ordinary source

Fix an ordinary infinite binary source $r$ before taking prefixes. Its
least representatives $r_N$ are at most $r$ and eventually equal $r$.
Adding $h128^N$ to a representative adds $13h128^{N-1}$ to its
remainder, preserving the entire tested output word. Thus every clock
provided by CC can be viewed as an estimate about the already fixed
output, with the common error bound $(\log_2r)/2$.

These clocks satisfy $(4/5)t\le f_N(t)\le t$ and have common
Lipschitz constant one. Subsequence extraction at rational times and
Lipschitz extension gives a limiting concave clock with the same slope
bounds. Each fixed actual zero pair is eventually tested, so its
inequality passes to the limit.
[[theory/g2_divergence/native_remainder/L9141_concave_clock_consumer/_index|L9141 then supplies]]
divergence and bounded-depth pd returns of the same smaller original
$R-1$. This is compactness of estimates, not of changing integer sources.

## Roadmap

Prove the whole-original facet price or produce an ordinary counterexample.
Charging a new facet only to a nonzero source lift is false: the retained
fourteen/fifteen-block witness has unchanged original and increasing
minimum budget. The
[[research/g2_native_remainder/height_suppliers/controls|controls]]
preserve that counterexample and the rational price failures. Neither
refutes CC. Arbitrary H2 requires its own clock supplier and growth reserve.
