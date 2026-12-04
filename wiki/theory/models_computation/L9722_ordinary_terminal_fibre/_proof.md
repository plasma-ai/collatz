---
name: theory/models_computation/L9722_ordinary_terminal_fibre/_proof
title: "Proof of the ordinary terminal fibre"
desc: "One modular exponent progression makes the finite source ordinary while forcing the variable target production to be ten times a power of two."
tags: []
sources: []
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:39:07Z
---

# Proof of the ordinary terminal fibre

***

Let $T=2^\kappa$ and $m=13\cdot3^{23}=1223861324751$. Exact
modular exponentiation gives

$$
2^{78151589168}\equiv688588358467\pmod m,
\qquad 2^{125524238436}\equiv1\pmod m.
$$

Thus throughout the stated progression
$k=(5T-22000034)/3^{16}$ is integral,
$k\equiv5\pmod{13}$ and $k\equiv1249\pmod{2187}$.
The first residue makes $z\equiv10\pmod{13}$ and hence x integral.
The second makes the preceding normalized Q cut
$(2048z-1)/2187$ integral. It too is 10 modulo 13, so its original
cut is integral. All these affine functions of T have positive slope
and positive value already at $T=2^{32}$. In particular all actual
inputs are positive. Their dyadic residues give ordinary odd inputs.

The source satisfies $z=35963591262208+2^{46}k$. Substitution into
the ordinary original coordinates gives the native incoming Q and
outgoing AB. Exact prefix valuations may be checked without expanding T:
for every required production $uT+v$, the nonzero constant has the
required valuation and $v_2(u)+\kappa$ is larger. This criterion
checks every source exponent, including integrality of every divided
label. The linked evidence reconstructs the affine coefficients from
the literal words.

Apply the first fifteen target exponents in the statement to
$y=z/128+1$. Their sum is 38; the same constant-valuation criterion
proves all fifteen are native. The next unhalved production is

$$
2(3^{16}k+22000034)=10T.
$$

Its valuation is $\kappa+1$, giving the label 5. The last production
is 16, giving exponent 4 and endpoint 1. The total target even count
is consequently $38+(\kappa+1)+4=\kappa+43$.

Every source and target production used here is an explicit affine
function of T. The source maximum $M=(16x-4)/3$ occurs as the last
incoming-Q production. For every production in the following AB,
the difference from M has nonnegative slope and is nonnegative at
$T=2^{32}$. For each of the seventeen target productions the difference
has strictly positive slope and positive value there. Comparing them
also with the first target production shows that their maximum is
$3z/128+4$. These finite rational inequalities, including both last
target productions $10T$ and 16, are reconstructed by the evidence.
They hold for all larger T, hence for the whole exponent progression.

The relation to accumulated state debt is exact. After the source A
row, put $z'=(3^{17}z+2^{16})/2^{27}$. Its terminal target endpoint
has the affine representation

$$
1=2^{-23-\kappa}z'+\frac1{16}
       +\frac{7441}{2^{15+\kappa}}.
$$

This is not a restored-count state.

Finally write
$z=(5\cdot2^{46}/3^{16})T+z_c$ with
$z_c=-85223604420608/43046721$. At this root, the first forbidden
A/B source prefix ends at step 34 with even sum 53, and the first
forbidden P/Q prefix ends at step 35 with even sum 54.
Here $v_2(z-z_c)=46+\kappa$ exceeds both thresholds in
[[theory/models_computation/L9720_finite_source_escape_bound/_index|L9720's stability argument]].
Each actual source therefore shares these forbidden prefixes. The family
is excluded by the guard required of a recurring source, leaving such a
source-dependent terminal-recovery argument unrefuted.
