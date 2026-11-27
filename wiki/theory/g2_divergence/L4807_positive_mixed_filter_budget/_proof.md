---
name: theory/g2_divergence/L4807_positive_mixed_filter_budget/_proof
title: "Positive mixed filters retain the full mass and window debt \u2014 proof"
desc: "A variational identity, a dyadic regularization budget and an exact Gram-matrix window formula retain the signed source correction, curvature and every scale boundary."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# Positive mixed filters retain the full mass and window debt — proof

This proves [[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

Fix a positive integer n, x_t=T^t(n), and F_N=sum_(t<N)s^t u^x_t.
A full pd time k satisfies d_(k+h)<=d_k+floor(2h/3) for all h>=0,
where d_t=v2(x_t+1). H2(V) requires cofinally many such k with d_k<=V.
Use P_N,W_N,C_N from L4805, with C_N=W_N-M_N. Its distinct exponents
A_(N,t) are the only lifted fact required below. The linear operator L
acts on every Laurent monomial u^x by the integer shortcut successor,
and [L,M_q]=L M_q-M_q L; it acts trivially on time coefficients.

## The positive cost and complete finite mass bound

For any finite original prefix, define

    R_N(lambda)=E(1+lambda|F_N|^2)^(-1),
    kappa_N(lambda)=1-R_N(lambda).

For any trigonometric polynomial q(s,u), retain the complete positive cost

    Lambda_(N,lambda)(q)=||1-q||_2^2+lambda||F_N q||_2^2.

Pointwise completion of the square gives the exact identity

    Lambda_(N,lambda)(q)
      =kappa_N(lambda)
       +E[(1+lambda|F_N|^2)
               |q-(1+lambda|F_N|^2)^(-1)|^2].              (P6)

Thus every such q supplies an upper bound for kappa, with its entire
nonnegative error identified. The polynomial need not be analytic. It is
a trial for a real torus integral, not an unauthorized replacement of the
analytic multiplier in L4404 or L4405.

This construction explicitly retains the source-phase lift. Because all
A_(N,t) are distinct, integration in v gives

    E_(s,u,v)|P_N q|^2=N||q||_2^2,
    Lambda_(N,lambda)(q)
       =||1-q||_2^2+lambda*N||q||_2^2-Gamma_(N,lambda)(q),
    Gamma_(N,lambda)(q)
       =lambda*(N||q||_2^2-||F_N q||_2^2).                 (P7)

Gamma is signed. The first line is an exact evaluation of the same
v-independent trial after the reference average, not a claim that this
trial minimizes the lifted resolvent problem. No equality between that
quadratic reference cost and W_N is asserted. The actual specialization
and its mixed correction remain in Gamma in full.

The energy ||F_N q||^2 contains both original parity energies and
2 Re integral[u O(s,u^2) conjugate(E(s,u^2)) |q|^2]. This mixed term is
not discarded or independently phase-averaged. The exact forcing also
remains available, including its commutator:

    (1-sL)(q F_N)
       =q(u^n-s^N u^x_N)-s[L,M_q]F_N.                      (P8)

This identity is valid on Laurent monomials as well. Neither the terminal
term nor the commutator is set to zero. In particular this is not the
minimum-energy reconstruction from the forced component rejected in
L4803; the complete original F_N is the input to every quadratic form.

For lambda_r=4^(-r), take any trials q_(N,r) and any finite J. Since kappa
is increasing in lambda, while kappa_N(lambda)<=N*lambda, (P6) gives

    M_N <= log(4)*sum_(r=0)^(J-1) Lambda_(N,lambda_r)(q_(N,r))
                 +N*4^(-J) =: U_(N,J).                    (P9)

This is a concrete finite inequality for the whole mass. Its last term
pays the omitted small-lambda interval, not just a terminal coefficient.
All comparisons are at the actual normalization M_N(1). No choice of a
vanishing normalization replaces it.

In terms of the signed source correction, (P9) gives

    C_N >= W_N-U_(N,J).

For a window A<B, if L_A is any certified lower bound for M_A, it gives

    [W_B-W_A]-[C_B-C_A] = M_B-M_A <= U_(B,J)-L_A.            (P10)

Thus both components of the full debt are paid before any telescope.
There is no substitution of log(N+1) for W_N and no unproved additive
asymptotic for W_N. No additive asymptotic for the lifted baseline is needed, but a uniform bound for U remains open.

Standing: (P6)-(P10) proved elementary identities/inequalities, for every
finite prefix. The only issue is whether useful trials can be built with
source-dependent uniform cost from exact forcing and all shallow pd
restrictions.

## The coherent trial family and full window identity

Fix the one original integer history and V. For each N,r put

    H_(N,r)=min(N-1,max(ceil(log_2(N+1)),2^r)).

For each 1<=h<=H_(N,r), retain (h,delta) if

    delta=x_(t+h)-x_t

occurs for at least two starts t<N-h that are full pd times of depth at
most V in this same history. Let S_(N,r) consist of (0,0), all these pairs
and their negatives. No finite-horizon pd labels are substituted. For fixed
r these finite sets increase with N: old starts, old differences and their
multiplicities persist, and H does not decrease. The tests do not change
the original seed when a set is enlarged.

Let

    a_N(h,delta)=#{(i,j):0<=i,j<N,
                             (j-i,x_j-x_i)=(h,delta)},
    G_(N,r)[alpha,beta]=1_(alpha=beta)
                         +lambda_r*a_N(alpha-beta).

This is the Gram matrix of the positive form in (P6), hence G>=I. All
entries are exact rational numbers. With e_0 the coordinate of (0,0),

    q_(N,r) has coefficient vector G_(N,r)^(-1)e_0,
    b_(N,r)=min_(supp q subset S_(N,r)) Lambda_(N,lambda_r)(q)
             =1-(G_(N,r)^(-1))_00.                         (P11)

This defines the trial, rather than postulating a corrector with an
unspecified sign or norm. Every coefficient of every trial can be checked
using the original graph's exact collision counts.

Here is the remaining proposed finite arithmetic inequality:

    b_(N_j,r) <= C(n,V)*2^(-r) for every r>=0
                along some unbounded original cuts N_j.    (P12) OPEN

A cap at one is automatic. If (P12) holds, (P9), or its monotone infinite
sum, gives

    sup_j M_(N_j) <= log(4)*sum_(r>=0) min(1,C(n,V)*2^(-r))
                    <infinity.

This is a sufficient source-dependent estimate. It is not proved from H2.
On the actual H2 class it has the same truth value as L528 relative to the
retained consumer: the periodic-control proof in L4808 supplies it for
every bounded history, while (P9) and the author-recorded L4405 consume it in the other direction.
It is not a strictly weaker keystone and receives no such label.

The inequality has a useful exact Schur-complement form. Partition G into
the zero-frequency entry 1+lambda*N, the off-diagonal vector lambda*v and
the remaining block D. Put

    S=1+lambda*N-lambda^2 v^T D^(-1) v.

Then b=1-1/S. For epsilon=C(n,V)*2^(-r)<1, the missing estimate is exactly

    lambda^2 v^T D^(-1) v
       >=lambda*N-epsilon/(1-epsilon).                    (P13) OPEN

The right side may be negative at harmless scales; no positivity is assumed
there. The hard scales require the original mixed correlations to cancel
almost all the diagonal energy. Pd prohibitions and exact forcing have not
yet supplied this lower bound for the full inverse block.

There is now an exact finite-window amortization, including the curvature.
Fix r and A<B, embed q_A by zeros into S_B, and write
H=F_B-F_A=sum_(A<=t<B)s^t u^x_t. Minimality of q_B in the larger space and
completion of a finite-dimensional square give

    b_B-b_A
      =lambda*(||H q_A||^2+2 Re E[F_A conjugate(H)|q_A|^2])
          -||q_A-q_B||_(G_B)^2.                            (P14)

The final square is nonnegative but is retained with its minus sign.
The tangent term separates into lambda*(B-A)||q_A||^2 and the remaining
original source cross term by (P7). Thus no reference growth, parity cross
term, window endpoint or nonlinear matching term is hidden.

At a fixed r the exact identity telescopes over consecutive shallow
windows because the supports are nested. A proof of (P12) could therefore
prove the signed sum of the right side of (P14) is at most
C(n,V)*2^(-r)-b_(N_0,r). Nonpositive individual increments are not required
and are false on the controls below. The small-lambda boundary in (P9)
must still be paid. If J changes between cuts, its newly included scale
rows cannot be suppressed. Also, U_N-M_N is a nonnegative error, not a
locally monotone error: an upper-bound telescope for U cannot silently be
identified with a telescope for M. Formula (P10) is the valid finite-window
comparison when using only a lower bound at the initial cut.

The shared evidence checks the displayed identity with exact rational minimizers
on full shallow windows of sources 1,16,27. The square is nonnegative;
individual increments can have either sign. The identity supplies no
uniform bound by itself. The proposed uniform estimate (P12), equivalently
(P13) at its nontrivial scales, is the open claim L4812.
