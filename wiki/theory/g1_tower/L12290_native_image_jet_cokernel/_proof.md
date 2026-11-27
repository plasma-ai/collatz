---
name: theory/g1_tower/L12290_native_image_jet_cokernel/_proof
desc: Exact quotient sequences at the same contact order give the native image, its rank and determinant, with a literal factor-75 counterexample to the single-congruence description.
tags: []
sources: []
created: 2026-10-29T12:15:00Z
updated: 2026-10-29T12:27:02Z
---

# theory/g1_tower/L12290_native_image_jet_cokernel/_proof

All lattices below are over the integers; ranks are over the rationals.
The statement is algebraic for an arbitrary integral formal series. An actual
positive integer is used only for the explicit literal counterexample and
its original-value character.

## The exact sequence

Use the notation of the [claim](_index.md). The evaluation map on the
unrestricted tuples is onto
\[
 B=\mathbb Z\times(3\mathbb Z)^4.
\]
Indeed the integer evaluation weights for the zeroth polynomial have gcd
one, and those for each other polynomial have gcd three. These five choices
are independent. A polynomial in \(\mathbb Z[z]\) vanishing at \(2/3\)
is divisible in \(\mathbb Z[z]\) by the primitive polynomial \(3z-2\).
The degree caps therefore give
\[
 \ker(E_n:U_n\longrightarrow B)=(3z-2)U_{n-1}.
\]
Multiplication by \(3z-2\) preserves order at zero over the rationals.
Consequently the zero-image kernel after contact is exactly
\[
 \ker(E_n|K_{n,N})=(3z-2)K_{n-1,N}.
\]
The second kernel uses the **same** contact order \(N\).

Taking the quotient of \(U_n\) first by \(\ker E_n\), or first by
\(\ker T_N\), gives
\[
 \frac{B}{E_n(K_{n,N})}
 \simeq
 \frac{U_n}{\ker E_n+\ker T_N}
 \simeq
 \frac{T_N(U_n)}{(3z-2)T_N(U_{n-1})}.                 \tag{1}
\]
This is the complete cokernel, not merely its quotient obtained from one
value character.

## Rank and determinant

Since \(\operatorname{rank}U_n-\operatorname{rank}U_{n-1}=5\), the kernel
identity gives
\[
 \operatorname{rank}E_n(K_{n,N})
 =5+\operatorname{rank}T_N(U_{n-1})
       -\operatorname{rank}T_N(U_n).                 \tag{2}
\]
If this rank is five, the nested rational jet spans are equal. Their
common span contains 1 and is invariant under multiplication by \(z\):
\(zU_{n-1}\subseteq U_n\). It thus contains every jet
\(1,z,\ldots,z^{N-1}\). Conversely full lower-cap jet rank makes both
jet ranks \(N\), and (2) gives rank five.

In this full-rank case multiplication by \(3z-2\) on \(N\) jets is
triangular with determinant \((-2)^N\). Therefore (1) has order
\[
 [T_N(U_n):(3z-2)T_N(U_{n-1})]
 =2^N\frac{b_{n-1,N}}{b_{n,N}}.
\]
Multiplying by \([\mathbb Z^5:B]=3^4\) proves
\[
 \det E_n(K_{n,N})=3^4 2^N\frac{b_{n-1,N}}{b_{n,N}}. \tag{3}
\]
Equations (1)--(3) control a group and its rank and index. They do not
control the shape of a quotient norm or the coefficient size of integral
representatives.

## A literal positive integer counterexample

For the shortcut map, an odd step sends \(x\) to \((3x+1)/2\) and
an even step sends it to \(x/2\). Number the odd steps by \(\ell\).
Each even step contributes \(2^e z^\ell\), where \(e\) is the number
of preceding even steps. This defines the literal series of the one orbit.

Starting at \(x_0=109630790\), put \(C=x_0+1=109630791\).
The literal series through degree 19 is
\[
 F=1+30z^2+32z^{10}+O(z^{20}).
\]
At \(n=8,N=14\), the full original image has the row Hermite basis
\[
 \begin{pmatrix}
 3&0&0&0&20969757\\
 0&3&0&0&42518517\\
 0&0&3&0&23704077\\
 0&0&0&3&35835237\\
 0&0&0&0&58982400
 \end{pmatrix}.                                    \tag{4}
\]
Its determinant is \(4777574400\). The gcd of the original values
\(J(C)=\sum_{j=0}^4(-1)^j v_j C^j\) on the complete image is
\[
 D=786432=48\cdot2^{14}.
\]
Since the value map on \(B\) is onto \(\mathbb Z\) through its zeroth
coordinate, the lattice cut out in \(B\) by this one congruence has
absolute index \(3^4D=63700992\). The relative index of (4) is thus
exactly 75. The adjacent full jet indices are
\[
 b_{8,14}=110592000,\qquad b_{7,14}=398131200000,
\]
consistent with (3). Their ratio is 3600, while \(D/2^{14}=48\).

The [executable evidence](evidence/_index.md) checks the original orbit,
all coefficients, the full saturated integer kernel, the complete image
and the same-order zero-image kernel. It recomputes (4), rather than
assuming that the displayed five vectors generate the whole image.

This is a finite positive-source counterexample to an all-order image
identity. It gives no divergent orbit and does not refute an eventual
selected-class estimate on a fixed source satisfying H1. The algebraic
identity itself also holds for multiplier and sign controls; it does not
by itself distinguish the positive three-map problem.
