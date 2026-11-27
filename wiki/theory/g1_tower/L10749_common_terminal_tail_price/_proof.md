---
name: theory/g1_tower/L10749_common_terminal_tail_price/_proof
desc: "Complete author argument with exact source, content, parameter and scope conditions."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# theory/g1_tower/L10749_common_terminal_tail_price/_proof

***

Use [[theory/g1_tower/L10748_finite_tail_positive_guard/_index|the complete-tail pencil and its positive definiteness]], with the source definitions retained there.

Suppose J_k=J>a+2N-2 for all entries. Write

    Z_J(X)=27X+35+c h_J,
    C=(1/(h_J-h_(a+i+j)))_(0<=i,j<N),
    eta=1^T C^(-1) 1.

C is positive definite, so it is invertible and eta>0. The complete pencil
is Z_J(X) C-c 11^T. Multilinearity (or the adjugate identity) gives

    D_(N,a)(X)=det(C) Z_J(X)^(N-1)(Z_J(X)-c eta).       (T1)

This is an identity in the original X. There is no omitted boundary row.
Let L_J and R_(N,a,J) be the positive-leading primitive integral versions
of Z_J and Z_J-c eta, respectively. The constant pencil is positive
definite, so Z_J(0)-c eta>0. Both linear factors therefore have positive
coefficients. Gauss's lemma and (T1) give exactly

    P_(N,a)=L_J^(N-1) R_(N,a,J),
    ||P||_1=||L_J||_1^(N-1)||R||_1.                 (T2)

The second factor has fixed binary precision at a fixed starting index:

    v2(R_(N,a,J)(xi))=11+b_a.                        (T3)

Proof. Each h_J-h_k has exact valuation b_k. The sequence b_k is strictly
increasing and has second differences at least9. Normalize C by left and
right diagonal powers of two, using floor(b_(a+2i)/2) on one side and
ceiling on the other. The resulting matrix has odd diagonal entries and
all off-diagonal entries divisible by at least 2^4: strict quadratic
convexity gives at least(9/2)(i-j)^2 before the rounding loss of at most1/2.
Its inverse again has unit diagonal and off-diagonal entries divisible by
2^4. Undo the scalings. The (0,0) entry of C^(-1) has valuation b_a;
every other entry has strictly larger valuation. Thus v2(eta)=b_a.
At the same two-adic xi,

    Z_J(xi)=-c sum_(j>=J)f_j,
    v2(Z_J(xi))=11+b_J>11+b_a.

Subtracting c eta proves (T3) before primitive normalization. That
normalization removes no binary factor: the slope is27, and the constant
coefficient is a binary unit (35 plus two binary-integral even terms).
The clearing denominator and coefficient gcd are odd. This proves (T3)
for the fully primitive affine factor too.

The truncation factor also has an exact price. The last head deposit is
uniquely dominant at three, so, with alpha=log2(3),

    beta_J=8 binom(J,2)+22J+E_(J-1),
    L_J=3^beta_J Z_J,
    v2(L_J(xi))=11+b_J,
    ||L_J||_1=3^beta_J(62+c h_J),  62<62+c h_J<100.

There is no additional coefficient gcd, since the slope is a power of
three and the constant coefficient is a ternary unit. Therefore its gain
lambda_J is exactly

    lambda_J=(10-8alpha)binom(J,2)+(38-22alpha)J
             +E_J-alpha E_(J-1)+11-log2(62+c h_J).     (T4)

Uniformly over binary defects, lambda_J tends quadratically to negative
infinity because 10-8alpha<0. By (T2)-(T3), for N>=2 and fixed a,

    gain(P) <= ((N-1)/N)lambda_J+(11+b_a)/N.           (T5)

As J tends to infinity this tends to negative infinity, uniformly over
all allowed N>=2 at that fixed a. For N=1 the source precision is already
bounded by 11+b_a. Thus the entire common-terminal family, at a fixed
starting index, cannot be the cofinal supplier. A varying-start claim is
not included in this bound. This is an exact failure of this repair,
not of arbitrary positive weights or arbitrary H1 polynomials.

The mechanism explains the failure: almost all apparent contact consists
of repeated copies of one expensive negative rational truncation root;
the remaining affine factor has no new binary precision.
