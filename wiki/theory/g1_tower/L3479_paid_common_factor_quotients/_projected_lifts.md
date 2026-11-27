---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_projected_lifts
desc: Exact projected metrics, integral-fiber obstructions and a selected-multiple lemma separate class prices from volume estimates.
tags: []
sources: []
created: 2026-10-28T10:21:22Z
updated: 2026-10-28T10:21:22Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_projected_lifts

***

All results here are author-derived. No cofinal supplier or L527 proof is
claimed. The fixed binary source and paid quotient lattices are those of
the [quotient proof](_proof.md). Its raw precision is E_t; write
L_t^*=L_t/C_t, E_t^*=E_t-c(t), and
I_t^*=ev(L_t^*), where ev(Q)=(Q(1),P(1)). Norms below are Euclidean norms of
the Q coefficient vector unless a full norm is explicitly named.

## Exact geometry and the normalization correction

Let B be a row basis of L_t^*, G=B B^T, V=ev(B), and N=V^T G^(-1)V.
When ev has rank two, N is positive definite. If H is an integral row basis
of I_t^*, the exact Gram matrix of the orthogonal projected lattice is

    G_projected = H N^(-1) H^T.

In particular its covolume is index(I_t^*)/sqrt(det N). Put

    N_Q^2=N_11,
    h_eff=N_12/N_11,
    tau^2=N_22-N_12^2/N_11.

Then the exact projected norm of an image (q,p) is

    q^2/N_Q^2 + (p-h_eff q)^2/tau^2.

The center is h_eff, not H_R(1). If alpha=H_R(1)-h_eff, replacing h_eff
by H_R requires controlling the shear alpha N_Q/tau. The finite tests
bound it with rational intervals, using a partial real sum and the bound
h_last/99 for its omitted tail. No numerical cancellation is used to
calculate N, tau, the projected minima, or the image determinant.

The exact recursion on content-removed lattices is

    ker ev on L_t^* = (C_(t+1)/C_t)(1-X)L_(t+1)^*.

The ratio is an integer. Its omission from a comparison between different
normalized levels changes the price by a quadratic exponent. Equivalently,
one may work with all raw L_t divided by the same C_s, when multiplication
by 1-X alone has Euclidean operator norm at most two.

At t=floor(n/2) the rank is one for even n and two for odd n. In the
even case the terminal projected layer is one-dimensional and tau is zero;
it cannot be treated by a rank-two formula.

For completeness, the evaluation functional has norm greater than 99/100
at each nonzero level. Here is a direct proof. In the binary source write
q0=2^36/3^29, z=2^19/3^18, U=8/9 and r_k=h_k/h_(k-1). The formula gives

    h_k^2/(h_(k-1)h_(k+1)) >= (U/q0)(1-U^8)^2 > 256  (k>=1),
    h_1/h_0 <= 9z(1-U^9) < 1/100,
    h_(k+1)/h_k <= z q0^k/(1-U^8) <= z < 1/100  (k>=1).

The first bound uses the worst binary perturbation U and bounds each
denominator factor 1-U^j by one. Put N=n+t, M=4n-t, M0=M-1 and
eta=sqrt(r_(M0)r_(M0+1))<1/100. For 0<=i,j<N define

    A_ij=h_(M0+i-j)/(h_(M0)eta^(i-j)),
    b_i=h_(M0+i+1)/(h_(M0)eta^(i+1)).

Multiplying the ratio bounds yields A_ii=1,
|A_ij|<=16^(-(i-j)^2) for i!=j, and |b_i|<=16^(-(i+1)^2).
Thus ||A-I||_infinity<=2/15, ||A^(-1)||_infinity<=15/13 and
||A^(-1)b||_infinity<=15/208<1/12. The vector supported on
0,...,N with Q_0=1 and (Q_j/eta^j)_(j=1..N)=-A^(-1)b satisfies
the contacts. Its unscaled equations are rational and invertible, so
Q is rational, despite the auxiliary square root. Since N<=2n-t,
this is an allowed support, and

    sum_(j>0)|Q_j| < eta/(12(1-eta)) < 1/1000,
    |Q(1)|/||Q||_2 >= |Q(1)|/||Q||_1 > 99/100.

