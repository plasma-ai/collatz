---
name: theory/g1_tower/L3710_depth_multiplier_criterion/_proof
title: Depth rationality and the integer source
desc: Filtered Hankel determinants give rationality; specialization gives periodic parity, and integer divisibility gives periodic states.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-31T21:28:12Z
---

# Depth rationality and the integer source

All circle and product-circle measures are probability measures. A
time-Hardy function has coefficients in the parameter L2 space and norm
the sum of their squared L2 norms. The proof is author-recorded and has
not received independent mathematical review.

## Integer-Hardy quotient lemma

The following form also allows finitely or countably many circle
parameters. Let f_t be integer Laurent polynomials, each in finitely many
parameters. Suppose time-Hardy h,g satisfy g=h f coefficientwise and
the logarithmic mean L of |h_0| is finite. Then f is rational over the
fraction field of the integer Laurent-polynomial ring.

With no parameters and integer coefficients this is Salem's theorem:
an integer power series that is the quotient of two square-summable
power series, the denominator having nonzero constant term, is rational
(R. Salem, "Power series with integral coefficients", Duke Math. J. 12
(1945), 153--172; R. Salem, "Algebraic Numbers and Fourier Analysis",
1963, ch. I). The closing recurrence paragraph below proves the needed
direction of Kronecker's Hankel-determinant criterion for rationality.
The form proved here allows integer Laurent-polynomial coefficients in
finitely or countably many circle parameters, uses as its integrality
floor the nonnegative logarithmic mean (log Mahler measure) of a nonzero
integer Laurent polynomial in place of |integer| >= 1, and needs only a
finite logarithmic mean of |h_0|.

For an N by N matrix put

    H_b=(b_(i+j)),  T_b=(b_(i-j) 1_(i>=j)),
    b_col=(b_0,...,b_(N-1))^T,  D_N=T_h H_f T_h^T.

Transposes here are algebraic, not adjoints. Finite convolution gives

    D_N = H_g T_h^T - H_h T_g^T + h_col g_col^T.             (1)

Indeed, let alpha_ij=sum_(k<=i) h_k g_(i+j-k). In the double
convolution h h f, the omitted tails with the first h index greater than
i and the second greater than j cannot occur together. Hence
`D_ij=alpha_ij+alpha_ji-(hg)_(i+j)`. Splitting the last convolution at
its h index i gives (1).

For any square-summable coefficient sequence b,

    A_N(b)=integral ||H_b||_F^2
          =sum_(r<2N-1) m_N(r)||b_r||_2^2,

where m_N(r) counts pairs i+j=r with i,j<N. Since m_N(r)<=N and
m_N(r)/N tends to zero at fixed r, dominated convergence gives
A_N(b)/N tending to zero. Also

    integral ||T_b||_F^2 <= N ||b||^2.

The nuclear-norm product inequality and Cauchy--Schwarz applied to (1)
therefore give

```text
delta_N=(1/N) integral ||D_N||_*
  <= ||h|| sqrt(A_N(g)/N) + ||g|| sqrt(A_N(h)/N)
       + ||h||||g||/N -> 0.                                (2)
```

These inequalities require no bounded multiplication operator for h.
The triangular factors give

    det D_N = h_0^(2N) P_N,  P_N=det H_f.

If an integer Laurent polynomial P is nonzero, its logarithmic Haar
mean is nonnegative. In one variable this follows by factoring into
roots: the mean is the logarithm of the absolute leading coefficient
plus the sum of log max(1,|root|). Clear Laurent powers by a monomial,
whose boundary modulus is one. In several variables apply this argument
successively, retaining the leading-coefficient polynomial at each step.
The positive logarithm is bounded, and the resulting finite lower mean
also proves integrability of the negative part. Each determinant uses
only finitely many variables, so this covers the countable product too.

If P_N is nonzero, arithmetic--geometric mean for singular values,
followed by Jensen, yields

    2L+(1/N) integral log|P_N| <= log(delta_N).

The left side is at least 2L, whereas (2) makes the right tend to minus
infinity. Thus every sufficiently large leading Hankel determinant
vanishes identically.

