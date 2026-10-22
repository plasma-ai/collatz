---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/construction
title: Paid periodic completion and the cost of prescribing a real value
desc: |
  Proves a mixed-sign norm-one construction at unbounded normal levels of
  a fixed paired source class, an all-pair lower bound for Taylor-value
  interpolation, and the limits of two-term denominators.
tags: []
sources: []
created: 2026-10-21T22:59:15Z
updated: 2026-10-21T22:59:15Z
---

# Paid periodic completion and the cost of prescribing a real value

This argument attempts the fixed-source escaping-height theorem in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/_index|proof map]]:
one integral pair must pay contact, actual degree, original centered height,
and strict real separation on unbounded aligned normal levels. A supplier
fails if its whole proposed family necessarily exceeds that height, or if
the source conditions needed to produce its pairs need not occur. Exact
Taylor-value interpolation fails the first test. Periodic completion passes
all four requirements on a specified fixed source class; its unrestricted
two-term extension fails the second test.

These are author-recorded arguments by Plasma AI, with
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence/_index|exact executable checks]].
They have not received independent verification. The general positive-source
escaping-height theorem and full L528 remain open.

## Conventions and the consumed comparison

Let eta be one fixed infinite binary sequence. Put

~~~text
t=2/3, S_j=sum_(i<j)eta_i, b_j=t^S_j, F(X)=sum_(j>=0)b_j X^j,
x=512/729, H_s=det(b_(i+j+1))_(0<=i,j<s).
~~~

An index s is normal when H_s is nonzero. At such an index put

~~~text
r=ceil((2s-1)/3), N=3r+1, d=2r, n=d+1,
a=d+ceil(r/2), m=min_(0<=k<=d)(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m], H4=n^16 3^(4r).
~~~

The integer coordinates are u=(u_0,...,u_d), with
`Q=sum L_k u_k X^k` and `P=trunc_d(QF)`. Impose
`QF-P=O(X^N)`. Its actual degree is `D=max(deg Q,deg P)`.
When D<d, pad in these same coordinates; do not recompute a or m.
Primitive means `gcd(u_0,...,u_d)=1`, the smallest integer scaling
on this ray in the original centered lattice. It need not mean that the
ordinary coefficients of P and Q have no common integer factor.

The centered factors and their elementary estimates come from
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778]].
Here is the needed derivation. Since every bit is zero or one,
`0<=S_a-m<=d`. Indeed, for each k, the difference
`S_a-(S_(a-k)-S_(d-k))` counts bits in intervals of total length d.
For k<=j<=d the two exponents in

~~~text
L_k b_(j-k)
 = 2^[S_a-S_(a-k)+S_(j-k)]
   3^[S_(a-k)-S_(j-k)-m]
~~~

are nonnegative and sum to `S_a-m`. Consequently P is integral and,
with `H=||u||_infinity`,

~~~text
||Q||_1 <= n 3^(S_a-m) H,
||P||_1 <= n^2 3^(S_a-m) H.
~~~

For j>=N>a each summand of `[X^j]QF` has two-adic valuation at
least S_a. Evaluation at x therefore gives

~~~text
v_2(Q(x)F_2(x)-P(x)) >= 9N+S_a.                 (1)
~~~

The series converges both at the real x and at the two-adic x; these
evaluations are distinct. For a hypothetical positive literal source,
eta=0 denotes 222 and eta=1 denotes 322, with actual individual depths
and one even shortcut after each depth. The fixed anchor Z_0 gives
`A=217-128Z_0<0` and `F_2(x)=A/217`, by the seed identity in
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777]].
No anchor is changed as s varies.

Set `I_D=729^D[AQ(x)-217P(x)]`. It is an integer. If nonzero,
`J_D=I_D/2^S_a` is a nonzero integer, and (1) gives
`v_2(J_D)>=27r+9`. On the real side,

~~~text
|J_D| <= (|A|+217)n(n+1)729^D
         [3^(S_a-m)/2^S_a] H,
3^(S_a-m)/2^S_a <= (3/2)^(2r).
~~~