Scaling Q into the integral lattice can be expensive; this proves only
the norm of the continuous evaluation functional.

## The corrected recursive lift bound and its obstruction

For a rank-r Euclidean lattice L and a saturated rank-(r-2) sublattice K,
orthogonal projection gives a rank-two lattice. A projected vector w has
a lift of length at most sqrt(||w||^2+rho(K)^2). Choose independent vectors
in K of length at most its last successive minimum. Their Gram-Schmidt
parallelepiped, and nearest-plane rounding in their generated sublattice,
give rho(K)<=sqrt(r-2) lambda_last(K)/2. This proves the lift lemma without
assuming those vectors form a basis of the whole K.

For the quotient recursion in one fixed normalization, multiplication by
1-X bounds lambda_last(K) by 2 T_(t+1). Thus the recursive upper bound therefore holds with its terminal last minimum explicitly included.
The terminal rank-one cost does not disappear.

At n=10,s=2, all rank-two projected layers t=2,3,4 are affordable. The
zero-tape terminal vector at t=5 has log2 Q norm 64168.719..., already
above its own precision 40214. In level-s units one adds
log2(C_5/C_2)=7295.774..., giving 71464.493.... The central-flip terminal
value becomes 78070.997.... The starting precisions are 40703 and 40709.
These refute an all-orders claim that this terminal seed is affordable.
They do not prove an eventual terminal asymptotic, nor do they refute
short independent evaluated pairs at s=2; those pairs are already held.

The complete requested small-order comparison is below. Prices are in
the common normalization raw L_t/C_s, where s=floor(n/5). Multiplication
by (1-X) between levels costs a further factor at most two per level in
the recursive upper bound. The listed projected norms are not projections
of these deeper lattices onto the starting evaluation image.

| n | tape | E_s^* | largest log2 mu_2 over rank-two layers | smallest 2E_s^*-log2 projected covolume | terminal log2 norm |
|---:|---|---:|---:|---:|---:|
| 4 | zero | 6584 | 5722.002 | 1729.637 | 10180.458 |
| 4 | central | 6584 | 5651.001 | 1866.503 | 10602.622 |
| 6 | zero | 14664 | 12495.869 | 4336.557 | 23061.239 |
| 6 | central | 14667 | 12286.283 | 4764.839 | 24523.901 |
| 8 | zero | 26164 | 23654.188 | 5021.757 | 44351.231 |
| 8 | central | 26167 | 23323.754 | 5686.699 | 47735.480 |
| 10 | zero | 40703 | 36106.948 | 9192.472 | 71464.494 |
| 10 | central | 40709 | 35531.371 | 10357.126 | 78070.997 |

The largest observed log2(mu_2/mu_1) is 5.641. No uniform balance
constant or asymptotic coefficient is inferred from these finite numbers.
In particular an upper bound on the actual image index remains missing;
coarea and its divisibility lower bound do not supply one.

Even with rank two, the inequality mu_2<=Delta/mu_1 needs a constant.
Gauss reduction gives mu_2<=2 Delta/(sqrt(3) mu_1). A hexagonal lattice
with minima one and covolume sqrt(3)/2 refutes the constant-one assertion.

## Why the proposed ordinary real irrationality measure cannot pay the directional bound

This failure is all-order and does not depend on the terminal issue.
Normalize at the starting level s and put E=E_s^*, d=2n-s+1. The retained
evaluation congruences imply

    index(I_s^*) >= 2^E 3^b(2n-1).

Indeed divide the raw bound 2^(c(s)+E_s)3^(g_s+f_s) by C_s^2 and use
g_s-f_s=b(2n-1). For R=2^(E-omega), and the projected lower-minimum
threshold Y=Delta_projected/R, one has exactly

    tau Y = index(I_s^*)/(N_Q R)
           >= 2^omega 3^b(2n-1)/sqrt(d).

