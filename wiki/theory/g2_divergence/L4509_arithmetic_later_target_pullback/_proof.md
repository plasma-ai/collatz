---
name: theory/g2_divergence/L4509_arithmetic_later_target_pullback/_proof
title: "Arithmetic later-target pullback — argument"
desc: "Exact affine identities, ordinary integrality, literal output and original-source descent for two original arithmetic guards."
tags: []
sources: []
created: 2026-10-26T16:10:19Z
updated: 2026-10-26T16:10:19Z
---

# Arithmetic later-target pullback — argument

***

Use the conventions of the [statement](_index.md).

The first two input returns give

\[
 T^9(n)=\frac{2187n+2219}{512},\qquad
 B(T^9(n))=\frac{37179n-677}{16384}.
\]

The output word 1111101011110010 has length sixteen, weight eleven
and carry 235675. Therefore its affine endpoint at m is

\[
 \frac{3^{11}m+235675}{2^{16}}
 =\frac{37179n-677}{16384}.
\]

The second output word 1111110101011110010 has length nineteen, weight
thirteen and carry 2202515. At $m=(544n-1017)/729$ it gives

\[
 \frac{3^{13}m+2202515}{2^{19}}
 =\frac{37179n-677}{16384}.
\]

Both endpoints are integers: the respective original congruence makes m
integral, and the
specified lookahead makes B an integer combination of actual iterates.
The unique parity residue for the output word now forces all its literal
steps. Since the initial depth is five, n>=31, and
$(68n-109)/81>0$; also $68n-109<81n$, so m<n.
Likewise $544n-1017>0$ for n>=31 and $544n-1017<729n$.

Under the entire-tail assumption, L4500 makes the B orbit from $T^9(n)$
divergent with bounded depth and hence H2. The finite prefix from m to that
orbit preserves both properties. Minimality gives the final conclusion.

Each arithmetic guard is on the one original integer. It is not implied
by the parity prefix. The formula does not classify uncovered guards or
arbitrary H2 profiles. The signed cycle has no depth-five entrance, and
the ternary B operation fails positive contraction in the quinary control.