For the second inequality write the ratio as
`(3/2)^(S_a-m)2^(-m)` and use m>=0. If

~~~text
H <= K n^c 729^(d-D) H4                         (2)
~~~

for fixed K>0 and c>=0, then

~~~text
|J_D| / 2^(27r+9)
 <= (|A|+217)K n^(17+c)(n+1)/512
    * (3^18/2^29)^r  -> 0.                     (3)
~~~

Here `3^18=387420489<536870912=2^29`. Thus eventually
`AQ(x)-217P(x)=0`. This reproves the consumed
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree comparison]];
its threshold depends on the fixed A as well as K,c.

In contrast, the desired strict real inequality is

~~~text
Q(x)!=0,
|Q(x)F_real(x)-P(x)| < F_real(x)|Q(x)|.          (4)
~~~

Dividing by `|Q(x)|` gives `0<P(x)/Q(x)<2F_real(x)`.
This escapes the negative source line. A pair satisfying (2) and (4)
at an unbounded subset of normal levels contradicts (3). Neither every
level nor a short full basis is required. The comparison remains at
the author standing of its inputs and is not an equivalence to L528.

## Why fixing a Taylor value cannot supply the height

For any integer M>=0, let `tau_M=sum_(j=0)^M b_j x^j`. Consider
the entire family of integral centered order-N pairs with D<=d,
`Q(x)!=0`, and `P(x)=tau_M Q(x)`. M may depend on r. Every such
pair satisfies

~~~text
H / [729^(d-D)H4]
 >= (2^29/3^18)^r / n^17
    * (729/512)^M (3/2)^S_M 2^(-eta_M)
 >= (2^29/3^18)^r / (2 n^17).                  (5)
~~~

In particular, no fixed K,c make (2) hold at unbounded levels for
this family. This statement holds for every binary source, without
normality or a positive literal realizer hypothesis.

To prove (5), the reduced denominator of tau_M is exactly
`B_M=3^(6M+S_M)`. Clearing that denominator in the finite sum leaves
only its final term nonzero modulo three; that term is
`2^(9M+S_M)`. Also the first term of the omitted two-adic tail has
strictly smaller valuation than every later term, so

~~~text
nu_M=v_2(F_2(x)-tau_M)=9(M+1)+S_(M+1).
~~~

The integers `q*=729^D Q(x)` and `p*=729^D P(x)` satisfy
`B_M | q*`, since the numerator of tau_M is coprime to B_M.
Equation (1) also implies

~~~text
v_2(q*) >= 9(N-M-1)+S_a-S_(M+1).
~~~

Since q* is nonzero, these two divisibilities give

~~~text
|q*| >= 3^(6M+S_M)
         2^[9(N-M-1)+S_a-S_(M+1)].
~~~

If the displayed exponent of two is negative, the inequality remains
valid as a weaker bound than the integral two-adic bound zero. On the
other hand, `|q*|<=729^D n3^(S_a-m)H`. Use
`2^S_a/3^(S_a-m)>=(2/3)^(2r)` and substitute N,d,H4 to obtain
the first line of (5). Since `eta_M<=1`, the last line follows.
The exponential base exceeds one, so it beats any fixed power of n.
For K=1,c=0, a convenient fully integral cutoff is r>=512: the
checker verifies the inequality there and its increasing consecutive
ratio thereafter.

### Construction test and post-mortem

The finite construction first solves, over the rationals, all r contact
equations and the two evaluation equations `Q(x)=1`, `P(x)=tau_M`
in the original d+1 coordinates. Clear all coordinate denominators,
then divide their integer gcd. This supplies actual primitive centered
pairs, rather than an unnormalized rational model. The retained examples
have mixed numerator signs. Exact tail intervals certify (4).

| r | M | Actual D | Height bits | Allowed height bits | Paid |
| ---: | ---: | ---: | ---: | ---: | --- |
| 3 | 0 | 6 | 52 | 64 | yes |
| 3 | 1 | 6 | 41 | 64 | yes |
| 4 | 0 | 8 | 75 | 77 | yes |
| 4 | 1 | 8 | 65 | 77 | yes |
| 8 | 0 | 16 | 169 | 117 | no |
| 8 | 1 | 16 | 158 | 117 | no |