The right side grows quadratically in its binary logarithm. A global real
bound |p-H_R q|>=C|q|^(1-kappa), with fixed C and kappa>=1, supplies at most
C as its worst-case lower bound on the box 1<=|q|<=N_Q Y. It cannot exclude
an error window of width tau Y tending to infinity. The kappa<1 alternative
is impossible even for an arbitrary real number: choose p nearest H_R q
for unbounded integer q, so the left side is at most 1/2 while the proposed
lower bound tends to infinity. For irrational H_R the usual elementary
pigeonhole argument gives the stronger necessary kappa>=2.

This refutes using a fixed global real measure alone to establish the projected balance criterion. It does not refute a restricted estimate using I_s^*;
such an estimate must supply its growing constant from the actual image
arithmetic. Nor does it refute real irrationality of H_R itself.

Positivity supplies real nonvanishing for supported errors. It supplies
no growing image-restricted lower bound.

## Fixed projected classes are genuinely expensive to lift

Before considering full image fibers, the one-column support enlargement
has a finite obstruction. At n=10,s=2, the last thirteen columns have a
rank-one saturated contact kernel, with full norm bit lengths 53366 on
zero and 56855 on the central-flip tape. The last fourteen columns have
rank two and independent evaluations. Their first Euclidean Q minima
have logarithms 44394.186... and 46141.389..., above E_s^*=40703 and
40709. Exact Gauss reduction certifies the squared-norm comparisons.
Evaluation is injective on each rank-two supported space, so these are
its actual coefficient minima, not smaller quotient minima. No nonzero
vector on either tested fourteen-column support is short at the common
precision. This does not exclude other supports, extra warranted
precision, full-content savings or a cofinal price at other orders.

Write K=ker ev on L_s^*. Let k_1,...,k_h be an integral basis of K, with
Gram matrix G_K, and let v lift a specified projected image. The kernel
coordinates of its orthogonal kernel component are

    theta = v K^T G_K^(-1), modulo Z^h.

All lifts have squared norm

    ||projection(v)||^2 + (theta+z) G_K (theta+z)^T, z in Z^h.

For each coordinate, Cauchy--Schwarz with the dual kernel vector gives

    ||any lift||^2 >= dist(theta_i,Z)^2/(G_K^(-1))_ii.

The helper `evidence/util/integral_phases.py` reconstructs the full kernels and image bases,
certifies the saturation of K by an exact unimodular basis identity, and
applies this rational inequality to both Gauss-reduced projected basis
vectors. At n=10,s=2 the lower logarithmic Q-norm bounds are:

| tape | first projected class | second projected class | precision |
|---|---:|---:|---:|
| zero | 41885.877... | 41883.816... | 40703 |
| central flip | 42789.605... | 42788.254... | 40709 |

Their projected logarithmic norms are only about 29970 and 29500. Every
lift of each named class is nevertheless too expensive, even in Q norm.
This is an actual-source obstruction, not an arbitrary-lattice analogy.

## Repair: lift nonzero multiples along two projected directions

The preceding obstruction concerns a fixed image class. It leaves freedom
to select a nonzero multiple of that image. The following elementary
lemma uses that freedom and keeps integrality.

Let w_1,w_2 be independent vectors of the projected lattice with
||w_i||<=mu. Let k_1,...,k_h be an integral basis of K, ||k_j||<=beta_j.
Choose positive integers A_j and set A=product A_j. If

    A mu <= R/2,             sum_j beta_j/A_j <= R/2,              (RAY)

then L contains two vectors of norm at most R whose projections are
independent nonzero integer multiples of w_1,w_2.

Proof. Choose an integral lift v_i of each w_i. In the kernel basis its
kernel component has coordinates theta_i. Partition [0,1)^h into A boxes,
using A_j subdivisions in coordinate j. Among the A+1 points
0,theta_i,...,A theta_i modulo Z^h, two are in one box. Their difference
gives an integer 1<=ell_i<=A and an integral kernel vector k such that
ell_i v_i-k has kernel-coordinate errors of absolute value below 1/A_j.
Its kernel norm is at most sum beta_j/A_j and its projected norm is at
most A mu. The triangle inequality proves the bound R. The nonzero
multipliers preserve the independence of w_1,w_2. QED.

