---
name: theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_proof
desc: "Strictly convex projected reverse coefficients give exact nonzero primitive bank values and decade covariance. Proof and scope."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_proof

***

All statements have author standing, tier 0. The target remains the one tape
$d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. All other words and the full
L527 obligation remain open.

## Definitions

This construction targets only $d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$.
Use $F=\mathbb Q(t)$, $t^{20}=2$, $r=t^{26}/a$,
$z_0=t^{295}/a^{11}$, $z_1=t^{275}/a^{10}$, $b=(a/2)^{10}$,
and the six-coordinate projection $\pi$ of
[[theory/g1_tower/L3663_proportional_gap_rational_image/_index|the original-bank field representation]].

Write $m=10n+s$, $0\le s<10$, $Z=(a^{10}/2^{13})^n$,
$T=8^n$, $\sigma_s=(13s^2+282s)\bmod20$, and
$\gamma_m=2^{\lfloor(13m^2+282m)/20\rfloor}/a^{m(m+21)/2}$.
Define the formal series

$$F_s(Z)=\sum_{k\ge0}\frac{\eta}{a^{10}}
 \pi(t^{\sigma_s}r^{k(k+1)/2-sk}z_0^{-k})Z^k,$$

$$G_s(Z)=\sum_{k\ge0}\frac{\eta b}{a^{10}}(a/2)^s
 \pi(t^{\sigma_s}r^{k(k+1)/2-sk}z_1^{-k})Z^k.$$

The finite source $f_m=\pi(X_m)$ obeys the exact reversed identity

$$f_m/\gamma_m=F_{s,\le m}(Z)-TZG_{s,\le m}(Z)
                   +\eta/(2^{10}\gamma_m).$$

These are formal expansions at primes dividing $a$, not convergent
infinite sums there. No real or formal evaluation replaces the dyadic
bank $\rho$. Put $\Phi_s=F_s-TZG_s$ and substitute the actual
rational $T=8^n$ into its coefficients. Choose rational polynomials
$A,B$ of degrees at most $q,p$ satisfying

$$A\Phi_s-B=O(Z^{p+q+1}).$$


The last second-source term cancels $\eta/2^{10}$ exactly, so equivalently
$f_m=\gamma_m\sum_{k=0}^m\Phi_k Z^k$. Here $X_m$ is obtained by
truncating each theta series in the original representation through degree m
and retaining the additive b term.

The letter $Z$ denotes both the formal contact variable and its displayed
finite rational evaluation; no infinite reverse evaluation is used. Let
$Q=c[A(Z)x-C]$, $C=A(Z)f_m-\gamma_m B(Z)$, where $c$ clears all
rational denominators and divides the complete coefficient gcd.

## Scalar reverse coefficients and their convex dyadic clock

Retain odd a>=3, eta in {1,-1}, m=10n+s, 0<=s<10, and the F, G, Phi, Z, T,
gamma_m of the definitions above. Put

    alpha(j) = ceil((13j^2+282j-3)/20),
    D(j) = alpha(j)-alpha(j-1)
         = j+10+ceil(3(j+10)/10),
    sigma_s = (13s^2+282s) mod 20,
    nu_s(k) = ceil((sigma_s+13k^2-(282+26s)k-3)/20),
    E_s(k) = (-k^2+(21+2s)k)/2-10,
    mu_m = floor((13m^2+282m)/20).

These formulas are for integer indices. In particular alpha(0)=0, D(j)>0
for j>=0, and D(j+1)-D(j) is 1 or 2. Projection of the reverse monomial is
exactly 2^nu_s(k): its residue lies in E, and the projection weights 1 or 2
are exactly the indicated ceiling. The two theta contributions have the SAME
power a^E_s(k). Consequently, writing Phi_k=[Z^k]Phi_s(Z),

    Phi_0 = eta*a^E_s(0)*2^nu_s(0),
    Phi_k = eta*a^E_s(k)*2^nu_s(k)*(1-2^g_(m-k))  (1<=k<=m),       (P1)

where g_i=ceil(3(i+11)/10). This is a formula for the formal coefficients
after the actual T=8^n has been substituted, not an evaluation of the infinite
reverse series. To check the factor in (P1), before simplification its exponent
is 3n+k-11-s+nu_s(k-1)-nu_s(k). The exact identity

    mu_m+nu_s(k)-13nk = alpha(m-k)                              (P2)

and the formula for D reduce this exponent to g_(m-k).

Thus v2(Phi_k)=nu_s(k) throughout 0<=k<=m. The second differences of nu_s
are 1 or 2, since (P2) reverses alpha and adds a linear term. This strict
convexity is the additional source structure used below. It is not a generic
conclusion from the number of theta values, from a dimension count, or from
the field valuation of an unprojected remainder.

## Normality and exact nonzero bank values

Assume

    p>=q>=1,                 m>=p+q+2.                         (P3)

Let A(0)=1, deg A<=q, deg B<=p, and

    A Phi-B = O(Z^(p+q+1)).

The contact equations have matrix (Phi_(p+i-j)), 1<=i,j<=q. A strictly
convex Toeplitz cost has a unique minimizing permutation: match increasing
row indices to increasing column indices. Indeed, uncrossing an inverted
matching strictly decreases the sum of the costs. Thus this matrix has a
unique least-valued determinant term, of order q*nu_s(p), and is invertible
over Q. The determinant proof needs only m>=p+q. The stated buffer (P3) also
allows the adjacent numerator degree used in [[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_index|L3690]]. This proves normality in (P3); no singular constant-one solve is being
discarded. The singular shared-source construction on the reverse Padé page is a different
system and is not covered by this assertion.

