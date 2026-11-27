---
name: theory/g1_tower/L11118_quartic_complete_prices/_proof
desc: Exact circuit, coercive full-gradient bounds and a complete one-circle factorization prove the restricted return-price increase.
tags: []
sources: []
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:30:58Z
---

# theory/g1_tower/L11118_quartic_complete_prices/_proof

***

All Haar measures are probability measures on the time circle and
the compact dual of positive rational multiplication. Frequencies are
(t,q), representing s^t chi(q); the Hardy condition is t>=0. Write
E_N(h)=||h||_2^2+||h Z_N||_2^2 and M_lambda(P)=integral log(1+lambda|P|^2).
Here x_t=T^t(871), Z_N=sum_(t<N)s^t chi(x_t+1), w=s chi(3/2),
and R_N=(1-w)Z_N. Every prefix belongs to the one original integer 871.
The complete block identity used here is supplied by L3752.

## Actual circuit and signed credit

Fix n=871 and write eta_t=s^t chi(x_t+1) at head times. The required values
are

    t:       4     18     38    45   46   54   76
    x_t+1: 1472  47750   300   191   96   92  320.

The exact relation is

    eta_18 eta_46^2 eta_54 = w eta_4 eta_38 eta_45 eta_76.       (Q4)

Shifting head 4 by one actual odd step gives the row relation

    (18,46,46,54)  versus  (5,38,45,76).

Both time sums are 164; both products of shifted integer values are
40485888000. Thus this is a genuine balanced degree-four relation involving
the new head with coefficient one. It is an explicit old-lattice certificate,
not the denominator of an unsaturated rational basis.

The time-76 head is globally present-dominated with depth six and score
-134; the later maximum through the first cycle repetition is -139.
The cycle begins at time 112 with 2,1. Later phase scores decrease by four
per period, which completes the infinite pd check. The complete return is

    319,479,719,1079,1619,2429,3644,1822,911.

In particular the cut is 84, not 83: the zero-depth row at 83 is charged.

Pair the displayed row lists in order. The first three positive-time
partial products give the vertices

    p0=1,
    p1=s^13 chi(23875/1104),
    p2=s^21 chi(955/138),
    p3=s^22 chi(80/23).

The fourth edge returns exactly to p0. Define

    k=1-p1/262016+p2/4094-4095*p3/262016,
    h=(1-w)k.

Then h(0,chi)=1, h is a finite time-Hardy character polynomial, and the
complete cut-84 Gram on 1,p1,p2,p3 is

    [64  0  0  1]
    [ 0 64  1  0]
    [ 0  1 64  1]
    [ 1  0  1 64].

Exact convolution, including product time 106, gives

    ||h||^2      =34334578689/17163096064,
    ||h Z_84||^2 =1063835330527/17163096064,
    E_84(h)      =16764929/262016 =63.984371183439... .

The uncorrected run kill costs 64. On the same four vertices at cut 76
the optimum is h=1-w, of cost 60. Thus the actual correction is constructed
and its saving is real, but its return price is positive. This is the
character-chart arm; no spatially analytic additive polynomial is asserted.

Giving the entire added interval [76,84) an independent phase yields the
following exact moments of Z_84:

| Power | Actual | Independently marked return | Difference |
| --- | ---: | ---: | ---: |
| 2 | 84 | 84 | 0 |
| 4 | 30908 | 30908 | 0 |
| 6 | 22385922 | 22385922 | 0 |
| 8 | 22876722476 | 22874939756 | 1782720 |

At degree four the only newly merging head multisets are those in (Q4).
The residual moments likewise agree through power six; their power-eight
values are 460756106 and 460750922, a positive defect of 5184. Thus the
higher-moment first test is executed, not merely proposed.

For all y>=0 the fourth-order Taylor remainder of log(1+y) lies between
zero and y^5/5. Also m10(Z)<=84^2 m8(Z), for the actual and freely marked
graphs. At the fixed scale lambda=10^-10 these give

    -4.489082*10^-35 < M_lambda(Z_84)-M_lambda(Z_84,free)
                       < -4.424516*10^-35 < 0,
    M_lambda(Z_84)-M_lambda(Z_76)
      >=8lambda-15454lambda^2
       =39999992273/50000000000000000000 >0.