This is a selected-multiple estimate, not uniform covering of a named
coset. The multipliers are essential: the named Gauss classes above are
counterexamples to dropping them.

A convenient exact dyadic form for h>=1 uses beta_j<=2^B_j,
mu<=2^m and R=2^r. If h=0 there is no kernel cost and the original
projected vectors themselves lift without any multiplier.
Let c=ceil(log2(2h)) and

    a_j=max(0,B_j-r+c),   A_j=2^a_j.

Then the second inequality in (RAY) holds, and the first is certified by

    m + sum_j max(0,B_j-r+c) <= r-1.                            (TAIL)

The max with zero cannot be dropped. A product-of-lengths argument that
keeps negative exponents would falsely allow fewer than one box in a
coordinate. This is the remaining distinction from a volume estimate.

There is a precise counterexample to that shortcut. In four-dimensional
Euclidean space take the integral lattice generated by

    (1,0,0,A^2), (0,1,0,0), (0,0,1,0), (0,0,0,A^4),

and project to the first two coordinates. The projected basis lengths
are one and the kernel basis lengths are 1,A^4. Every vector with first
coordinate nonzero has norm at least A^2: its fourth coordinate is
A^2(x+A^2 z), so either it has size at least A^2 or x is a nonzero
multiple of A^2. Two independent projections require such a vector.
The untruncated product would predict scale (1*A^4)^(1/3)=A^(4/3),
even allowing fixed dimensional constants, which is false for large A.
The correct positive-part condition gives scale A^2. This tests and
rejects the tempting product-only completion of the new lemma.

The full pair norm is at most (5/4)sqrt(d) times its Q Euclidean norm,
since P is a prefix of QH and 0<H_R(1)<1/4. At n=10,s=2,d=19, a factor
eight is sufficient. Exact inputs and checks give:

| tape | m | B_j | r | full-norm upper exponent | gain |
|---|---:|---|---:|---:|---:|
| zero | 29971 | 41887,41887,41887,41887,41889 | 39905 | 39908 | 795 |
| central flip | 29500 | 42791,42791,42791,42792,42791 | 40580 | 40583 | 126 |

The multiplier upper bounds are 2^9932 and 2^11076 respectively. The
existence proof does not enumerate that many multiples and claims no
efficient construction of these particular witnesses. The finite
inequalities themselves use exact rational arithmetic, including the
Euclidean length comparisons. Already retained explicit two-direction
vectors have better gains, 2219 and 1714; the new contribution is a
different proved implication from kernel lengths and projected lengths.

## The cofinal gap, after the repair

The live input is a cofinal version of (TAIL), uniformly in the binary
tape, with r<=E_s^*-omega_n-O(log n), omega_n tending to infinity. It
requires a bound on the positive part of the logarithmic kernel basis
lengths above the chosen threshold, together with an upper bound on mu.
It does not require all kernel basis vectors below that threshold, nor
affordable terminal lattices at every depth. Thus it is a real repair of
the failed covering step and passes its first actual-source tests.

The retained volume bounds control a sum of logarithmic sizes, not this
positive part. Small directions can mask expensive ones in their product.
Ordinary real irrationality measures cannot supply the missing estimate,
as proved above. An actual-source estimate on the upper part of the
kernel spectrum, or a direct phase argument replacing the worst-case
pigeonhole partition, is still unproved. No finite-to-cofinal inference is
made. Complete-plateau prices and arbitrary-H1 source selection remain
separate open links to L527.