Bits mean positive-integer bit length, and the allowance uses K=1,c=0
and the actual D. These displayed rows alone bound no other interpolant.
The all-pair argument (5) is what decides the family asymptotically.

The value-one attempt (M=0) breaks because a very accurate two-adic
order approximation, constrained to this fixed rational slope, forces
a large two-power into its nonzero evaluated denominator. Replacing one
by a longer Taylor value reduces that two-adic distance but incurs the
exact reduced three-power denominator. Formula (5) charges both. Its
additional factor is at least `(729/512)^M/2`, so it grows with M
up to a bounded last-bit factor; it need not increase at every adjacent
M. No choice of M removes the exponential penalty in r. Repeating
either interpolation angle cannot fix its failure. The replacement must
let the evaluated rational slope vary with the integral pair itself.

## Periodic completion on one fixed source

Let rho be an infinite binary sequence and pair its bits by

~~~text
eta_(2j)=rho_j, eta_(2j+1)=1-rho_j,
E(Y)=sum_(j>=0)rho_j Y^j, y=t x^2.
~~~

Then `S_(2j)=j`, `S_(2j+1)=j+rho_j`, and the formal identity

~~~text
F(X)=(1+X)/(1-tX^2) - (X/3) E(tX^2)             (6)
~~~

is immediate coefficient by coefficient. No moment representation or
disk-map hypothesis is used.

Suppose h is an index with rho_h=1 and k>h is its next index with
rho_k=1. Define

~~~text
E_h(Y)=sum_(j=0)^h rho_j Y^j,
q_0(X)=1-tX^2,
p_h(X)=1+X-(X/3)(1-tX^2)E_h(tX^2),
s=2h+3, r=ceil((2s-1)/3), N=3r+1.
~~~

Assume the gap condition

~~~text
2k+1 >= N.                                    (7)
~~~

The following one pair meets all four obligations:

~~~text
Q=L_0 q_0, P=L_0 p_h, u=e_0-e_2,
D=s, ||u||_infinity=1.                         (8)
~~~

Here L_0 is computed from the original degree d=2r and the actual
source eta, exactly as above. A sufficient condition for (7) is
`k>=2h+4`, but (7) is the condition used in the proof.

**Contact and actual degree.** By (6),

~~~text
q_0 F-p_h=-(X/3)q_0 sum_(j>h)rho_j(tX^2)^j.
~~~

Its first nonzero coefficient is at degree `2k+1`, equal to
`-t^k/3`. Thus its exact order is 2k+1, at least N. The leading
coefficient of p_h at degree `2h+3=s` is `t^(h+1)/3`, which is
nonzero. Therefore D=s. Since `r>=h+2`, s<=2r. There is no
unpaid high numerator degree.

**Normality at the same index.** Modulo q_0, the polynomial p_h is
1+X, and `q_0(-1)=1/3`. Hence p_h and q_0 are coprime. If H_s
were singular, reversing the columns of its kernel equation would give
a nonzero U of degree at most s-1 for which, with
`V=trunc_(s-1)(UF)`, one has `UF-V=O(X^(2s))`.
Since `N>=2s`, the polynomial `U p_h-V q_0` has order at least
2s and degree at most 2s-1. It is zero. Coprimality forces p_h
to divide V, impossible unless V=0 and then U=0. Thus H_s!=0.
Normality and the displayed r are proved for the construction itself.

**Original centered integrality.** We have `a-2>=2h+2` and
`a<=N-1<=2k`. On the half-open interval `[2h+2,2k)`, eta is
the alternating default 0,1,0,1,... . Therefore the two positions
`[a-2,a)` contain exactly one one and `S_a-S_(a-2)=1`.
Consequently `L_2/L_0=2/3=t`. Formula (8) has precisely the
integer coordinates e_0-e_2 in the original degree-d lift. Their
gcd is one. The preceding integral-lift proof ensures integral P,
or equivalently `L_0 p_h` has integer coefficients. The original
center is not changed even though D=s can be far below d.
The height bound (2) holds with K=1,c=0 at every such level.

