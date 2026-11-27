---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/calibrations
title: Suprema, constrained images and formal H2 controls
desc: |
  Exact counterexamples to span, index and fixed-box shortcuts; modular formal H2 controls and two priced higher-delay witnesses.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Suprema, constrained images and formal H2 controls

***

These are exact scope controls for the paid-kernel construction. They do
not refute L528 or every supplier conditioned on one DIV+H2 integer orbit.
Use the positive shifted seed z=x+1>=2 and complete prefix rows
P_t=(a_t,E_t), P_t(z)=2^t z_t. For a nonzero evaluated row F, divide by
its full coordinate gcd g before forming Q=2^v2(F(z)/g)/norm1(F/g).

## Unrestricted span and its actual supremum

At anchor T of finite depth d=v2(z_T), the first C deposit is
(0,2^(T+d)). The first d+2 prefixes span

    K_T=Z P_T+Z(0,2^(T+d)),

and every subsequent prefix remains in it by the E/C update. Since
P_T(z)=2^T z_T is divisible by 2^(T+d), for M>=T+d exactly

    K_T intersect {F:2^M divides F(z)}
      =Z a_T(1,-z)+Z(0,2^M).

Write F=(m*a_T,k*2^M-m*a_T*z), k!=0. Its content and quality are

    g=gcd(m*a_T,k*2^M),
    precision=M+v2(k)-v2(g),
    Q=2^(M+v2(k))*odd(g)/(|m*a_T|+|k*2^M-m*a_T*z|)<=z.

Raw precision M does not constrain primitive precision after content
removal. Every primitive direction occurs after a scalar clearing. For
N>=M choose a positive odd p_N within two of 2^N/z and use
F_N=a_T*(p_N,2^N-z*p_N). The inside row is primitive, has precision N,
and Q tends to z. Thus the supremum at any fixed T,M is z. Equality
requires primitive row (+/-1,0) and z a power of two. For other seeds
there is no maximum. If primitive precision must exceed log2(z), the
supremum z is unattained even for a power-of-two seed.

For example z=2,T=0,M=8,m=256,k=2 gives F=(256,0), primitive row
(1,0), precision one and Q=2. At z=28,T=5,a_T=81,M=9,m=145,k=648,
F=(11745,2916) has g=81, primitive row (145,36), precision 12 and
Q=4096/181. Finite searches in m,k cannot replace this supremum calculation.
Conversely the inequality Q<=z is the intended integer consumer, not a
proof that an assumption-conditioned dynamical supplier is impossible.

## A constrained image is strictly smaller

For z=28,T=6,n=2,S=3, the two current-state rows are
(108,162,243,122) and (162,243,122,183). Three times the first minus
twice the second forces v_2=0. The remaining equation is
54v_0+81v_1+61v_3=0. Reducing modulo 27 gives v_3=-27c_1, and the
complete saturated kernel basis is therefore

    (-3,2,0,0), (-61,61,0,-27), rho=(8,4,2,1).

The shift-two image rows are (-34992,-13504), (-710775,-301820),
with index 962979840=2^11*5*94041. Their first coordinates divided by
2187 are -16,-325. Thus a zero leading coordinate forces
(c_0,c_1)=(-325t,16t), whose constant coordinate is -440320t.
The vector (0,2048) belongs to the unrestricted precision-11 prefix
module but not this image. Its relative odd index is 215.

The genuine class is c_1 odd, and its nonzero evaluation condition is
u=97c_0+1973c_1!=0. Its primitive precision is 11+v2(u). The complete
original price is

    8|3c_0+61c_1|+4|2c_0+61c_1|+27|c_1|.

Odd scalar clearing restores directions, not their prices. The direction
(1,2020) has the explicit odd lift of scalar 470205 at
(c_0,c_1)=(700910,-34507), priced 3761693. This representative is not
asserted minimal. Source constraints enter both the image and its price.

## Ordinary prefix content and finite ascent controls

The primitive quality of the ordinary prefix P_t is

    gcd(a_t,E_t)*2^(t+d_t)/(a_t+E_t),

because its gcd is odd. The factor cannot be omitted: at z=8,t=1 and 2
the primitive row is (1,0) with Q=8, while the raw qualities are 8/3
and 8/9. A failure of one prefix family would still not prove failure of
all mixed-prefix constructions.

A least hypothetical DIV+H2 integer source must have every later state
strictly larger; otherwise a smaller source would inherit DIV+H2, or a
repeated state would give a cycle. This reduction alone is not a contradiction.
For each m choose k with 2^k=-5 mod 9^m and sufficiently large, and put

    z=8^m*(2^k+5)/9^m-4>0.

