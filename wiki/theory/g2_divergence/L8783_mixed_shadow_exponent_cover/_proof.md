---
name: theory/g2_divergence/L8783_mixed_shadow_exponent_cover/_proof
title: "A certified mixed cover of shadow exponent classes: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# A certified mixed cover of shadow exponent classes: argument

***

The mathematical inputs are the 318 explicit guards and finite edge paths
in `wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/assets/mixed_shadow_certificates.json`.
They were obtained by bounded mixed-graph searches. The verification entry
point reads those paths directly and does not read a search result or cached
success output.

For each path it independently reconstructs the rational coefficients and
depth, checks every source-cylinder valuation and binary inequality, and
checks the terminal original-price inequality in
[[theory/g2_divergence/L8782_mixed_source_cylinder_descent/_index|L8782]]. It verifies 317 distinct residues at precision eight,
all congruent to two modulo nine, with maximum required binary precision
25. Precisely 173 of these paths use a forward edge. Their longest path
has 27 edges; every leading coefficient is at most 3456. Since every
offset is positive, the actual core along each is less than $3456B$.
The verifier also reconstructs two ordinary positive CRT representatives
of each of the 318 certificates, with all intermediate canonical states
and original joining clocks checked literally. These 636 finite replays
are additional checks; the uniform guards supply the all-source assertion.

For $k\geq2$, the binomial expansion of $(1+3^ku)^3$ with $3\nmid u$
increases its difference-from-one valuation by exactly one. Therefore
$v_3(64^{3^j}-1)=j+2$, and 64 has order $3^{K-2}$ modulo $3^K$.
It generates every class one modulo nine. The map

$$N=2j+1\longmapsto B=2\cdot64^j\pmod{3^8}$$

is consequently a bijection between the 729 odd classes modulo 1458 and
the classes two modulo nine. The 317 certified residues define the exact
317 exponent classes in the statement. For odd $N\geq9$,
$3N-2\geq25$, so their binary guards hold at the actual power
$B=2^{3N-2}$.

The remaining certificate has $r=2,K=12,M=7$. Its lower-bound terminal
expression and leading peak are

$$\frac{524288B-517135}{531441},\qquad \frac{16384}3.$$

The final valuation is at least nine; full actual normalization may give
greater depth. The same order calculation makes its exponent class
$N=1\pmod{118098}$. The case $N=1$ fails the binary demand; all subsequent
positive members have $N\geq118099$ and satisfy it. This residue was not
among the precision-eight certificates.

For an inspectable example, the class $B=38\pmod{3^8}$ with $128\mid B$
has two forward edges followed by inverse ports
$(1,0),(0,3),(1,0),(0,1),(0,1),(0,2),(0,5)$, where each pair is
(port,valuation). Its output is

$$W=(256B-251)/729,\qquad m=32W-1,\qquad T^{18}m=T^7(4B-5).$$

At $n=682491$ it gives $m=1917343$, with core 59917 below the original
170623. Ordinary magnitude is not the order being paid.

**Scope and controls.** This excludes these classes only as possible
stable minima of a divergent H2 set. It does not prove convergence of
every class member, full shadow-family coverage, or L528. The signed and
quinary maps do not execute the supplied positive-three words: for example
the retained $m=41647$ has positive-three initial word 1111, but both native
controls have even second parity. Accidental native endpoint joins do not
transport the certificate or its guards. The dependency L8782 supplies the
mathematical bridge from the finite exact certificate checks to all guarded
ordinary sources; that bridge is author-recorded, not independently reviewed.
