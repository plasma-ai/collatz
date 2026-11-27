---
name: theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_proof
title: "Proof of the conditional power-density theorem"
desc: "Fourier-to-oscillation transfer, Gaussian renewal, uniform integer CRT counting, and power-error telescoping under (H)."
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-11-25T08:44:18Z
---

# Proof of the conditional power-density theorem

***

This proves the implication on [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|the L1150 card]], at author
standing. All definitions, including the reversed offset and the full-sum
oscillation norm, are in [[theory/models_computation/tao_power_rate/notation|the shared notation]]. The random
forward pair $(F_k,A_k)$ has the same distribution as $(X_k,A_k)$ by reversal
of the independent valuation word; this reversal is used whenever the proof
switches between Fourier and inverse-orbit formulas.

The proof uses no unproved arithmetic statement other than its explicit
hypothesis (H). Source context is
[[../library/tao_2019_almost_all_orbits/_index|Tao's first-passage framework]].
All asymptotic estimates below are uniform in the sets of passage points;
bounded parameter ranges are absorbed by the final constants.

## 1. Exponential Fourier decay implies twisted oscillation

**Proved conditional on (H).** Write lambda_0=log_2(3). For a small fixed eta>0,
set L_n=(lambda_0-4eta)n. For the independent geometric increments let E be

    |A_j-2j| <= eta n       for all 1<=j<=n.

Chernoff and a union bound give P(E^c)<=C n exp(-c eta^2 n). Let r be the first
index with A_r>L_n. On E it exists and, for large n,

    r < 0.8 n,
    L_n < l:=A_r <= lambda_0 n - 2eta n + 2.

Partition by r,l and require the prefix inequalities only through r. This
gives disjoint head events independent of the increments after r; their union
misses probability at most P(E^c). There are O(n^2) events.

For each head tuple its offset has denominator 2^l and positive numerator

    I = sum_{j=1}^r 3^(j-1) 2^(l-A_j)
      <= C 2^(l+eta n) sum_{j>=1} (3/4)^j < 3^n.

Distinct head tuples with fixed r and l have distinct such numerators. One direct
proof of offset injectivity is to recover the total denominator exponent from
the 2-adic valuation, subtract the last term 3^(r-1)2^(-l), and repeat for the
shorter tuple. Hence congruence modulo 3^n is also injective on this head set.
Every head atom has absolute weight 2^(-l), including the size twist. Its
collision sum is at most 2^(-l).

The tail is independent, has length n-r>=0.2n, and at every primitive Fourier
frequency contributes a coefficient bounded by C exp(-gamma(n-r)), by (H).
Plancherel followed by Cauchy--Schwarz therefore bounds the finest-scale L1
oscillation for each head event by

    C (3^n 2^(-l))^(1/2) exp(-gamma(n-r))
      <= C exp((2 eta log 2 - 0.2 gamma)n).

Choose eta small enough that 2 eta log 2 < 0.1 gamma. Summing the O(n^2)
head events and the exceptional probability gives, uniformly in tau,

    delta_n(tau) := Osc_{n-1,n}(lambda_(n,tau)) <= C exp(-c_* n),

where lambda_(n,tau)(r)=E[1_{X_n=r} exp(i tau A_n)]. The positive c_* may be
much smaller than gamma; no numerical optimization is claimed.

Projection from level n to level j sends this complex measure to

    g(tau)^(n-j) lambda_(j,tau),     g(tau)=E exp(i tau a), |g(tau)|<=1.

Telescoping the conditional averaging projections therefore yields

    Osc_{m,n}(lambda_(n,tau))
        <= sum_{j=m+1}^n delta_j(tau) <= C exp(-c_* m).       (TM)

The twist cannot be discarded silently: (H) is the joint-law input. In
particular, proving untwisted Fourier decay alone would leave another
obligation unless a replacement transfer is supplied.

## 2. Gaussian-smoothed scalar renewal

Set b=log 2, d=log 3, mu=2b-d>0 and Z=a b-d. Let S_k=Z_1+...+Z_k, S_0=0.
For a centered normal density gamma_h of variance h^2 define

    R_h(t)=sum_{k>=0} E gamma_h(t-S_k).

**Proved.** Given fixed positive H_1,H_2,kappa, uniformly for

    H_1 T <= h^2 <= H_2 T,       t>=kappa T,

one has R_h(t)=1/mu+O(exp(-cT)) as T tends to infinity.

The bilateral Laplace transform of Z is

    F(z)=E exp(-zZ)=3^z/(2^(1+z)-1).

It is analytic for Re z>-1, F(0)=F(1)=1, and strict convexity gives F(a)<1
for 0<a<1. Absolute convergence and Gaussian inversion give

    R_h(t) = (1/(2 pi i)) integral_{a-i infinity}^{a+i infinity}
             exp(zt+h^2 z^2/2)/(1-F(z)) dz.                 (R)

Near zero, 1-F(z)=mu z+O(z^2). Choose fixed small t_0,eta>0, with eta<t_0/2,
so the rectangle -eta<=Re z<=a_0, |Im z|<=t_0 has no zero other than zero.
This is only a local assertion.

For the high real frequencies there is an elementary uniform bound

    |1-F(a+it)| >= c exp(-C|t|),
    0<=a<=a_0,       |t|>=t_0.                            (D)

To see it, write

    1-Re F(a+it) = 1-F(a) + sum_{j>=1} 2^(-j) exp(-a Z_j)
                                          (1-cos(t Z_j)).

The first term is nonnegative; keep j=1,2. If both angles are close to
2pi integers, so are t log 2 and t log 3. For the nearest integers p,q this
would make |q log 3-p log 2| comparably small. For nonzero p,q of size O(|t|),
the integer inequality |3^q-2^p|>=1 bounds this linear form below by
exp(-C|t|). Bounded t is handled by compactness and irrationality of
log 3/log 2. Squaring the angle distances only changes C. This proves (D).

Let a decrease to zero in the portions of (R) with |t|>=t_0. By (D), their
absolute value is at most

    C integral_{|t|>=t_0} exp(-h^2 t^2/2+C|t|) dt
      <= C exp(-c h^2).

On the remaining finite segment, move the contour to Re z=-eta, crossing only
the residue 1/mu at zero. The new vertical segment is bounded by

    C exp(-eta t + eta^2 h^2/2).

The two horizontal segments cost O(exp(-c h^2)); there Re z<=0 after the
limit a down to zero and eta<t_0/2. Choose eta also below kappa/H_2. Both
errors are exp(-cT), proving the lemma. These bounds justify the limiting
integrals; a global contour shift is unnecessary.

**Why a global contour shift fails.** Real nonlattice behavior does not imply a global
zero-free strip. For t_q=2pi q/log 2,

    F(it_q+z)=exp(it_q log 3) F(z).

Choose q with the phase approaching 1. Since F'(0)=-mu is nonzero, the implicit
function theorem gives nonzero roots of F(it_q+z)=1 with z tending to zero.
Their real parts tend to zero. The proposed fixed global strip is therefore
false. Gaussian smoothing repairs precisely the high-frequency issue.
Some smoothing is necessary: the sharp-cutoff renewal function jumps by
amounts of order t^(-1/2), so its remainder is not o(t^(-1/2)); and, given a
windowed Landau-type criterion from the Lean development of the Riemann
hypothesis that the corpus has not accepted, the remainder exceeds
e^(-epsilon t) with each sign in every window [T,(1+delta)T] once T is large,
as [[research/models_computation/tao_power_rate/_index|the research sketch's
author-recorded section "Sharp cutoffs in the renewal step" derives]].

For an interval [L_-,L_+] of length W=O(T), set phi=1_[L_-,L_+]*gamma_h.
The proved lemma immediately gives

    U_phi(s):=sum_{k>=0} E phi(s+S_k)
            = W/mu+O(T exp(-cT))                         (SR)

whenever L_--s>=kappa T. This is the version used below.

## 3. Sources, finite first passage, and integer counting

Fix alpha=1.001, beta=(alpha-1)/10, and any fixed H>0. For L=log y let

    h_y^2=H L,
    phi_y=1_[(1+beta)L,(alpha-beta)L]*gamma_(h_y),
    w_y(u)=phi_y(u) 1_[L,alpha L](u),
    nu_y(N)=w_y(log N)/(Z_y N),          N positive odd,
    W_y=(alpha-1-2beta)L.

Then nu_y is supported on [y,y^alpha], 0<=phi_y<=1,

    sup |w_y-phi_y| <= C y^(-c),
    Z_y=(W_y/2)(1+O(y^(-c))),
    integral |hat(phi_y)(t)| dt <= C log(2+L).            (W)

The first bound is the Gaussian tail over the fixed margin beta L. The second
is the odd-integer integral test (its discretization error is O(1/y)); the
integral of the untruncated convolution is W_y. For the last bound use

    |hat(phi_y)(t)| <= min(W_y,2/|t|) exp(-h_y^2 t^2/2).

On the bulk [(1+2beta)L,(alpha-2beta)L], phi_y>=1/2 for all sufficiently large
y, so nu_y(N)>=c/(N log y) there.

The discarded Gaussian mass from a cutoff at distance L^0.95 with
h^2 proportional to L is of order exp(-Theta(L^0.9)), up to subexponential
factors. It is **not** O(y^(-c)) for any fixed c>0. Merely calling that cutoff
power-small was false. Fixed linear margins repair this without losing bulk
coverage.

For the rest put T=log x, y in {x^alpha,x^(alpha^2)}, and

    n0=floor(T/(10 log 2)),
    m=floor((alpha-1)T/100),
    delta=mu/4,
    I_x=[x exp((mu-delta)m), x exp((mu+delta)m)].

All arguments are for sufficiently large x; bounded x is absorbed into the
final constants. The small constant defining m leaves ample slack in every
inequality below.

### 3.1 Passage truncation and height concentration

The integral test for each odd class modulo q=2^(3n0), followed by summing the
class errors, gives

    ||nu_y mod q - uniform on odd classes||_1
       <= C q/(y log y) << q^(-1).

Tao's Proposition 1.9 applies with n'=3n0 and gives an exp(-c n0) comparison
between the first n0 valuations and Geom(2)^n0. The relevant cylinder argument is as follows. A positive word of total
valuation A fixes one odd class modulo 2^(A+1), with conditional Haar
probability 2^(-A) on odd integers. Words with A<=3n0-1 can therefore be
read from the stated modulus. The remaining geometric tail is exp(-c n0),
by Chernoff; the comparison of the starting residue laws controls the
remaining cylinder error. This proves the stated finite-depth comparison.

Since nu_y is supported below x^(alpha^3), the event A_(n0)>=1.9n0 implies

    Syr^(n0)(N) <= 3^n0 2^(-1.9n0) x^(alpha^3)+O(3^n0)<x.

Thus T_x(N)<=n0 except with probability x^(-c). Conversely, T_x(N)<2m forces
A_(2m)>=(alpha-1)T/log 2, which is a linear large deviation. Consequently

    P_nu_y(2m<=T_x(N)<=n0)=1-O(x^(-c)).                  (P)

For a passage time t in this range let M=Syr^(t-m)(N). Apply Chernoff to every
length-m and length-(m-1) valuation block in the first n0 steps. Outside
O(n0 exp(-c m)) probability, their size sums differ from their means by at
most delta m/2. The final value is <=x and the preceding value is >x, while
every offset has magnitude <=C3^n0=o(x). The two affine identities then give
M in I_x. Hence (P) remains true with this additional condition.

This use of geometric valuations is only at depth n0=O(log x), where the
integer starting law supplies the comparison. It is not a claim of fresh
independent bits after an orbit has consumed its input range.

### 3.2 Uniform CRT mass, including the excluded height tails

Let D_x={M positive odd:T_x(M)=m}. For 0<=k<=n0 define

    c_k(r)=3^k sum_{M in D_x, M=r mod 3^k} 1/M.

**Proved uniformly in r,k:**

    c_k(r)<=C,
    3^k sum_{M in D_x outside I_x, M=r mod 3^k} 1/M
         <= C exp(-c m)+C x^(-c).                       (CRT)

Proof. Split by the actual m-step valuation word u, with total A and last
entry u_m. Since all its first m-1 iterates exceed x,

    M>x,
    (x-F_(m-1)(u)) exp(S_(m-1)(u)) < M
              <= (x-F_m(u)) exp(S_m(u)).

The ratio of the upper and lower endpoints is at most C 2^(u_m). The
valuation word fixes a class modulo 2^(A+1). Together with M=r mod 3^k, CRT
fixes one class of spacing 2^(A+1)3^k.

If 2^A<=x^(1/2), this spacing is o(x), and the harmonic integral test bounds
the contribution to c_k by C u_m 2^(-A). Summing over words gives a constant,
since E a_m=2 under the geometric law.

If 2^A>x^(1/2), integrality of the last step supplies the extra lower bound
M>=c 3^(-m)2^A. Indeed 2^(u_m)<=3 Syr^(m-1)(M)+1, and the homogeneous part
of that iterate is comparable to the whole iterate because it exceeds x and
the offset is o(x). The integral test, retaining its first-point error, now
bounds this word's contribution by

    C(3^(k+m)+u_m)2^(-A).

Summing the first part of this bound over the large-A words costs at most

    C 3^(k+m) x^(-1/4) (sqrt(2)+1)^m = O(x^(-c)),

because k<=n0 and m/T=10^(-5). The term with u_m is power-small by
Cauchy--Schwarz and the same geometric tail. This proves the first bound.

For the second, an allowed interval contains M outside I_x only if

    S_m(u)>(mu+delta)m,
        or S_(m-1)(u)<(mu-delta)m+o(1).

For large m these are fixed linear deviations from the appropriate mean.
Thus E[u_m 1_bad]<=C exp(-c m), by Chernoff and Cauchy--Schwarz. The same
large-A tail handles the first-point errors. This proves (CRT).

This repairs the unsummed large-valuation case in the provisional argument;
one must retain the x^(-1/4) factor before summing (sqrt(2)+1)^m.

### 3.3 Exact decomposition and removal of premature dips

For E subset of the odd integers in [1,x], set

    E_b={M in D_x intersect I_x:Pass_x(M) in E}.

For m<=k<=n0-m and a positive valuation word a of length k, define

    N_(a,M)=2^|a| (M-F_k(a))/3^k.

Since M>x and F_k<=C3^n0=o(x), this is positive. It is an odd integer with
that valuation word exactly when F_k(a)=M mod 3^k. Every positive intermediate
ancestor is given by the corresponding suffix formula. Let Up mean that all
ancestors before M exceed x. Then, up to O(x^(-c)) from (P) and the height
exception, first passage is exactly the sum of nu_y(N_(a,M)) over M in E_b,
k in this finite range, the congruence, and Up. The time k=T_x(N)-m is unique.

Uniformly throughout the sum, putting z=log M+S_k(a),

    log N_(a,M)=z+O(3^n0/x),
    nu_y(N_(a,M))
       = Z_y^(-1) (3^k 2^(-|a|)/M)
           [phi_y(z)+O(x^(-c))].                        (I)

The error includes the fixed-margin cutoff from (W). The derivative bound
for phi_y and F_k/M=o(1) justify (I) as an absolute, not a relative, estimate.
Using (CRT) to sum it gives a total power error.

On I_x, a failure of Up implies that a suffix size walk has fallen below

    -(mu-delta)m+O(3^n0/x).

For the geometric size walk,

    E exp(-Z)=3 sum_{a>=1}4^(-a)=1.

Thus exp(-S_j) is a nonnegative martingale. The maximal inequality bounds the
probability of this suffix dip by C exp(-(mu-delta)m), uniformly in k.
For each a, (CRT) bounds the remaining M-sum by C, so the discarded mass is
at most a polynomial in T times exp(-c m), hence x^(-c'). Therefore

    P_nu_y(Pass_x in E)
      = Z_y^(-1) sum_{M in E_b} (1/M)
          sum_{k=m}^{n0-m} 3^k E[1_{F_k=M mod 3^k}
                                     phi_y(log M+S_k)] + O(x^(-c')).   (B)

If the full D_x is wanted during this finite calculation, the height-tail
bound in (CRT) costs another power error. No unlimited k-sum has been
introduced.

For an unlimited fine-level k-sum, neither F_k/M=o(1) nor the bound on the
CRT spacing relative to x remains available. These are the exact missing
inputs in an unlimited fine-level expression; the scalar renewal extension
below does not supply them.

## 4. Coarsen first, then use renewal

Assume (TM), already proved from (H). For a fixed k in (B), Fourier inversion
of phi_y separates its dependence on M and on A_k. Define the complex test
function on residues modulo 3^k by

    C_(k,t)(r)=3^k sum_{M in E_b, M=r mod 3^k} M^(-1+it).

Its absolute value is at most c_k(r)<=C. The other factor in the inversion
is exp(-it k log 3) lambda_(k,t log 2). Consequently (TM) and (W) show that
replacing fine congruence by coarse congruence, namely replacing

    3^k 1_{F_k=M mod 3^k}   by   3^m 1_{F_k=M mod 3^m},

changes each k-sum by at most C log(2+T) exp(-c_* m). After summing k and
dividing by Z_y this remains a power of x. This is a direct dual-norm
argument; it incurs no count of narrow logarithmic M-windows.

Now F_k mod 3^m depends only on the last m entries a-double-prime of the
forward valuation word. The remaining k-m entries are independent. Writing
S_m-double-prime for their suffix size and s=log M+S_m-double-prime, the
coarsened sum factors as

    3^m E[1_{F_m(a-double-prime)=M mod 3^m}
              sum_{r=0}^{n0-2m} E phi_y(s+S_r)].          (PR)

This identity is exact for the retained range. It is the necessary joint
size-residue identity, not an assertion that the size variable was originally
independent of its residue.

For all M in I_x and all suffix words,

    s >= T-m log(3/2).

For r>=n0-2m the positive drift and Chernoff bound imply

    E phi_y(s+S_r) <= C exp(-c r)+C exp(-c r^2/T).

To check the margin, the top of the source window is <=alpha^3 T, whereas
mu r/2 at r=n0-2m is over 0.02T and alpha^3-1<0.004. The Gaussian width
squared is O(T). Summing the tail therefore costs O(exp(-cT)), uniformly in
s in this range. This is the justified place to extend r to infinity.

Except with probability exp(-c m), the suffix also satisfies
S_m-double-prime<=2mu m. On that event

    s <= T+(3mu+delta)m <= log y - ((alpha-1)/2)T.

Apply (SR), obtaining W_y/mu+O(T exp(-cT)). For the exceptional suffixes,
the truncated sum is at most n0 and the just-bounded tail is negligible;
(CRT) sums their residue-weighted mass, so their total contribution after
normalization is O(exp(-c m)). Thus (B)--(PR) give

    P_nu_y(Pass_x in E)
      = (W_y/(mu Z_y)) sum_{M in E_b}
                    3^m P(F_m=M mod 3^m)/M + O(x^(-c)).

Use Z_y=W_y/2 times 1+O(y^(-c)), then use the height-tail part of (CRT) with
k=m to restore E-double-prime={M:T_x(M)=m,Pass_x(M) in E}. The conclusion is

    P_nu_y(Pass_x in E)=Q_x(E)+O(x^(-c)),
    Q_x(E)=(2/mu) sum_{M in E-double-prime}
                         3^m P(X_m=M mod 3^m)/M.          (Q)

All constants are uniform over E and over the two sources. The full mass of
Q_x is 1+O(x^(-c)), by taking E to be the whole passage range and using (P).
In particular Q_x is bounded. Formula (Q) proves the required power total
variation comparison. The no-hit estimate was already proved in (P).

## 5. Telescope and recover logarithmic density

Let E_K be the odd starts whose orbit reaches [1,K]. Let p(t) be the probability
that a source with law nu_(t^alpha) hits [1,t] and its passage point lies in
E_K. Orbit containment and the two-source comparison prove

    p(t^alpha)>=p(t)-C t^(-d)                            (T)

for some fixed d>0. If t<=K, its passage point is automatically in E_K, so
p(t)>=1-C t^(-d).

For an arbitrary source nu_z, if z<=K^(1/alpha), its support lies below K and
its bad probability is zero. Otherwise set t=z^(1/alpha)>K^(1/alpha^2).
If t<=K, use the preceding base bound directly. If t>K, choose J so

    b=t^(alpha^(-J))<=K<b^alpha,

then iterate (T). The sum of errors is at most C b^(-d), since the thresholds
are b,b^alpha,b^(alpha^2),... . Here b>K^(1/alpha). In both cases

    P_nu_z(Syr_min>K)<=C K^(-d/alpha^2).                 (L)

This supplies the boundary case that a verbatim invocation of the old
logarithmic-error telescoping proof would otherwise leave implicit.

On each bulk log interval [(1+2beta)log z,(alpha-2beta)log z], (W) and (L)
bound its bad harmonic mass by C K^(-d/alpha^2) log z. Such intervals cover
the logarithmic range [log K,log X] in a geometric sequence with ratio
(alpha-2beta)/(1+2beta)>1. The sum of their log z's is O(log X). All starts
below K have bad mass zero. This proves the conditional theorem with
theta=d/alpha^2. Only the existence of a positive theta is asserted.


## 6. Controls and integrality

For 3x-1 the joint random offset is -X_n with the same A_n. Thus (H) and (TM)
transport exactly under xi -> -xi. All size estimates above use positive
integers above x and offsets of magnitude o(x); changing the sign of those
offsets leaves the estimates valid. A power bound in K is consistent with
cycles of bounded minimum. It does not provide the verified-range premise
needed for a contradiction using a least nonconvergent start.

For 5x+1 the mean size increment is log(4/5)<0. The finite-time downward
passage and positive-drift renewal arguments therefore fail. Its fine-scale
TV analogue also cannot hold: a typical geometric word set has at most
exp((log 4+epsilon)n) elements, which occupies a vanishing fraction of 5^n
residues. At any fixed coarse level m the lifted coarse law assigns vanishing
mass to that set, while the true law assigns mass tending to one.

That entropy argument does **not**, by itself, refute every positive
exponential rate for the largest Fourier coefficient in the 5-adic analogue.
The head/tail implication here specifically uses log_2(3)<2 and would fail for 5.

Integrality enters in the valuation cylinders, the positive integer inverse
formula, the last-step lower bound in (CRT), and the integer harmonic sums.
The elementary high-frequency renewal bound uses |3^q-2^p|>=1. The new
two-triangle lemma uses integer linear forms and p-adic divisibility. The
random-offset estimates themselves constrain no particular positive orbit.
No assertion of fresh bits beyond the finite input range is supplied.
