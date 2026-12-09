---
name: theory/g0_cycles/L1145_canonical_window_transfer/_proof
desc: "Canonical quarter-window runs are exact bounded integer parity cylinders, including their coupled adjacent-residue counts."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L1145_canonical_window_transfer/_proof

***

A binary word of length \(L\) prescribes one residue modulo
\(2^L\). Indeed its affine map is
\((3^{s_L}a+\rho_L)/2^L\); the congruence
\(3^{s_L}a+\rho_L=0\pmod {2^L}\) has one solution, and
successively reducing the affine prefix equations modulo two
recovers exactly the prescribed parities. This also proves the
usual parity bijection without a statistical assumption. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The canonical starting residue is that unique residue for \(w\).
If \(r_i<B\), then \(T(r_i)<2^{N-1}\). The next canonical
residue shares its first \(N-1\) parities with \(T(r_i)\).
When both residues are below \(B\), the shared congruence
modulo \(2^{N-1}\) makes them equal. Induction gives the actual
integer orbit for a run of small canonical residues and the
stated repeated boundary parities.

Conversely, those repeated parities ensure that the first
\(N\) parities at each of the first \(k\) actual states are
the corresponding rotation of \(w\). Each state is below \(B\)
and therefore equals that rotation's canonical residue. Uniqueness
follows already from the first \(N\) parities and \(B<2^N\).

For the longer word \(v\), each size constraint is

\[
a<\frac{2^jB-\rho_j}{3^{s_j}}.
\]

On integer starts the exclusive upper endpoint is its ceiling.
Intersecting these intervals gives \(0\le a<C_v\). The parity
condition is \(a=a_v\pmod {2^L}\). Since \(C_v\le B<2^L\),
its exact cardinality is the displayed indicator.

Summing over all indexed weight-\(K\) words gives the run count
\(A_k\). Restricting that sum to primitive words is legitimate;
without that restriction it is not generally \(N\) times a
necklace count. The error in replacing indicators by their
interval volumes is the explicit discrepancy

\[
E_k=\sum_w\left(1_{a_v<C_v}-\frac{C_v}{2^L}\right).
\]

This is an exact expression, not a bound. The cylinders have at
most one possible start, so local pairing of their two parity
extensions supplies no fair-half estimate inside the interval.
