---
name: theory/g1_tower/L12373_useful_root_quotient/_proof
desc: Integer actual-root relations divide exactly, and a derivative functional detects useful nonroot quotients.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12373_useful_root_quotient/_proof

***

On the root hyperplane, Q(w)=0 also forces R(w)=0. Since D is primitive,
Gauss's lemma makes componentwise division by D integral. It lowers grade
by one. Since D(0)=-A is nonzero, D is coprime to z, so division preserves
the full contact order N. Conversely every D-multiple of a lower-grade
contact lies in the displayed root kernel. This proves the integral
identity, including its full-lattice statement.

For a selected basis, an integer relation on e gives precisely such a
zero-evaluating combination. Both e and t are integers by their degree
bounds. Differentiate the polynomial identity

    C sum a_i Q_i + sum a_i R_i = D(C W_Q+W_R)

at w and multiply by B^(n-1). Since D'(w)=B, the result is the stated
derivative identity. It detects a useful divided class, including cases
where many other relations stay rooted after division.

If the selected lattice is the whole root lattice, every D W has an
integral expansion in its basis; the corresponding coefficients belong to
the kernel of e. This proves generation, without giving their size.
A proper selected sublattice can give only its own divided sublattice.

The complete l1 coefficient norm satisfies

    ||W|| <= sum_i |a_i| ||U_i||/(B-A).

Indeed ||(Bz-A)P||_1>=B||zP||_1-A||P||_1=(B-A)||P||_1,
and the triangle inequality applies to the numerator. Cancellation may
make the reduced quotient much smaller than this upper bound.

For a fixed grade and N>=n the next contact is the full convolution
ell_N(Q,R)=sum_(j=0)^n q_j c_(N-j). Thus K_(n,N+1)=ker ell_N inside
K_(n,N). Along a diagonal step the constant-Q map on K_(n+1,N+1) has
kernel z K_(n,N): q0=0 forces r0=c0 q0=0, allowing division by z.
Its quotient is the integer ideal of possible q0, without a height bound
for a representative. Multiplication by z does not change the completely
primitive original image: the cleared image is merely multiplied by A.

The mechanism complements
[[theory/g1_tower/L3332_confluent_contact_repair/_index|L3332's initial-pair confluent output]].
A many-input combination does not imply a cheap bound for every prescribed
pair, because packaging that combination as a new input has its own cost.
