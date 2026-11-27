---
name: theory/g0_cycles/L1107_rotation_magnitude_certificate/_proof
title: "Rotation multiplicity and the limits of translation: proof"
desc: "Exact rotation transport, collision counting, and a five-residue counterexample to a broad magnitude-only prohibition."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Rotation multiplicity and the limits of translation: proof

***

Let w_0 be the first bit and let sigma rotate the word left by one place.
The rational point of sigma(w) is T applied to the point of w. Hence

    2 rho(sigma(w))=3^w_0 rho(w)+w_0 Delta.

Both 2 and 3 are units modulo Delta. Divisibility of rho by Delta is
therefore invariant under rotation. Each primitive rotation orbit has A
members, and a rotation-closed F is a disjoint union of such orbits.
It follows that A divides N_0.

All N_0^2 ordered pairs of zero residues contribute to E, so N_0^2<=E.
If E<A^2, then N_0<A. The multiplicity just proved forces N_0=0.
For `S(t)=sum_(w in F) exp(2 pi i t rho(w)/Delta)`, Parseval gives
`E=(1/Delta)sum_t |S(t)|^2`. Thus E is determined by the magnitudes.

For the orbit of 11010, the numerators are (23,37,58,29,46) and Delta=5.
Their residues are (3,2,3,4,1), giving E=2^2+1+1+1=7<25. Subtracting
3 from every residue gives (0,4,0,1,3), with identical Fourier magnitudes
but two zero residues. That translated multiset cannot be a full primitive
rotation family at this cell, because its zero count is not a multiple of
five. Translation preserves the magnitudes but not the required word class.

For contrast, the direct triangle-inequality certificate below one really
is unavailable to a nonempty residue family. If N=|F|, then E>=N and
`|S(t)|<=N`, whence

    sum_(t!=0)|S(t)| >= (Delta E-N^2)/N >= Delta-N,
    (N+sum_(t!=0)|S(t)|)/Delta >= 1.

This does not prohibit an upper bound below A. Nor does invariance of
magnitudes under translation prohibit a certificate that also uses
rotation structure. Scaling the odd offset from 1 to d replaces rho by
d rho; it is not the additive translation rho+c.

There is still no uniform supplier. For a single primitive rotation orbit,
E=A^2 means all its residues agree. The orbit has an even branch because
K<A; at that branch the displayed rotation identity gives 2r=r modulo
Delta, so their common residue r is zero. Consequently for a single orbit
the strict bound E<A^2 is equivalent to nonintegrality. Proving that bound
uniformly without using the desired exclusion is the missing mathematics.
