---
name: theory/models_computation/L7734_unbounded_phase_renewal/_proof
title: "A short literal phase renews arbitrarily long later phases: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# A short literal phase renews arbitrarily long later phases: proof

***

This proves [[theory/models_computation/L7734_unbounded_phase_renewal/_index|the stated claim]] at author standing.


Use $g,h$ and their maximal-run identity from
[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]].
Put $C_r=65(81^r-64^r)/17$ and $M=2^{6r+s+1}$. Choose a
positive integer $C$ satisfying

\[
81^rC+C_r\equiv2^{6r+s}\pmod M,
\qquad128C\equiv65\pmod{81}.
\]

The coefficients are invertible in their respective moduli, and
$M,81$ are coprime. A sufficiently large solution makes
$A=(128C-65)/81>0$. The first congruence makes $C$ odd and
$g^r(C)=(81^rC+C_r)/64^r$ integral with valuation exactly $s$.
Final integrality gives every intervening $U$ guard. Since this
endpoint is even, its $17g^r(C)+65$ is odd; therefore
$v_2(17C+65)=6r$. The following maximal halving phase has length
exactly $s$.

At the earlier source, $g(A)=2C$. Moreover

\[
17A+65=64(34C+65)/81.
\]

The integer quotient $(34C+65)/81$ is odd, so the maximal initial
$g$ run is exactly one. The maximal subsequent halving run of
$2C$ is one. The full native path from $4A$ is
$U E U^rE^s$, and ends at a positive multiple of four. It obeys
the halt guard, and no CRT realizer is changed during it.

Finally $C=(81A+65)/128<A$, because the enabled source has
$A\ge15$. Thus the arbitrary recharge is numerically paid at this
phase boundary. This refutes only a bound based on the previous phase
lengths; it supports rather than refutes source-sensitive checkpoint
payment. Longer expanding renewals require the additional analysis of
L7733.
