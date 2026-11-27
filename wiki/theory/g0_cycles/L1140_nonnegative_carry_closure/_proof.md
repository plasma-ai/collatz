---
name: theory/g0_cycles/L1140_nonnegative_carry_closure/_proof
desc: "An elementary sign argument for canonical carries, including the numerator bound and half-modulus closure criterion."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# theory/g0_cycles/L1140_nonnegative_carry_closure/_proof

Write the positions of the ones as
\(0\le p_0<\cdots<p_{K-1}<N\), and put

\[
 \rho(w)=\sum_{j=0}^{K-1}3^{K-1-j}2^{p_j},\qquad
 M=2^N,\qquad d=M-3^K.
\]

Composing the prescribed affine branches gives
\(T_w(x)=(3^Kx+\rho(w))/M\). Thus the unique rational fixed
point is \(x_0=\rho(w)/d\). If \(\rho_i\) is the numerator at
rotation \(i\), the branch identities are

\[
 2\rho_{i+1}=3^{w_i}\rho_i+w_i d.
 \tag{1}
\]

The conductor is odd. The parity of \(\rho_i\) is \(w_i\),
so these branches are the actual shortcut branches on rationals with odd
denominator. Reduction of \(x_i=\rho_i/d\) modulo \(M\) gives

\[
 r_i=[-\rho_i3^{-K}]_M,\qquad 0\le r_i<M,\qquad
 r_i\equiv w_i\pmod2.
\]

Reducing (1) modulo \(M\) shows that

\[
 3^{w_i}r_i+w_i-2r_{i+1}=M q_i
 \tag{2}
\]

defines integers \(q_i\in\{-1,0,1,2\}\). Here and below indices
are cyclic. If \(w_i=0\), its left side is less than \(M\),
so \(q_i\le0\).

The positions obey \(p_j\le N-K+j\). Consequently every rotated
numerator satisfies

\[
 0<\rho_i\le 2^{N-K}(3^K-2^K)
       =M\bigl((3/2)^K-1\bigr)<M3^{K-1}.
 \tag{3}
\]

The last inequality for \(K=1\) is \(1/2<1\); for \(K\ge2\)
the ratio to \(3^{K-1}\) is \(3/2^K-3^{1-K}<1\).

Suppose all carries are nonnegative but one is positive. Rotate it to
index zero. It must be an odd branch, so \(q_0\ge1\) and \(w_0=1\).
Unrolling (2) gives

\[
 d r_0=\rho_0-MQ,\qquad
 Q=\sum_{j=0}^{N-1}q_j2^j3^{\sum_{t>j}w_t}
       \ge3^{K-1}.
 \tag{4}
\]

By (3) the right side is negative, whereas \(d>0\) and \(r_0\ge0\).
This contradiction proves that all carries vanish. Equation (2) is then
the actual integer shortcut recurrence. A zero state would force every
successive state to be zero, contradicting \(K\ge1\). The states are
therefore positive.

If every \(r_i<M/2\), the left side of (2) is greater than \(-M\).
Its being an integer multiple of \(M\) implies \(q_i\ge0\), so the
proved assertion applies. This proves the stated sufficient criterion.

## Exact limits and controls

The proof consumes the positive sign of \(d\), the unit forcing in
(1), and literal least nonnegative integer representatives. It constructs
an integer cycle from residues; it does not prove that such residues cannot
occur. An all-zero carry vector is the case left untouched by (4).

For the rational words \(11100\) and \(11010\), the carry vectors
are respectively \((1,0,1,0,-1)\) and \((1,-1,-1,1,0)\), as required
by nonintegrality. In the positive \(3x-1\) cycle through 17, the
conductor is \(-139\), the forcing changes sign, and all canonical
carries vanish. The \(5x+1\) cycle through 17 also has zero carries;
replacing the multiplier requires different numerator and height estimates.
Neither example is excluded by this closure lemma. A proposed exclusion
must supply an additional sign- and multiplier-specific argument.

Verification standing is author-recorded only. The
[[research/g0_cycles/integer_root_arithmetic/evidence/_index|shared evidence
contract]] specifies the finite checks and their limits.