For a basic obstruction to replacing (TAIL) by volume, consider the
integer lattice generated by (1,0,A), (0,1,0), (0,0,A^2), projected to its
first two coordinates. The projected lattice is the unit square and the
kernel is A^2 Z in the last coordinate. Every vector with first
coordinate nonzero has norm at least A: if that coordinate is not a
multiple of A, its last coordinate has absolute value at least A;
otherwise its first coordinate has absolute value at least A. Its
volume is A^2, whose cube root is only A^(2/3). Thus for any threshold
between A^(2/3) and A, positive full-volume margin and balanced projection
do not supply two independent evaluated directions. The ray lemma gives
the correct scale A in this example.

## Controls

The actual cycle sources checked by `evidence/util/short_lifts.py` are geometric. Their
contact ranks are one and every contact error vanishes. The two independent
evaluation-image hypothesis used here is absent. The 3x+1 and 5x+1 Taylor
series diverge at one; the 3x-1 real value is the rational dyadic bank.
The original product controls and Delta(s)=9(s-7)/4096 remain unchanged.

An explicit grouped digit-carry control also prevents a conclusion from
real positivity alone. Set z0=256/6561 and u_0=-3^10. Choose c_j as the
positive odd representative of u_j-256 modulo 512, adding 512 if that
representative is divisible by three, and put

    u_(j+1)=6561(u_j-c_j)/256.

Then 1<=c_j<=1023, c_j is odd and prime to three, and u_(j+1) is a
negative odd integer. The recurrence u_j=c_j+z0 u_(j+1) gives
sum_j c_j z0^j=-3^10 in the two-adic field, since z0^j u_j tends to
zero there. Group complete blocks N_k=4k^2 and put

    g_k=3^(-9)sum_(j=N_k)^(N_(k+1)-1)c_j z0^j,
    G(Y)=sum_k g_k Y^k, A=1023/(1-z0).

Both sums converge, G_2(1)=-3 and 0<G_R(1)<1/4. Direct endpoint
valuation and size bounds give

    v2(g_k)=32k^2, -v3(g_k)=32(k+1)^2+1,
    g_(k+1)/g_k <= A z0^(8k+4) < 1/100,
    g_k^2/(g_(k-1)g_(k+1)) >= z0^(-8)/A^2 > 256.

These bounds also imply real total nonnegativity of the coefficient
Toeplitz matrix. For completeness, for a finite truncation with positive
coefficients a_k and a_k^2/(a_(k-1)a_(k+1))>256, evaluate at
-sqrt(a_(k-1)/a_(k+1)). The kth term exceeds the sum of all others,
because that sum relative to it is at most
2 sum_(l>=1)16^(-l^2)<=2/15. The alternating signs, together with the
signs at zero and negative infinity, give distinct negative roots.
Factoring into 1+alpha X, alpha>0, and applying finite Cauchy--Binet
to the lower-bidiagonal Toeplitz matrices proves nonnegativity of every
minor. Each finite minor of G is a minor of some truncation. The strictly
convex dyadic clock makes the contact minors nonzero, hence positive.

This control has the real/dyadic gap, real log concavity, relevant strict
contact positivity and convex valuation clocks, yet its dyadic bank is
-3. Its clocks differ from the binary source, and it has no proved
original binary volume margin. The selected-multiple lemma applies, but
an affordable cofinal two-direction hypothesis must fail by the integer
consumer. No such price is assumed.

Every original-bank application uses the one original positive integer M
and its complete source. Binary tapes remain calibrations. Selected
multiples and kernel additions preserve the paid integral contact lattice
and its common precision, so the two-direction integer consumer applies
without a new bank or a free source shift.

## Stronger full-content consumer

The positive-part condition above is sufficient for small integral pairs.
It is not a necessary input for every primitive bank certificate. The
[whole-prefix saturation](_prefix_saturation.md) enlarges the integral
lattice, and the [source-warranted projective lift](_projective_escape.md)
pays all clearing through full bank content. The latter needs an affordable
actual-image unit class and bypasses the integral kernel-phase price.

Run the owning `evidence/main.py` for every finite comparison in this page.
The helpers reconstruct their sources; decimal logarithms are descriptive,
and every acceptance inequality uses exact integers or rationals.