The evidence regenerates exact rational endpoints; the displayed decimal interval
is widened outward. This proves a signed credit and a positive complete
increment at one fixed scale. It makes no claim about the sign at scale one.


## Entire three-generator class

Put

    z1=s^8 chi(8/25), z2=s chi(96/191), z3=s^22 chi(80/23).

They are independent character generators and span the same lattice as
p1,p2,p3: z1=p2/p1, z2=p3/p2 and z3=p3. The prime coordinates
23,191,5 successively force the three generator exponents to vanish in
any relation. Conditional projection of |1-w|^2+|R_84|^2 onto this lattice is

    64+2 Re(z1+z2+z3+z1/z2)
     =61+|1+z1+z2|^2+2 Re z3 >=59.

The z1/z2 term must be retained. Its coefficient at time 7 and ratio
191/300 is essential.
The evidence checks every original weight coefficient.
There are four positive-time coefficients, all one. Completing the square
therefore proves, for every k=1+q with q of positive time and arbitrary
finite or square-summable support in this lattice,

    E_84((1-w)k)>=64-4/59=3772/59>60.                   (F1)

This closes the fixed-lattice, all-degree version of that first repair.
It does not prohibit adding the run variable or other source characters.


## Unrestricted mixed and time degree

Let L be the integer character lattice generated by w,z1,z2,z3, and let
E_N(L) be the infimum of ||h||^2+||h Z_N||^2 over its entire time-Hardy
space with h(0,chi) identically one. All spatial signs and all positive
time degrees are allowed; this is much larger than the fitted dictionaries.

Project W_N=1+|Z_N|^2 onto L, obtaining W_(N,L). This is a conditional
expectation, so W_(N,L)>=1. It has 63 nonzero Fourier coefficients at cut
76 and 81 at cut 84. The projection is checked by an exact integer-lattice
membership calculation for every coefficient of W_N.

For any finite trial h with the required initial row put

    g=projection_(L, strictly positive time)(W_(N,L) h).

Every other admissible trial is h+q with q of strictly positive time. Hence

    E_N(h+q)=E_N(h)+2 Re<g,q>+integral W_(N,L)|q|^2
             >=E_N(h)-||g||^2,
    E_N(h)-||g||^2 <= E_N(L) <= E_N(h).                 (D)

Crucially, g is computed on the whole infinite allowed space. The finite
product has finite support, so this computation is exact. A gradient
truncated to the fitted coordinates would not be a lower certificate.

Use the independent spatial ratios Q_i=z_i/w^(time(z_i)). For
beta in Z^3 with |beta|_1<=d and every 1<=t<=K, take trial labels
w^t Q^beta, together with 1. Negative beta are included; each nontrivial
spatial coset starts at time one, so no uncharged delay restriction remains.
Numerical linear algebra only proposes coefficients. Round each to a
multiple of 2^-40, then recompute the full energy and full g with integers.
The resulting endpoints are exact rationals.

The retained degree-three, time-width-64 trial has 4033 coordinates.
Its denominator is 2^40. Exact evaluation gives

    E_76(L)<=E_76(h_76)<2403/50=48.06,
    E_84(L)>=E_84(h_84)-||g_84||^2>5151/100=51.51.

The compact input is evidence/assets/full_lattice_witness.json at the
shared evidence owner. A separate prime-coordinate convolution recomputes
both norms against the literal integer orbit. The whole projected gradient,
including frequencies outside the trial dictionary, is recomputed too.
Consequently

    E_84(L)-E_76(L)>69/20.                              (F2)

Thus unlimited mixed degree and unlimited run degree in this entire circuit
lattice cannot pay this complete return. The failed local inequality is
E_84(L)<=E_76(L), not the original cofinal C(n) statement.

