---
name: theory/g0_cycles/L12282_preserved_affine_row_norm/_proof
desc: "The actual row fixes nonvanishing; distinct valuations give the ceiling and coprime local constraints give the complete affine lattice."
tags: []
sources: []
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T13:16:33Z
---

# theory/g0_cycles/L12282_preserved_affine_row_norm/_proof

Write r_i=[X^i]T and gamma=T(theta). By
[[theory/g0_cycles/L12281_closed_cofactor_scope/_index|the closing cofactor
identity]], r_(d-1)-mu*r_d=c*2^B_j. Its coefficients have denominators
prime to 2 and mu: label denominators divide D=2^A-mu^K. In fact the
labels are two-adic units, since their cyclic numerators and D are odd.

At coprime totals the field has degree K. For integers u,v satisfying
uA+vK=1, pi=theta^u*2^v satisfies pi^K=2 and theta=pi^A. This also
describes the unique place above 2, which is totally ramified. Distinct
monomials b_i*theta^i with rational b_i and 0<=i<K have distinct fractional
two-adic valuations. Thus, omitting zero coefficients,

    v_2 N(sum_i b_i*theta^i)=min_i (K*v_2(b_i)+i*A).              (1)

If P preserves p_(d-1)=mu*p_d, the coefficients of U=T-P satisfy

    [X^(d-1)]U-mu*[X^d]U=c*2^B_j != 0.                        (2)

Hence U is a nonzero polynomial of degree below K and U(theta) is
nonzero. If its norm valuation were greater than E_j=K*B_j+d*A,
(1) would force both coefficients in (2) to be divisible by 2^(B_j+1).
That contradicts odd c. This proves nonvanishing and the upper ceiling
for every integer P preserving the row.

For a required lower exponent e, put

    s_i=max(0,ceil((e-i*A)/K)).

By (1), the lower bound v_2 N(U)>=e is exactly the collection
p_i=r_i modulo 2^s_i. Assume 0<=e<=E_j. Then s_d<=B_j and
s_(d-1)>=s_d. Choose p_d to satisfy the stronger congruence
mu*p_d=r_(d-1) modulo 2^s_(d-1), and put p_(d-1)=mu*p_d.
Because of (2) for T, this implies p_d=r_d modulo 2^s_d.
All unpaired coefficient congruences are independent.

Parametrize the full integral row kernel as p=Vz. V has K-1 columns:
the paired column e_d+mu*e_(d-1), and each other coordinate column.
In these coordinates the two-adic conditions just described are one
affine class of a diagonal power-of-two lattice.

Let M be multiplication by gamma in the power basis. Gamma is nonzero
and M invertible; M has mu-adically integral entries. The weaker local
condition is

    M^(-1)*Vz in Z_mu^K.                                      (3)

The set of integer z satisfying (3) is a full-rank homogeneous lattice
of mu-power index. Indeed choose a>=0 with mu^a*M^(-1)*V integral
over Z_mu. Then mu^a*Z^(K-1) lies in this lattice, and (3) is a
finite system of congruences modulo mu^a. This also gives its exact
integer-kernel basis by clearing the mu-unit denominators and using
Hermite normal form. Since the two local indices are coprime, CRT
intersects this homogeneous lattice with every required two-adic affine
class. In particular an integer solution exists for each allowed e.
The intersection, with its particular solution and full kernel, is the
complete admissible class.

For such a solution write h=gamma^(-1)*P(theta) in Z_mu[theta].
Then N(U)=N(gamma)*N(1-h). The latter factor is mu-adically integral
because its multiplication matrix is integral over Z_mu. Nonvanishing
has already been proved by the row. This gives
v_mu N(U)>=v_mu N(gamma), completing the theorem.

## Charges and limitation

The paired column of V pays its multiplier mu in every real embedding.
A particular CRT solution can be chosen with each free coordinate of
absolute value at most mu^a*2^(s_i-1), and zero for a modulus-one
coordinate. The paired coordinate uses the stronger exponent s_(d-1).
This is an existence bound, not a useful uniform strict height estimate.
The norm polynomial is homogeneous of degree K in the labels and
subtracted coefficients together. A coarse coefficient l1 bound is

    [2^A*(sum_j 2^B_j+||P||_1)]^K,

obtained from the row sums of the multiplication matrix and the
determinant expansion. Literal clearing replaces (c,T,P) by
(q*c,q*T,q*P), and multiplies the norm by q^K. It changes the preserved
forcing in (2) by q as well; that cost is never removed.

The noncoprime hypothesis cannot simply be dropped. For w=(1,2,3,2),
the four distinct labels are (19,41,37,17)/25, but T(-4)=0 and its
rank-four algebra norm is zero. No uniform positive-source height,
valid-word descent, or noncoprime nonvanishing theorem is asserted.