Use all q+1 columns j=0,...,q to obtain the signed maximal cofactors. When
column j is omitted, the unique increasing matching uses index p+1 exactly
j times and index p exactly q-j times. Hence, with

    delta = nu_s(p+1)-nu_s(p),

every normalized denominator coefficient has the EXACT order

    v2(A_j)=j*delta,                 0<=j<=q.                    (P4)

For k<=p, the convolution defining B_k has unique least term A_0*Phi_k:
successive changes in the other terms cost delta minus an earlier slope of
nu_s, which is strictly positive. Therefore

    v2(B_k)=nu_s(k),                 0<=k<=p.                    (P5)

Put w=m-p. Evaluation at Z=(a^10/2^13)^n is a FINITE rational evaluation.
Equation (P2) implies delta-13n=-D(w)<0. In A(Z) the unique least term
is consequently the last one; in gamma_m B(Z) it is also the last one.
Thus

    v2(A(Z)) = -q D(w),
    v2(gamma_m B(Z)) = alpha(w).                                (P6)

The original finite field-source sum f_m is odd: f_m=eta/a^10 modulo 16.
For C=A(Z)f_m-gamma_m B(Z), (P6) gives v2(C)=-qD(w). Clear ALL rational
denominators in (A(Z),C) and divide the FULL coefficient gcd. If the resulting
primitive affine polynomial is Q=c(A(Z)x-C), then

    v2(c)=qD(w),

and both primitive coefficients are odd. This accounts for every two-power
in the scaling; an odd factor of c can change ordinary height but cannot
change the following exact value.

The representation in [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]] identifies the same original
dyadic bank as [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]]. Its finite truncation has the tail lower bound

    v2(rho-f_m)>=tau_m=alpha(m)+g_m.

This is the original-bank tail bound, since
alpha(m+1)-m-11=alpha(m)+g_m. As p>=q and the slopes D are strictly
increasing,

    tau_m-qD(w) > alpha(w).

The two terms in

    Q_raw(rho)=A(Z)(rho-f_m)+gamma_m B(Z)

have different valuations. The second is uniquely least. After the complete
primitive reduction, the exact, finite, nonzero ORIGINAL-bank value is

    v2(Q(rho)) = alpha(w)+qD(w) < infinity.                      (P7)

This proves nonvanishing for every member in (P3), not only a lower valuation
bound. In particular a separate integer-root guard is unnecessary for this
family: if the SAME positive integer M equals rho, then Q(M)=Q(rho) is
already nonzero. [[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_index|The fixed-integer inequality]] gives

    log2 max(1,M) >= alpha(w)+qD(w)-log2 ||Q||_1.                 (P8)

The right side is not proved unbounded. This is the exact remaining height
obligation. The proof neither calls the formal reverse series a convergent
a-adic value nor changes the finite realizer with m.

## Ten-step covariance

Let R=2^13/a^10 and C_s=a^55*2^-76*R^-s. For the first reverse source
coefficient c_k, including its constant eta/a^10 factor,

    c_(k+10)=C_s R^k c_k.

Since the second source is its (2/a)^k-scaled companion, the combined
coefficients satisfy

    Phi_(n+1,k+10)=C_s R^k Phi_(n,k),             k>=1.          (P9)

The restriction k>=1 matters: the second source starts at degree one.
Also Z_(n+1)=Z_n/R and

    gamma_(m+10) C_s Z_n^10 R^-10=gamma_m.

For p>=q, replacing (m,p) by (m+10,p+10) and A_j by R^j A_j transports
the entire homogeneous contact space. In the normal regime (P3) it transports
the unique constant-one denominator. Evaluation leaves A(Z) unchanged.
For C=A f_m-gamma B use f_m=gamma*sum_(k=0..m) Phi_k Z^k.
After subtracting B, the convolution has degrees p+1 through m+q.
Every contributing source index is at least p+1-q>=1. Translating
(m,p) by ten translates every such source index by ten, so (P9)
and the displayed gamma identity give exactly the same evaluated C.

Thus the two constructions give EXACTLY the same rational output pair,
and the same primitive Q, not just equal valuation bounds. This does not
identify different source-integral lattices for free: it is an identity of
the evaluated rational pairs followed by full primitive scaling. For p>=q
one can reduce to q<=p<=q+9 by subtracting decades while keeping m-p fixed.
Making p much larger than q in this range is therefore not an independent
asymptotic repair. Cases p<q have not been identified by this argument.

The separately shared F/G contact spaces have the analogous identity already
for p>=q-1, since their individual coefficient recurrences hold at k=0.
When their homogeneous kernel has dimension greater than one, this identifies
the spaces and does not assert equality for arbitrary kernel vectors chosen
by two unrelated algorithms.

`reverse_covariance.py` checks 500 first-source recurrence identities, 480
combined identities, six exact standard output shifts including sign and
multiplier-five controls, and three nonsingular shared-source output shifts.

The sign reversal eta=-1 preserves all valuations and norms. The multiplier-five
chart requires $2^d M=\eta\pmod3$. Constant-depth cycles have geometric
valuation clocks, so the strict convexity used here does not apply to them.
