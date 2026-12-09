---
name: theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_proof
title: "A subfloor count through twice the parity horizon \u2014 proof"
desc: "An injection into all finite parity words bounds early polynomial climbers beyond the initial uniform horizon."
created: "2026-10-27T03:37:00Z"
updated: 2026-12-09T08:21:53Z
---

# A subfloor count through twice the parity horizon — proof

***

For every parity word of length \(t\), its ordinary integer realizations
form one residue modulo \(2^t\). Inductively, the two lifts of a length-\(t\)
residue have images differing by \(3^o\), which is odd, so they give the two
opposite next parities. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus distinct \(n<R=2^k\) have distinct length-\(t\)
words whenever \(t\ge k\).

For a word write \(a_i=1/2\) or \(3/2\),
\(P_{i,j}=\prod_{i\le h<j}a_h\), and
\(Q_t=\max_{0\le i\le j\le t}P_{i,j}\). The exact affine expansion gives

\[
T^j(n)=nP_{0,j}+\frac12\sum_{i<j,\ i\text{ odd input}}P_{i+1,j}
\le(R+t/2)Q_t.
\]

This includes the positive additive terms. Therefore an upper hit forces
\(Q_t\ge H/(R+t/2)\). Inject the source words into all \(2^t\) words.
On this larger finite counting family the bits are exactly independent, and
\(\mathbb E P_{i,j}^3=(7/4)^{j-i}\). The union bound and Markov's inequality
yield

\[
N_t(R,H)\le2^t\left(\frac{R+t/2}{H}\right)^3
 \sum_{\ell=0}^t(t-\ell+1)(7/4)^\ell.
\]

The sum is at most
\((7/4)^t\sum_{h\ge0}(h+1)(4/7)^h=(49/9)(7/4)^t\).
Substitute \(t=2k,H=R^2\). The exponent comparison is exactly
\(49^{32}<2^{181}\), proving \(\rho<21/32\).

For \(3x-1\), discard the negative affine corrections to obtain the same
upper envelope. For \(5x+1\), the cubic word factor is \(63/8\) instead of
\(7/4\); the analogous exponent at \(t=2k,H=R^2\) is
\(2\log_2(63/4)-3>1\), providing no sublinear bound. This contrast proves
no quinary divergence. Independence was used only to count all words in a
finite superset, never as a law for the actual later integer population.
