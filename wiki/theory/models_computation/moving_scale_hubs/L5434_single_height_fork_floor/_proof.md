---
name: theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_proof
title: "A single-height complete-mask fork lower bound \u2014 argument"
desc: "Two fertile cones yield exponent 21/16 at every reached large height and remove the adjacent-height restriction."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# A single-height complete-mask fork lower bound — argument

[[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_index|Claim and standing]]

The specified \(e_0\) exists because powers of 2 run through the units
modulo 9. Both \(r_0,r_1\) are odd and have residue 2 modulo 3, so are
fertile, and \(R_0<2^{12}w/3<2^{11}w\).

L5433 supplies, in each cone, at least
\(L=(c/B_0)(X/R_0)^{21/32}\) distinct endpoints in \(S_A^-\).
Their paths to \(r_i\) stay below \(A/2\). The last edge to \(w\)
also stays below \(2A\), since its unshortened peak is \(3r_i+1\)
and the box hypothesis bounds \(R_0\) far below \(A\).
Their odd arms have at most
\(7+\lceil32\log_2X\rceil\le K(A)\) edges.

The two cones cannot meet before \(w\). Such a meeting would force a
forward return through two distinct immediate odd predecessors of \(w\),
making a cycle entirely below the boundary. This contradicts the assumed
complete exit of \(w\). Their first common odd vertex is therefore
\(w\), and both arms are nonempty. They have the same exact upper-exit
integer, rather than independent exit bits. Counting both orientations gives
\(2\omega(w)L^2\), as claimed.

An unbounded orbit of one ordinary integer is injective: a repeat would
make it eventually periodic. It therefore eventually leaves every finite
set. After an odd step and halving it contains a fixed fertile odd \(w\).
That root reaches every height. With \(w\) fixed the lower bound is
\(c_wA^{21/16}\) at every sufficiently large dyadic \(A\), contradicting
the stated zero liminf. There is no adjacent-height pigeonhole in this
argument. An adjacent lower bound alone would not suffice: the abstract
sequence alternating 0 and 1 has positive adjacent sums and infinitely
many zero terms.

For the record consequence, remove initial halvings from \(m\) and
take the odd part of its first odd image, obtaining fertile odd \(w\le2m\).
The initial segment has maximum at most \(2m\). Above that height,
reaching \(2A\) forces \(w\) to reach it. The box condition holds once
\(A\) exceeds an absolute constant times \(m\). Since
\(\omega(w)\ge1/w\) and \(R_0<2^{11}w\), the lower bound becomes
\(cA^p/m^{p+1}\), \(p=21/16\). Compare it with \(DA^\beta\)
and choose a sufficiently large dyadic height proportional to
\(m^{(p+1)/(p-\beta)}\). That height is unreachable. For the stipulated nonnegative exponent
\(\beta<p\), the displayed record power exceeds 1, so the box
threshold and the bounded initial segment are both covered.

The two sparse tests use \(w=1,A=2^{120}\), with 188 and 307 endpoints,
and \(w=3\cdot2^{511}-1,A=2^{633}\), with 222 and 562 endpoints.
The former is killed by its known cycle; the latter has an explicit finite
exit along \(T^j(w)=3^{j+1}2^{511-j}-1\). Their longest arms are 14 and
20. No divergence is asserted. Removing the mask admits the known basin
of 1 and makes the subcritical unmasked upper premise false.
