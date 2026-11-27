---
name: theory/g1_tower/L11803_primitive_chain_full_content/_proof
desc: "Primitive center chains retain full common content, every rational height and the true fixed-dimensional norm."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11803_primitive_chain_full_content/_proof

***

This is a complete author argument. Assume a positive integer path
2^K_i m_(i+1)=3^D_i m_i+C_i, with positive integer clocks and positive
tolls, M=m_0, N_j=sum_(i<j)K_i and S_j=sum_(i<j)D_i. Set a=log2(3).
The final asymptotic consumer additionally assumes one fixed source M and
log2(m_j/M)<=(a-1)N_j+c with c fixed. No cofinal center supplier is assumed
in the finite algebra.

Take 0=p_0<...<p_B=j and rational centers q_b with m_(p_b)+q_b>0.
Write n_b=N_(p_b), s_b=S_(p_b), L=lcm den(q_b), and
A_b=L(m_(p_b)+q_b). Let

    Q_b=2^(n_b-n_(b-1)) A_b-3^(s_b-s_(b-1)) A_(b-1),
    y_0=3^S_j A_0,
    y_b=2^n_(b-1) 3^(S_j-s_b) Q_b  (1<=b<=B),
    y_(B+1)=-2^N_j A_B.

Then sum y_b=0. Equivalently, if

    R_b=sum_(p_(b-1)<=i<p_b) 2^(N_i-n_(b-1))
                       3^(s_b-S_(i+1)) C_i,

then Q_b=L(R_b+2^Delta_n q_b-3^Delta_s q_(b-1)). This is the
complete-word, bank-eliminated identity of the telescoping expansion.

Delete zero y_b, let r be the number of nonzero link residuals, and put

    g=gcd of the remaining y_b,  h=out(g),
    H=max |y_b/g|,
    Gamma=log2 H-sum log2 out(y_b/g),
    W=(M+1) product_(b=0..B) H(q_b) product_(Q_b!=0) out(Q_b),
    W_star=W/h^(r+1).

Here H(q)=max(|numerator(q)|,denominator(q)), and out removes 2 and 3.
The exponent is r+1, not B+1 when some link residuals vanish.

The exact primitive estimate is

    Gamma >= N_j-log2 A_0-sum log2 out(Q_b)+(r+1)log2 h
          >= N_j-log2 W_star.                         (P1)

To check every common factor: product out(y_b/g) equals
out(A_0)out(A_B) product out(Q_b)/h^(r+2). Also
log H>=N_j+log A_B-log g. The terms left over after the first line of
(P1) are

    v2(A_B)+v2(A_0)-v2(g)
       +a[v3(A_B)+v3(A_0)-v3(g)],

which are nonnegative, since v2(g)<=v2(A_0) and v3(g)<=v3(A_B).
Finally A_0<=(M+1) product H(q_b). The bound without the content credit is conservative;
retaining the full common-content credit makes its supplier weaker.
Every center height remains in W_star. This credit follows from primitive
division of the entire relation, not from cancelling an uncharged bank.

### The improved price also controls the true point height

This is essential: a gcd discount without a point-height bound would not
be a consumer. The new bound works for every B and every zero-link pattern.

The prime-to-six integer h divides every A_b. Starting from A_0 and using
each Q_b proves this, since 2 and 3 are invertible modulo h. Conversely,
the outside part of gcd(A_0,...,A_B) divides every y_b. Hence these outside
gcds agree. Moreover gcd(h,L)=1. For a prime dividing L, at least one center
has denominator with the full valuation in L; its cleared numerator, and
therefore the corresponding A_b, is not divisible by that prime.

Write q_b=u_b/w_b in lowest terms. Since h divides A_b and is coprime to
L/w_b, it divides w_b m_(p_b)+u_b. This number is positive and at most
(m_(p_b)+1)H(q_b). Consequently

    h<=(m_(p_b)+1)H(q_b)  for every b.

Each out(Q_b)/h is a positive integer for a nonzero residual. Thus

    W_star >= product_(b>=1) H(q_b),
    W_star >= (M+1)H(q_0)/(m_j+1),
    product_(b=0..B)H(q_b) <= (m_j+1)W_star^2/(M+1).  (P2)

For the unshifted positive path,
2^n_b 3^(S_j-s_b)m_(p_b)<=X_j. The corresponding centered positive
quantity Z_b=2^n_b 3^(S_j-s_b)A_b is at most
2 X_j product H(q_b). Every y_b is an endpoint or a difference of two
positive Z_b, so the same upper bound holds for |y_b|. Hence

    H <= 2 X_j product H(q_b)
      <= 2^(N_j+1)(m_j+1)^2 W_star^2,
    log2 H <= (2a-1)N_j+2log2 W_star+O_(M,c)(1).      (P3)

This bound does not assume that a large gcd leaves a small norm. It proves
the needed norm control from the minimal common denominator and all the
paid heights.

### Fixed-dimensional consumer

Assume that the nonzero relation has no vanishing proper subsum. For fixed
B, Evertse (1984), Theorem 2, equation (14), over Q with S=T={infinity,2,3} yields

    sum log2 out(y_b/g) >= (1-eps)log2 H-c_B(eps).   (P4)

To rederive this application, omit a nonmaximal coordinate and use the
remaining coordinates as the source's vector. Its sum is the negative
omitted coordinate, and no nonempty subsum vanishes. Its ordinary maximum
is H. At 2 and 3 its maximum local norm is one: if all retained coordinates
were divisible by a prime then their sum, the omitted coordinate, would be
too, contradicting primitivity. The left side of (14) becomes the product
of outside parts of ALL coordinates. Two remaining opposite coordinates
have primitive height one and are harmless separately. Maximize the
constant over the finitely many support sizes up to B+2.

Combining (P1)--(P4) gives

    N_j-log2 W_star
      <= eps[(2a-1)N_j+2log2 W_star]+O_(B,eps,M,c)(1). (P5)

Therefore a fixed-B nondegenerate selection with
W_star<=2^((1-delta)N_j) cofinally would contradict (P5), for example for
eps<delta/(2a+1). No growing-B bound on c_B is obtained.

The natural q_b=0, B=j chain is positive and nondegenerate. Its h divides
the fixed M, and its W_star retains a surplus at least rho N_j-O(1).
Its unbounded dimension is exactly the unpaid part of this consumer.

### What remains of the additive telescope

The log of the raw price decomposes additively when the global
denominator is smooth; for arbitrary denominators its extra outside
coupling factors must remain. It is not a uniform bound on that price.
The primitive improvement adds the global term (r+1)log2 h to the margin.
This term cannot be optimized independently at each link or charged as
though different denominators and contents were independent.

**External premise and verification.** The fixed-dimensional inequality uses
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's published Theorem 2]],
whose precise specialization is derived above. The source theorem is an
external input; this page does not reprove it. Its statement was read in the
held transcription. No independent verification or higher tier is claimed.
The elementary identities and height bounds are also exercised by the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/_index|finite exact evidence]].
