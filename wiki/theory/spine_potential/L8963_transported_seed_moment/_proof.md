---
name: theory/spine_potential/L8963_transported_seed_moment/_proof
desc: "Exact weighted parity products give the transported source a finite 59/200 moment and an explicit power-moment ceiling. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8963_transported_seed_moment/_proof

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2, A=(3/2)^s and kappa=log_2 A.
All extended identities are nonnegative sums.

The product estimate retains the exact original valuation atoms.

Fix gamma>=0, and for i=0,...,K-1 let 0<=p_i<=gamma. For the actual
first K parities of n, let c_i(n) be 1/2 or 3/2, and set

    F(n)=product_(i<K) c_i(n)^p_i,
    Phi=product_(i<K) phi_(p_i),
    R_gamma=2*3^gamma/(1+3^gamma),
    r_gamma=(2/3)*R_gamma^(log_2 3).

If r_gamma<1, then uniformly in K and in these exponents,

    Phi <= (1/2^K) sum_(n in B_K) a(n) F(n)
        <= C_gamma Phi,
    C_gamma=1+R_gamma*r_gamma/(1-r_gamma).                (CRT)

The lower bound follows from a>=1 and the exact first-K parity bijection.
Here is the upper bound with the rounding and the largest divisors included.
Use

    a(n)=1+sum_(j>=1) 2^(j-1) 1_(3^j divides n+1).

Write N=2^K, d=ceil(log_2(3^j)), t=max(K-d,0). If d<=K, the integers
n in B_K with 3^j dividing n+1 form an arithmetic progression with at most
2^(t+1) members and odd step 3^j. Each residue modulo 2^t consequently
appears at most twice. The first t parity words are a permutation of those
residues. Bound only the remaining d branch factors by their maxima:

    N^(-1) sum_(n in B_K,3^j|n+1) F(n)
      <= 2^(1-d) product_(i<t)phi_(p_i) product_(i>=t)(3/2)^p_i
      <= (2/3^j) R_gamma^d Phi
      <= (2 R_gamma/3^j) R_gamma^(j log_2 3) Phi.        (CRT-j)

The ratio (3/2)^p/phi_p=2*3^p/(1+3^p) is increasing in p.
If d=K+1, there is at most one progression member. Since 3^j<=2N,
its contribution is at most N^(-1) R_gamma^K Phi, which obeys the
same final bound. Divisors 3^j>2N have no members. Thus no large
valuation atom is omitted. Multiply (CRT-j) by 2^(j-1), sum the
geometric series, and add the unweighted Phi term. This proves (CRT).

This estimate also holds for every shorter first window by setting the
remaining p_i to zero. It allows variable deterministic exponents, but it
asserts nothing about parity bits beyond the original K-bit window.

The useful choice is

    beta=59/200, gamma=s+beta=109/200.

All needed strict inequalities have elementary rational certificates:

    3^109 * 50^200 < 91^200,
    3^gamma < 91/50,
    R_gamma < 182/141 < 1291/1000,
    3^41 < 2^65,
    (1291/1000)^65 < (3/2)^41.

Therefore log_2 3<65/41 and R_gamma^(log_2 3)<3/2, so r_gamma<1.
Numerically r_gamma is about 0.9990397931, and C_gamma about 1343.94;
these decimal values are diagnostics, not the proof of strictness.

The very large constant is harmless for finiteness. Optimizing it is not
the next research target.

## Exact transported seed and its improved moment

For m in B_K put h(m)=K and z(m)=T^K(m). Define

    nu(y)=sum_(m:z(m)=y) v(m) lambda_h(m)(m)^s.          (NU)

This is a transport of the same original source, not a replacement of its
price by v(y). All its future is still owed. Let N=2^K and m=N+r with
0<=r<N, and let o be the first-K odd count. The parity-lift identity is

    z(m)=3^o+T^K(r).

It gives the useful exact bounds

    N lambda_K(m) <= z(m) < 2N lambda_K(m).             (Z)

For the upper bound, extend the same integer shortcut formula to r-N<0.
It stays strictly negative. This integer has the same K parities as r,
so T^K(r-N)=T^K(r)-3^o<0. Also T^K(r)>=0. This proves
0<=T^K(r)<3^o. The negative extension is an elementary finite identity;
no assertion about negative orbit convergence is used.

By (CRT) with every p_i=gamma, (Z), and v(m)<=a(m)N^(-alpha),

    sum_(m in B_K) v(m) lambda_K(m)^s z(m)^beta
       <= 2^beta C_gamma [2^(beta-s) phi_(s+beta)]^K
       = 2^beta C_gamma B^K,
    B=(1+3^gamma)/2^(1+2s) < 1.                        (NM)

Indeed 1+3^gamma<141/50 and (141/50)^2<8, so B<1 exactly.
Numerically B is about 0.9969608481. Summing K>=0 proves

    ||nu||_beta=sum_y nu(y)y^beta
       <= 2^beta C_gamma/(1-B) < infinity.             (NM-total)

In particular nu is summable. This proof includes the ternary spikes,
the all-odd sources, and every positive original source without sampling
or a source cutoff.

At gamma=0 the product bound has C_0=3. Consequently, for theta<1/4,
the v-weighted theta moment on B_K is at most a constant times
2^((theta-1/4)K), and hence is summable. Since kappa<1/4 and
sum_(t<h(m))lambda_t(m)^s<m^kappa/(A-1), the early cost E below
is finite. Put F_s(y)=sum_(t>=0)lambda_t(y)^s and M=sum_m v(m)F_s(m).

For finite H, split each original orbit before h(m), including its endpoint
only in the later segment if h(m)<=H. Taking nonnegative limits yields

    M = E + sum_y nu(y)F_s(y),
    E=sum_m v(m)sum_(0<=t<h(m))lambda_t(m)^s < infinity. (NU-G)

No finite Green value is assumed in this identity. For m=1, h=0 and its
whole contribution simply enters nu(1); its cycle tail is not killed.

## Power-moment ceiling

For the SAME nu, (Z), v(m)>=(2N)^(-alpha), and the first-K parity bijection
give the lower bound

    sum_(m in B_K)v(m)lambda_K(m)^s z(m)^theta
       >= 2^(-alpha) [(1+3^(s+theta))/2^(1+2s)]^K.        (NM-lower)

Hence ||nu||_theta is infinite whenever

    theta >= theta_* = log_3(2^(1+2s)-1)-s
                       approximately 0.2992894161.

The equality case also diverges, since every source band has a fixed positive
lower contribution. As a convenient exact witness, theta=3/10 is already
excluded: 3^11*1000^20>1829^20 and (2829/1000)^2>8 certify its band ratio
is greater than one. Every nonnegative measure dominating nu inherits
this power-moment obstruction.

This is a ceiling for this specific transported measure and this power-norm
payment. It is not a barrier to its Green norm. Three worst-case size
windows cost the exponent 3kappa, about 0.43872, above this ceiling. Thus
simply sharpening the constant in (CRT) cannot pay a third window using
that same crude power bound. Correlation with subsequent actual parities,
an adaptive charge, or a further source transport with its price proved
would be needed.

For completeness the finite parity bijection used above follows by lifting
a residue modulo 2^i to its two residues modulo 2^(i+1). Its i-th
iterates differ by an odd number, so exactly one lift has each next
parity. Induction gives all first-K parity words exactly once.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
The analytic proof and rational exponent certificates are author evidence;
finite progression and endpoint checks do not establish an all-horizon norm.