**Strict real inequality.** Let `F_h=p_h/q_0`. At x, q_0(x)=1-y
is positive and (6) gives

~~~text
0 < F_h(x)-F_real(x)
   = (x/3) sum_(j>h)rho_j y^j
   <= x y^k/[3(1-y)]
   < x/[3(1-y)] < 1 <= F_real(x).              (9)
~~~

The last strict inequality follows from
`x<3-2x^2`, equivalent to `(x-1)(2x+3)<0`. This proves (4),
including Q(x)>0, with an exact tail bound. It does not appeal to a
floating-point sign.

### A concrete infinite aperiodic source

Take, once and for all,

~~~text
rho_j=1 if j is a power of three with exponent at least zero,
rho_j=0 otherwise;
eta_(2j)=rho_j, eta_(2j+1)=1-rho_j.
~~~

For `h=3^ell`, ell>=1, the next one is k=3h. The parameters are

~~~text
s=2h+3, r=(4h+6)/3, N=4h+7,
D=s, exact order=6h+1, u=e_0-e_2.
~~~

Thus (7) holds for all these unbounded levels. The same infinite eta
is used throughout. It is aperiodic: rho has infinitely many ones and
unbounded intervening zero runs, and periodicity of eta would imply
eventual periodicity of its even subsequence rho. In eta itself every
adjacent designated pair has one one; its density of ones is one half
and every run has length at most two. The construction does not rely
on arbitrarily long constant runs in eta.

Both signs occur in p_h: its constant term is one and its X^3
coefficient is `-t/3`, since rho_0=0 and rho_1=1. The positive
evaluation is therefore strictly weaker than coefficientwise numerator
positivity, as required by the failed positive-cone controls.

| h | Normal s | r | Actual D | Exact order | Centered norm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 9 | 6 | 9 | 19 | 1 |
| 9 | 21 | 14 | 21 | 55 | 1 |
| 27 | 57 | 38 | 57 | 163 | 1 |
| 81 | 165 | 110 | 165 | 487 | 1 |

The proof establishes the infinite family; these four retained vectors
check its boundary arithmetic, centered scaling, normality, mixed signs,
exact order, actual degree and real tail certificates.

More generally, any one fixed paired source having unbounded cutoffs
h satisfying (7) has this same K=1,c=0 construction. Combining it
with (3) excludes a positive literal realization with a fixed anchor
for that source class. This is a conditional exclusion theorem, not
an assertion that the example has a positive infinite literal realizer.
The original problem does not grant the pairing or gap conditions.

## Why arbitrary two-term denominators are insufficient

The source condition above cannot simply be removed while retaining
denominators with at most two terms. There is an infinite paired source
for which no nonzero order-N pair of degree at most d has such a
denominator at any r>=128, regardless of coefficient height or real
evaluation. This is a statement about the paired binary source class,
not a counterexample satisfying the hypothetical positive-realizer
premise.

For a proof, independently choose each rho_j to be a fair bit and use
the pairing in (6). A one-term denominator cannot annihilate even one
of the positive coefficients required at degrees d+1,...,3r.
For two terms `Q=cX^u+eX^v`, `0<=u<v<=2r`, c,e nonzero,
those coefficients force the ratios `b_(j-u)/b_(j-v)` to be constant
for d+1<=j<=3r. Comparing consecutive ratios gives

~~~text
eta_(j-1-u)=eta_(j-1-v), d+2<=j<=3r.            (10)
~~~

There are r-1 consecutive equalities. Keep the at least
`floor((r-1)/2)` equalities whose larger eta index is even. With
p=v-u, they become, respectively,

~~~text
rho_i=rho_(i-l)       if p=2l,
rho_i=1-rho_(i-l-1)   if p=2l+1.
~~~

