---
name: theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_proof
desc: "Exact theta shifts give the mixed graph with its indispensable A correction."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_proof

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

For a polynomial P(v)=sum P_i v^i, use
T(P)(z)=sum P_i q^[-i(i+1)/2]z^i, A(P)=T(P)(1), and
B_s(P)=[T(P)(z)Theta(z_s z)]_(<=m_s)(1).
The common root product has source cutoffs m0*=m+D,m1*=m+D+1
and endpoint M=m+h; every actual window product is its multiple.

Use the common cutoffs m0*=m+D,m1*=m+D+1 and n0=h-D,n1=h-D-1.
For every integer -n1<=k<=n0 put

    F_k=1-beta q^k,
    c_k=q^[-k(k+1)/2] z0^k,
    U_k=sum_(j=0..k-1) q^[binom(j,2)-kj] z0^j, k>=0,
    U_k=-c_k sum_(j=0..-k-1) q^binom(j,2) z0^j, k<0.

All actual safe rows satisfy the congruence in O[1/(2a)]

    B1-c_k B0-U_k A ==0 modulo F_k.                 (MC)

Proof. Modulo F_k, z1=q^-k z0. The finite theta shift identity is
Theta(q^-k z)=U_k(z)+c_k(z)Theta(z), with the extra z^k factor on
the latter when used inside T(P)(z). At the common cutoff the polynomial
U contribution is its entire value at1. The remaining difference of
theta cutoffs is killed by the root strings of P. For k>=1 its missing
lower indices come from the translated source1 roots; k<=n0 ensures
the translated string reaches m0*. For k<=0 the source0 roots kill the
upper-index difference, and -k<=n1 ensures its endpoint is at most M.
All indices here are at least deg P where the coefficient/root formula
is used. The actual m and D satisfy these degree inequalities. Changing
an actual cutoff to the common cutoff is legitimate by the same roots.
The whole argument is Laurent-integral before specialization.

This graph includes the integral A lift. Dropping U_k A is false:
at a3,h6,k1,delta0, the quotient (B1-c_1 B0)/F_1 has away-2a
denominator7, while the quotient with A included has denominator1.
The same diagnostic holds at a3,h12 and a5,h6. Extending the stated
k interval by one at either end also fails in the tested cases.

The graph multipliers simplify strongly at the actual parameters.
The exact identities z0=t9 q11 and beta=t6/q imply

    c_k == beta^(2k-12) e_k modulo F_k,
    e_k=1 for k even,
    e_k=t3 q^[(k-1)/2] for k odd, e_k^2==1 modulo F_k.  (CHAR)

Indeed c_k/beta^(2k-12) is (beta q^k)^(12-k/2) for even k,
and e_k (beta q^k)^[(23-k)/2] for odd k. These are exact monomial
identities before taking residues. Both signs of k are allowed.

The residue U_k also has a representative of complete logarithmic
height O(|k|+log(|k|+2)): in each summand reduce the quadratic exponent
of q modulo |k|, using q^k=beta^-1. The remaining q, beta and z0
exponents are O(|k|), and there are O(|k|) terms. Clear their common
2a monomial denominator. For k<0 use the displayed inverse-shift
formula and the compressed c_k; k=0 has U_0=0. This is a LOCAL height
bound. Interpolating O(h) such residues may still cost exp(Theta(h^2)).

The resulting unresolved operation is: use the actual mixed graph
with its A term, both coordinate dividends and the full input metric,
and prove a small representative or dual-separation bound. The mixed
product is precisely the remaining factor of the common determinant:
away2a, J_* is a unit times Pi_0 Pi_1 product_(k=-n1..n0) F_k.
The base determinant supplies F_1; its two cross strings supply
k=-n1..0 and k=2..n0. No coprimality or omitted prime powers are assumed.
This is the place to attempt interpolation with the q-grid denominator
cost retained, rather than a scalar exponent that loses the directions.



The [product-interpolation proof](product_interpolation.md) retains all collision multiplicities. The [forced-boundary identity](moment_boundary.md) specifies where the homogeneous moment recurrence stops.
