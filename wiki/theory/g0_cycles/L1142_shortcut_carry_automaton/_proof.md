---
name: theory/g0_cycles/L1142_shortcut_carry_automaton/_proof
desc: "A local carry recurrence reads the bits of a rational shortcut cycle and vanishes exactly at bounded nonnegative integer closure."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1142_shortcut_carry_automaton/_proof

***

Fix cyclic indices and write \(M=2^N\). The numerator rotation rule is

\[
2\rho_{i+1}=3^{w_i}\rho_i+w_iD.
\]

Thus \(Lx=w\). Since \(D\) is odd, the rational coordinates have
well-defined residues modulo every power of two. Let
\(a_i^{(h)}=[x_i]_{2^h}\) and \(y^{(h)}=(x-a^{(h)})/2^h\).
Then

\[
c^{(h)}=Ly^{(h)}=\frac{w-La^{(h)}}{2^h}.
\]

This is integral. Reduction modulo two gives
\(c_i^{(h)}=y_i^{(h)}\pmod2\). Consequently
\(\beta_i=[c_i^{(h)}]_2\) is bit \(h\) of \(x_i\), and
\(a^{(h+1)}=a^{(h)}+2^h\beta\). Substitution proves the recurrence.
At \(h=0\), the residue vector is zero and \(c^{(0)}=w\).

The even-site update is \(-\beta_{i+1}\) on inputs \(-1,0\).
At an odd site the first part of the update takes the values
\(1,0,2,1\) on \(-1,0,1,2\), before subtracting
\(\beta_{i+1}\). These finite sets are therefore invariant.

The homogeneous equation \(Lz=0\), followed once around the word,
gives \(2^Nz_0=3^Kz_0\). Thus \(L\) is invertible over the
rationals. It follows that \(c^{(h)}=0\) if and only if
\(x=a^{(h)}\), precisely the claimed bounded integer condition.
All coordinates are positive because \(D>0\) and \(K\ge1\).

At level \(N\), \(a_i^{(N)}=[-\rho_i3^{-K}]_M\), so the
defining formula for \(c^{(N)}\) is exactly the canonical carry.
If
\(R_w(v)=\sum_i2^i3^{\sum_{j>i}w_j}v_i\), telescoping gives
\(R_w(Lz)=Dz_0\), and hence

\[
2^hR_w(c^{(h)})=\rho_0-Da_0^{(h)}.
\]

The recurrence has only local dependence: for \(h<N\),
\(c_i^{(h)}\) is a function of \(w_i,\ldots,w_{i+h}\).
No estimate on its extinction time follows from these identities.