Such k exist: induction gives v3(4^(3^j)-1)=j+1, so 2 has full order
2*3^(2m-1) modulo 3^(2m). The source follows (EEC)^m. At block j
its state is 9^j*8^(m-j)*(2^k+5)/9^m-4, of exact depth two for j<m.
The EEC map sends y+4 to 9(y+4)/8, hence every positive-time state
through those m blocks is larger than z. It reaches 2^k+1, then C^k
reaches 2 and the positive cycle. All depths are at most two, so the
block starts are globally pd. These are convergent finite shadows, not
counterexamples to a DIV-conditioned claim.

For the direct series F(u)=sum_j 3^j*u^(s_j) on an infinite-C tape,
put rho_sup=limsup(j/s_j), rho_inf=liminf(j/s_j). The circular radii
are R_infinity=3^(-rho_sup), R_3=3^(rho_inf), and one at other primes,
so their product is at most one. This fails a direct argument requiring
that product to exceed one. It excludes neither another generating function
nor analytic continuation or another rationality criterion. No external
rationality theorem is invoked, and the finite-C boundary is separate.

## Formal H2 does not force a bounded conductor

Even formal H2 with positive real multiplier drift does not force the
conductor to be one. For q=5^r let h=5^(r-1), E-run length 16h, short C-run
length 4h and long C-run length 24h. Use superblocks consisting of three or
four short E/C pairs followed by one long E/C pair; for example use three
plus the parity of the binary digit sum of the superblock index. This is an
aperiodic choice. Each superblock expands: in the three-short case its
multiplier is (3^64/2^100)^h>1. The bounded superblock lengths at fixed r also make the positive formal
real states tend to infinity under the prescribed affine branch maps.
Here formal depth is the number of E symbols remaining in the current
E run, and zero at a C symbol. It is not a valuation claim about a real
state or a claim of one infinite ordinary integer realization.

At the final E step preceding each long C run, the future depth is one now,
zero throughout the long C run, and at most 16h afterwards. The next E run
starts 24h+1 steps later and

    3(16h)-2(24h+1)=-2<=3.

These are cofinal depth-one pd times for the entire formal tape.

In Z/q take initial y=3/4, alpha=1, d=-1/4. The orders of 3/2 and 2
divide 2h and 4h respectively. Every prescribed complete run returns to
the same boundary phase, and at every position

    y_(t+1)-y_t+d alpha_(t+1)=0 mod q.

For each finite prefix its binary cylinder and the independent congruence
z=3/4 mod q have an ordinary positive integer intersection by CRT. On
each such finite realizer the full original-prefix identity is

    P_(t+1)(z+d)=2 P_t(z) mod q.

Every initial evaluated-root combination consequently has first shifted
image in (z+d)A+B=0 mod q. The first-shift image has rank two once a CC pair and a complete
E-to-C-to-E passage are included. Indeed, all CC-pivot residuals vanishing
over the rationals would force the C-to-E transition state to equal 3/4,
impossible for these positive integer states. Its odd index is divisible
by q. This holds at
every finite length under these CRT controls; it does not assert that
their varying realizers are one infinite ordinary integer. In particular
it does not refute an integer DIV+H2-conditioned estimate.

The q factor is not itself an obstruction to a useful primitive direction:
an odd scalar can clear it, and the scalar's original preimage must be paid.
The family shows why exact unit saturation or a V-only index bound cannot
be inferred from formal H2 alone. It leaves quantitative lifting and a
positive-integer exclusion open.


## Higher-delay witnesses keep both source-coordinate norms

Two explicit genuine two-row kernels on z=28,T=6 have nonzero anchor
coefficient. For S=6 take v=(-1,0,0,-1,0,1,1), with price 75. Its
shift-two output has full content 3 and primitive precision 17. In the
unshifted source x=27 its primitive row is (-5103,6709), so
Q_x=32768/2953. In shifted source z=28 the row is (-5103,11812) and
Q_z=131072/16915.

For S=7 take v=(1,2,-2,4,-3,-1,-6,5), with price 429. Its full
content is 3 and primitive precision 18. In x coordinates its primitive
row is (9477,6265), Q_x=131072/7871; in z coordinates it is
(9477,-3212), Q_z=262144/12689. The integral source shift preserves
content and evaluated precision but not the coefficient l1 norm.

Both complete earlier evaluated rows vanish, both outputs have odd leading
coordinate and nonzero evaluation, and both source-coordinate versions are
reconstructed from the original prefixes. These are feasible witnesses,
not optimum claims or a growing rate. They support testing a paid higher-delay compression with the boundary directions retained; an unbounded
same-source supplier remains open.