In either case they join distinct integer indices by one fixed positive
shift. The resulting graph is a forest, a subgraph of disjoint chains.
Its bit equations have independent rank equal to the number of edges;
the probability of all of them is at most
`2^[-floor((r-1)/2)]`. There are fewer than `(2r+1)^2` possible
supports, so the probability of any such denominator for any r>=128 is
at most

~~~text
sum_(r>=128)(2r+1)^2 2^[-floor((r-1)/2)]
 <= sum_(l>=64) 3(4l+3)^2 2^(-l)
 = 3(16*64^2+56*64+81)2^(1-64)
 = 207603/2^63 < 1.                            (11)
~~~

The union bound proves the asserted existence of a single infinite
source avoiding the entire family at all those levels. No finite
census is used as an infinite realizer. The source cannot be eventually
periodic: an eventual period p, containing w ones, would give the
two-term recurrence `Q=1-t^w X^p` in all sufficiently late windows.
It also has nonrational F. Indeed, rational F in (6) would make the
even rational function E(tX^2) rational in X^2, hence make E rational.
A rational series with binary coefficients has a rational linear
recurrence; finitely many possible preceding binary states make its
tail eventually periodic. That would make eta eventually periodic.
The nonrational-to-unbounded-normal-index implication used in L777
then applies.

The post-mortem is precise. Periodic completion solves the numerical
height and real-separation problems where its recurrence really holds;
the unsupplied step is the recurrence's occurrence along an arbitrary
source. Even arbitrary shifts, periods, rational coefficients and
unbounded heights cannot rescue the two-term family on every paired
source. A replacement must use more terms or prove an additional
source condition from positive literal realization. Equation (11)
does not obstruct either replacement, or arbitrary mixed-sign pairs.

## A finite multi-term repair and its exact open step

For the retained word

~~~text
101010011010011001101010101010100110100101010110100110011001010110100101011001101001101010010
~~~

take r=31, s=47, N=94 and d=62. The exact Hankel determinant is
nonzero. The contact matrix has no two proportional columns, excluding
every denominator with at most two terms, not just selected rays.
Nevertheless the following original centered vector works:

~~~text
u_2=u_6=u_10=u_14=u_36=u_50=u_54=1,
u_4=u_24=u_28=u_32=u_38=u_52=u_62=-1,
all other u_j=0.
~~~

It has norm one, is primitive, and its actual degree is D=62.
Both signs occur in P, Q(x) is nonzero, and the exact tail interval
certifies (4) for every binary continuation of this word. The evidence
also retains a norm-one control with D=61 and a nonnegative numerator;
no such coefficient restriction was imposed on the repair.

These vectors were obtained from an integer kernel basis of the contact
matrix followed by lattice reduction and selection by the exact real
test. Their check does not rely on the reduction heuristic or repeat
that search: it reads the actual vectors and reconstructs every
coefficient. This is a finite repair beyond the two-term obstruction.
It supplies no infinite favorable-level statement by itself.

The attempted general completion would select such a vector in the full
integral order lattice at unbounded levels of the fixed source. Rational
dimension and the mere existence of a real cone do not bound that
selection's primitive centered height. In particular, an automatic
error estimate from contact gives only

~~~text
|Q(x)F_real(x)-P(x)| <= ||Q||_1 x^N/(1-x),
~~~

whereas integrality alone bounds a nonzero `|Q(x)|` merely by
`729^(-D)`. Their quotient bound contains
`729^D x^N`, which at D=d has exponential base
`512^3/729>1`, even before charging ||Q||_1. This fails to
prove (4). A short vector theorem without control of its evaluated
denominator therefore does not finish this replacement. This failed
estimate is not a lower bound on all real-separating vectors.

The next discriminating question is whether the free integral selection
has, on an unbounded favorable subset of one source's normal levels,
a quantitative lower bound for `|Q(x)|` relative to its real error
while retaining (2). A proof may instead extract a repeated-model
condition from positive literal realization. Neither conclusion is
proved here. The source class theorem, the full-family Taylor
obstruction and the two-term obstruction are the retained links;
the general free selection remains open.
