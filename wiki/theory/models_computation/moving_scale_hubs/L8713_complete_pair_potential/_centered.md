---
name: theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_centered
title: Centered births and root-corrected residue flux
desc: An exact signed decomposition retains future mergers, birth imbalance and the roots of each finite component.
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Centered births and root-corrected residue flux

At each birth level of [the complete pair construction](_index.md), put
\[
 u_j=2N_j-L_j,\quad C_A=\sum_{j\ge0}t^j\langle L_j,u_j\rangle,\quad
 Z_A=\sum_{j\ge0}t^j\|u_j\|_2^2,\quad M_A=Q_A-\frac{12}{7}E_A.
\]
The sums converge absolutely. Expanding \(N_j=(L_j+u_j)/2\) gives
\[
 D_{A,j}=\frac54\|L_j\|_2^2+
          \frac32\langle L_j,u_j\rangle+\frac14\|u_j\|_2^2.
\]
Since \(\sum_jt^j\|L_j\|_2^2=\mu(Q_A-E_A)\),
\[
 B_A-\mu E_A=3M_A-\frac9{35}E_A+\frac32 C_A+\frac14Z_A. \tag{1}
\]
The identity supplies no favorable sign for \(M_A\) or \(C_A\).

## Exact root correction

Put \(X=2A\) and \(S_f=\{1\le n<X:e_B(n)=f\}\), where \(f>0,B\ge X\).
Each odd positive integer below \(X\) has exactly one dyadic multiple in
\([A,2A)\). That multiple halves to the odd integer without crossing \(B\).
Thus \(N_f\) also counts the odd source integers in \(S_f\).

The set \(S_f\) is a union of complete first-exit atoms at cutoff \(X\).
Let \(r_f\) count their source roots \(n<X\) with \(T(n)\ge X\).
Every root is odd. The other odd source vertices correspond bijectively
under \(T\) to vertices of \(S_f\) having a positive odd inverse below
\(X\). Let \(R_f\) count these vertices. For the ternary maps they are
\(n\equiv2c\pmod3\); for \(5x+1\) they are \(n\equiv3\pmod5\).
The inverse \((2n-c)/q\) verifies positivity, oddness and the cutoff.
Therefore
\[
 N_f=R_f+r_f,\qquad u_f=\delta_f+3r_f,\qquad \delta_f=3R_f-|S_f|,
\]
and
\[
 \langle L,u\rangle=\langle L,\delta\rangle+3\langle L,r\rangle,\qquad
 \|u\|_2^2=\|\delta\|_2^2+6\langle\delta,r\rangle+9\|r\|_2^2. \tag{2}
\]
No root is an additional independent starting integer.

For the plus map at \(A=256,B=512,f=593\), the complete component has
\((L,N,|S|,R,r,\delta)=(51,35,86,34,1,16)\). Its residue covariance
is \(L\delta=816>0\). Complete future sums for the same \(A\) give
\[
 M_A=\frac{129625855}{145152}>0,\quad
 C_A=\frac{1044319}{192}>0,\quad Z_A=\frac{7256813}{972}>0.
\]
The separate nonpositive-sign repairs are false. Equations (1)-(2) remain
valid, but their joint uniform upper estimate is open. The
[[research/models_computation/moving_scale_hubs/evidence/_index|exact finite checker]]
reconstructs these integer components and rational sums.