Add the pure time character s and write L'=L+Z*s, the lattice called L
in the statement. The prime coordinates 23,191,5 first kill the z_i
exponents, the prime-3 coordinate kills the w exponent, and time kills
the s exponent. Thus the five generators are independent. Exact
projection onto L' adds no new weight coefficients
at either of these two cuts. Orthogonal decomposition into cosets of L
then shows E_N(L')=E_N(L): the origin coset carries the required constant
row and every other coset contributes nonnegative energy. Therefore (F2)
also holds with L'. This enlargement admits every periodic multiplier
1-s^p; the finite failure is not caused by excluding periodic controls.


## Logarithmic initial normalization

This argument is analytic once the finite source factorization is checked.
It addresses the larger normalization integral log|h(0,chi)|>=0, rather
than assuming the constant-row-one certificate covers it.

Write D_a=1+w+...+w^(a-1). In the old projected weight the only component
containing z3 is the head-4/head-18 pair

    |D_7 + w*z3/(z1*z2) D_2|^2.

The other non-singleton component is the head-38/head-45/head-46 group

    |D_3+(z1/z2)D_1+z1 D_6|^2.

All other heads are singleton components. The new head at 76 joins head 54,
replacing |D_3|^2 by |D_3+z3 D_7|^2, and the head at 83 adds one.
These are the complete projected weights, not selected summands.

At fixed w,z1,z2 put r=|D_7|, p=|D_2|, q=|D_3|. Then

    W_76,L'=C+r^2+p^2+2 Re(z3 b),       |b|=rp,
    W_84,L'=W_76,L'+r^2+1+2 Re(z3 e),  |e|=rq.

The singleton heads at times 32,27,73 have lengths 2,3,3. Their primes
1063,1889,71 occur in no other old head and in no lattice generator.
Their full squares and the initial one remain in C, so

    C>=1+p^2+2q^2.

For positive A+2 Re(z b), its z-logarithmic mean is log Lambda, where
Lambda is the larger root of X^2-A X+|b|^2=0. This follows directly by
factoring Lambda |1+(b/Lambda)z|^2 and applying one-circle Jensen.
Let Lambda_0,Lambda_1 be these roots for the two displayed weights.
The old quadratic at C+r^2 is -C*p^2<=0, so Lambda_0>=C+r^2>=C.
Put u=r^2+1. The new quadratic evaluated at
Lambda_0 equals minus

    H=u Lambda_0-(|b+e|^2-|b|^2)
      >=(r^2+1)(1+p^2+2q^2)-r^2(2pq+q^2)
      >=r^2+1+p^2+2q^2 >=1,

using 2pq<=p^2+q^2. Thus Lambda_1>Lambda_0. Both new roots are
nonnegative, and factorization of the new quadratic gives

    Lambda_1-Lambda_0 >= H/Lambda_0 >=1/Lambda_0.

The old constant term has the uniform upper bound

    Lambda_0 <=1+sum_(old heads) a_j^2
                   +2(3*1+3*6+1*6)=345.

Consequently the full Haar means satisfy

    integral log W_84,L' - integral log W_76,L'
       >= log(1+1/119025)>0.                           (F3)

For L', the independent pure-time generator separates the time circle
from the four spatial parameter characters. For each parameter let O be
the time outer function with |O|^2=1/W_N,L' and positive initial value.
Put K=integral log W_N,L' over all variables and h=exp(K/2)O. Its energy
is exp(K), while log|h_0|=K/2-(integral_time log W_N,L')/2 has parameter
mean zero. Conversely, Jensen and the time initial-value inequality give
log E_N(h)>=integral log W_N,L'+2 integral log|h_0|>=K for every
admissible h. Polynomial approximation as in L3718 preserves this
infimum; W_N,L' is bounded above and below by positive constants.
Thus the exact optimum is exp(K). Arbitrary spatial retuning and all
degrees cannot make the normalized complete price
nonincreasing across this return.

This projected logarithmic mean is a restricted-multiplier price. It is
not asserted to equal M(Z_N) on the full character torus. Adding other
head characters can change the projection and its singleton terms. Also
a later actual periodic tail introduces new pure-time weight coefficients;
the two finite-cut factorizations are not identities for every later N.
There is no contradiction with the boundedness of source 871.


## Controls and scope

For (a,c,n,p)=(3,1,1,2),(3,-1,5,3),(5,1,13,7), the positive shifted
marks v=(a-2)x+c are periodic and h=1-s^p has complete two-period energies
6,8,16. The pure-time enlargement admits all these multipliers. The signed
zero-mark fixed state can instead use the additive graph. The result is a
local failure of nonpositive payment in this specified lattice; it neither
refutes a finite source-dependent cumulative allowance nor transfers a
character multiplier to a spatially analytic bidisk multiplier.

All finite certificates are regenerated by [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]]. The coefficient
proposal that produced the retained dyadic trial has no acceptance role.