For completeness, this implies a recurrence over the coefficient field.
Let r be the largest positive size with nonzero leading determinant.
Solve `f_(i+r)=sum_(j<r) q_j f_(i+j)` for 0<=i<r, and let e_i denote
its residual for general i. If e_l is the first nonzero residual, then
l>=r. In the leading Hankel matrix of size l+1 replace each original
column C_j, j>=r, by

    C_j - sum_(k<r) q_k C_(j-r+k).

This simultaneous operation is unit triangular. Its upper-right block
is zero, its upper-left determinant is the size-r determinant, and its
lower-right block is zero before the antidiagonal and equal to e_l on
that antidiagonal. The determinant is nonzero, a contradiction. All
residuals vanish and the series is rational. If no positive leading
determinant is nonzero, the first nonzero coefficient f_l would itself
give a nonzero antidiagonal determinant of size l+1. This covers the zero
series and proves the lemma.

## Bounded energy or logarithmic mass gives a Hardy quotient

Suppose the complete energies in the statement are bounded on cofinal
cuts. Weak compactness of the two Hardy spaces gives a subsequence with
limits h,g. The time-zero coefficient of h is identically one. For each
fixed time index the product identity involves only finitely many h
coefficients and fixed bounded parameter polynomials, so it passes to
the weak limit as g=h Psi. The lemma applies with L=0.

The logarithmic-mass version has a different normalization. At each
parameter u write

    w_N=1+|Psi_N|^2,  m_N(u)=integral_s log w_N,
    b_N(s,u)=exp[-(1/2) integral_theta
                  (exp(i theta)+s)/(exp(i theta)-s) log w_N(theta,u)].

This explicit outer function has boundary modulus squared 1/w_N and
`(b_N)_0=exp(-m_N/2)`, between zero and one. Thus
`||b_N||^2+||b_N Psi_N||^2=1`. A bounded subsequential logarithmic mass
bounds the integrals of `-log (b_N)_0`. Taking weak limits again gives
g=h Psi. The zero coefficients remain in [0,1]. The functional
`v -> integral -log v`, extended by infinity outside its positive
domain, is weakly lower semicontinuous on L2. One direct justification
is `-log v=sup_(alpha>0)(1+log alpha-alpha v)`, followed by bounded
positive simple choices of alpha. Consequently h_0 has finite negative
logarithmic mean, and its positive logarithm is bounded. The lemma again
gives rationality. No spatial analyticity of b_N is asserted.

## Depth rationality gives periodic parity

Here d_t is nonnegative and d_t=0 exactly when x_t is even. If
Psi=A(s,u)/B(s,u), clear coefficient denominators to take A,B in Q[s,u].
If every coefficient of B is divisible by u^r, the identity A=B Psi
shows the same for A. Remove the maximal such power to obtain B(s,0)
nonzero. Specialization gives

    B(s,0) sum_t 1_(x_t even) s^t = A(s,0).

The binary power series on the left is rational. Cancel any initial
power of s in its rational equation. Its eventual fixed linear
recurrence determines the next bit from a finite tuple of preceding
bits. There are only finitely many such tuples, so the binary sequence,
and therefore the parity word, is eventually periodic.

Let a repeated word have length p and o odd steps. Its affine map is
`R(x)=(A x+B)/2^p`, where A=a^o is odd and B is an integer. At the
successive repetitions starting at time m put

    C_k=(2^p-A)x_(m+kp)-B.

Direct substitution gives `C_k=(A/2^p)^k C_0`. Every C_k is an
integer. Coprimality of A and 2 forces `2^(pk)` to divide C_0 for
every k, whence C_0=0. The state x_m is fixed by R. This is the
essential use of one actual integer orbit; unrelated finite realizers
do not supply these divisibilities for the same C_0.

## The converse and controls

A bounded deterministic positive integer orbit eventually repeats, with
some preperiod K and period p. Its depths are then periodic. Thus Psi
is rational. For every prefix, h=1-s^p has h_0=1 and complete energy
at most `2+2K+2p`, by charging the uncancelled initial and terminal
rows. The bound also covers short prefixes. Jensen gives

    integral log(1+|Psi_N|^2)
       <= log(||h||^2+||h Psi_N||^2),

because the logarithmic circle mean of |1-s^p| is zero. This proves
all the equivalences.

The argument retains a and c. Positive signed and quinary cycles have
their periodic multipliers. For (a,c)=(3,-1), x=1 makes the depth
argument zero; the actual state is already fixed and can be handled
directly. The theorem asserts no ternary-only analytic estimate.
