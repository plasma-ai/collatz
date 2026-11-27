---
name: theory/g1_tower/L3731_complete_signed_return/_proof
desc: Full relative-phase factorization, summable Taylor and heat tails, and explicit outer ratios preserve every coefficient of a return.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3731_complete_signed_return/_proof

Use normalized Haar measure throughout. Write alpha=|F|, beta=|B|,
and p=alpha beta. Since A=1+alpha^2+beta^2>2p, D is the larger
positive root of z^2-Az+p^2. Substitution of W=1+alpha^2 gives
-beta^2, so D>=W. Its root equation gives

    D+p^2/D=A,
    1+|F+B|^2=D|1+r|^2,   r=B conjugate(F)/D.             (1)

Taking logarithmic integrals proves M_M-M_N=Q-S and Q>=0.
All old rows, the full block B and the last row at cut M remain in (1).

## A phase radius controlled by the shorter block

When p>0, the root |r| below one obeys

    |r|+1/|r|=(1+alpha^2+beta^2)/(alpha beta)
      >=2sqrt(1+alpha^2)/alpha.

This is AM--GM applied to beta+(1+alpha^2)/beta. Solving for the
smaller root and interchanging alpha,beta gives

    |r|<=min(alpha/(sqrt(1+alpha^2)+1),
             beta/(sqrt(1+beta^2)+1))
       <=rho_m<=m/(m+1),   m=min(N,M-N).                (2)

The zero-amplitude case has r=0. Thus the logarithm series converges
absolutely and uniformly and

    S=2 Re sum_(j>=1)integral(-r)^j/j,
    |S-S_J|<=2rho_m^(J+1)/((J+1)(1-rho_m)).             (3)

Since rho_m<=exp(-1/(m+1)) and (1-rho_m)^(-1)<=m+1,
the stated J_i makes (3) at most epsilon_i. A short block therefore
admits an error bound independent of the length of its old prefix.
Among amplitude bounds alone, (2) is sharp when the positive integer
lengths N and M-N are unequal: take the smaller amplitude m and the
other sqrt(1+m^2). For equal lengths m the sharper ceiling is
(1+2m^2-sqrt(1+4m^2))/(2m^2). No sharpness claim for a particular
orbit's phases is needed.

## Growing correction and complete normalization

For each cut let G_N(s,u) be the time outer factor of 1+|F_N|^2,
with G_N(0,u)>0. For completeness, it is obtained by exponentiating
one half of the constant Fourier term of log(1+|F_N|^2) and its
positive time Fourier part. Its boundary modulus squared is the weight,
it is zero-free, and time Jensen gives

    integral_u log G_N(0,u)=M_N/2.

Define H_i=exp(U_i/2)/G_(N_i). Then, including the multiplier norm,

    ||H_i||_2^2+||H_i F_(N_i)||_2^2=exp(U_i),
    integral_u log H_i(0,u)=(U_i-M_(N_i))/2.

The increment of U_i-M_(N_i) is S_i-S_(i,J_i)+epsilon_i,
which lies in [0,2epsilon_i] by (3). This proves both asserted bounds
and nonvanishing logarithmic normalization. Explicitly,

    H_(i+1)/H_i=exp((Q_i-S_(i,J_i)+epsilon_i)/2)
                   G_(N_i)/G_(N_(i+1)).                (4)

Finite time and spatial Fourier approximations exist at each cut in
both norms, but may be spatial Laurent polynomials. Equation (4) is
used for the direct mass supplier; it asserts no bidisk-origin optimizer.

## The entire Gaussian contrast

Introduce an independent circle phase w on B and define

    K(t)=integral exp(-t|F+B|^2)
          -integral average_w exp(-t|F+wB|^2).

By (1) with r replaced by wr, the phase mean of
log(1+|F+wB|^2) is log D. The elementary identity

    log(1+y)-log(1+x)
      =integral_0^infinity exp(-t)(exp(-tx)-exp(-ty))dt/t

therefore proves S=integral_0^infinity exp(-t)K(t)dt/t.
All quantities x,y are bounded by M^2; absolute integrability follows
at zero from the elementary Lipschitz bound, and at infinity from exp(-t).
The phase-randomized kernel can also be written

    integral exp(-t(|F|^2+|B|^2)) I_0(2t|B conjugate(F)|),

where I_0(z) is simply average_theta exp(z cos theta). No external
asymptotic theorem is required. The elementary complex Gaussian identity
exp(-t|v|^2)=pi^(-1)integral_C exp(-|z|^2)
exp(2i sqrt(t) Re(conjugate(z)v))d area(z) is an alternative
representation that keeps any coupled source expression for v intact.

The two heat kernels lie in [0,1]. Their constant and linear Taylor
coefficients agree, because the old and new time rows are disjoint:
both squared graph norms equal M. Using
|exp(-y)-1+y|<=y^2/2 for y>=0 gives

    |K(t)|<=min(1,M^4 t^2),
    |integral_0^delta exp(-t)K(t)dt/t|<=M^4 delta^2/2,
    |integral_R^infinity exp(-t)K(t)dt/t|<=exp(-R)/R.    (5)

For 0<epsilon<=1, delta=sqrt(epsilon)/M^2 and
R=max(1,log(2/epsilon)) pay the discarded ranges by epsilon.
Summable epsilon across cuts pays the entire cumulative truncation.
The middle integral remains signed.

To state its moment content exactly, put

    Delta_k=integral|F+B|^(2k)-integral average_w|F+wB|^(2k).

Expand (F+wB)^k by time, spatial exponent and the number of B rows.
Every coefficient is a nonnegative integer. Removing w combines color
classes before squaring, so Delta_k>=0. This does not fix the sign of
the alternating sums:

    K(t)=sum_(k>=1)(-1)^k Delta_k t^k/k!,
    S(lambda)=sum_(k>=1)(-1)^k Delta_k lambda^k/k,
                                            |lambda|M^2<1.       (6)

Here S(lambda) is the phase-randomized logarithmic mass minus the actual
mass with both graphs scaled by sqrt(lambda), for lambda>=0. The heat
series is entire; the logarithm series is used only in its stated disk.

## Periodic controls allow cumulative payment despite local losses

If x_(t+p)=x_t for t>=K, use h=1-s^p. For N>=K+p, its product
has p initial monomials, at most K initial differences of monomials,
and p terminal monomials. Hence

    ||h||_2^2+||hF_N||_2^2<=2+2K+2p.                  (7)

For x_0=10 under 3x+1, K=4,p=2, equality is 14. The first six
states are 10,5,8,4,2,1; each of the four initial differences is
between distinct monomials. Signed 3x-1 from 5 has period three,
and 5x+1 from 13 has period seven, giving energies eight and sixteen.
The multiplier's torus logarithmic mean is zero, so Jensen gives the
corresponding mass bounds. From N_0=1 at source 10, M_1=log 2 and
sum(Q_i-S_i)<=log 7 at cuts N_i>=6. With U_0=M_1 and total
epsilon at most one, (4) has complete energy at most 14 exp(2) there.
These are actual periodic controls, not periodicity assumptions on H1.
