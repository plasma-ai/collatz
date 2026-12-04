---
name: theory/models_computation/L9636_mixed_rising_block_residual/_proof
desc: "Exact derivation and scope of the claim."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9636_mixed_rising_block_residual/_proof

***

Put

\[
P=3^{17}=129140163,\quad Q=2^{27}=134217728,\quad
D_0=Q-P=5077565.
\]

Direct composition gives both slopes \(P/Q\), with constant numerators
\(b_U=1106233681\) and \(b_V=1405134527\). With weights one, every
energy coefficient is \(\alpha=(Q+P)/D_0\), and the fixed points are
\(p_U=b_U/D_0\), \(p_V=b_V/D_0\). The exact inequality is

\[
0<p_V-p_U=\frac{298900846}{D_0}
<\frac{526715782}{D_0}=2\alpha.
\]

Their open intervals therefore intersect. Any mixed concatenation has
nonconstant block fixed points, so [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633]] gives the asserted
boundary difference. Composition uses the one actual cyclic source and keeps
the full conductor \(Q^n-P^n\); it does not choose block coordinates
independently.

For \(UV\), the boundary difference is
\(-298900846/263357891\). This reduced display equals the literal numerator
difference divided by \(Q^2-P^2\); no reduction is used to select the vector.

To check the rising components, their source constants satisfy
\(P\cdot165+b_U=Q\cdot167\) and
\(P\cdot171+b_V=Q\cdot175\). The exact odd-step recurrences realize
the displayed exponent words. Each initial value is below the cylinder
modulus \(2^{28}\), hence is its least positive odd realizer. Their
realizer margins are \(-1\) and \(-2\), respectively. In particular,
an argument requiring both blocks individually to descend does not establish
this family theorem.
