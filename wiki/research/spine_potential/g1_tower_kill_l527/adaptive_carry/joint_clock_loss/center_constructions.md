---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/center_constructions
desc: Exact local, forward, backward, approximate, bank-extracting and periodic centers, with their primitive charges and finite controls.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/center_constructions

Use complete rows b_i m_(i+1)=a_i m_i+A_i, where a_i=3^D_i,
b_i=2^K_i. Full bridges have exponents D_(j,k),K_(j,k) and toll E_(j,k).
The [rational-center account](rational_centers.md) defines the full
primitive signed pair, its residual clock N and charged margin Phi.
All arguments here have author standing. The
[evidence entry point](evidence/_index.md) regenerates every finite
word and center used below; floating logarithms describe sizes only.

## Decreasing local fixed points

On expanding rows put c_i=a_i-b_i>0, q_i=A_i/c_i,
z_i=m_i+q_i and w_i=c_i m_i+A_i. Each c_i is prime to six. Direct
substitution gives

```text
b_i z_(i+1)=a_i z_i+b_i(q_(i+1)-q_i).               (1)
```

Suppose q_i>q_(i+1)>0. Use one further row to define the terminal
center q_k. Clearing only the two endpoint denominators gives

```text
S-H=Z,
S=3^D c_k w_0,               Z=2^K c_0 w_k,
H=3^D c_k A_0-c_0 c_k E_(0,k)-2^K c_0 A_k
 =c_0 c_k sum_(i<k)2^K_(0,i+1)3^D_(i+1,k)(q_i-q_(i+1)). (2)
```

Thus 0<H<S and the signed pair S,-H has no vanishing nonempty
subsum. Internal denominators telescope out; their product is not charged.
For g=gcd(S,H)=gcd(S,Z), however, the full outside content satisfies

```text
out(g) | out(c_0 w_0 gcd(c_k,A_k)).                  (3)
```

Indeed outside two and three it divides gcd(c_k w_0,c_0 w_k).
The elementary divisibility gcd(xy,zt)|yz gcd(x,t), with
gcd(c_k,w_k)=gcd(c_k,A_k), proves (3).

The first positive defect already gives
H>=kappa c_k 3^D with
kappa=c_0 b_0(q_0-q_1)3^(-D_0)>0. Write
u=v2(w_0), v=v3(w_0), h=v3(H). If K>u, unequal dyadic valuations
in (2) give v2(H)=u. If h<D+v, the primitive smooth point is
(3^(D+v-h),1), and (3) gives

```text
out(H/g)>=[kappa/(c_0 w_0)]3^(D+v-h).               (4)
```

Thus the largest primitive coefficient height is at least the smooth
point height minus a constant depending on the original source and its
first two rows. If h>=D+v instead, S/g<=c_k out(w_0), while the
positive difference (S-H)/g is divisible by 2^(K-u). Hence

```text
K<=log_2 c_k+u+log_2 out(w_0).                       (5)
```

For log c_k=o(K) the latter alternative is eventually impossible.
This excludes useful small targets from these decreasing positive
local centers, not from arbitrary signed centers.

For the regular word d_i=5+i with single even gaps,
a_i=3^d_i, b_i=2^(d_i+2), A_i=1 and
c_(i+1)=3c_i+2^(d_i+2)>c_i. The numerator of q_i-q_(i+1) is
2*3^d_i-2^(d_i+2), with valuations v2=1, v3=0. Formula (2)
then has v2(H)=K_0+1 and v3(H)=0, from its unique extreme terms.

For a tail of the complete shallow-burst word take d_i=13+6i and
stretch 0(110)^((d_i+8)/3). With r=(d_i+11)/3,

```text
A_i=9^r-8^r, D_i=(5d_i+16)/3, K_i=2d_i+15.
```

These rows expand. The ratio A_(i+1)/A_i is at most 217, whereas
c_(i+1)>3^10 c_i, so q_i decreases. The numerator
A_i c_(i+1)-A_(i+1)c_i has v2=3 and v3=2. At two its unique
lowest contribution contains 3^6-1=728; at three it contains
2^6-1=63. Formula (2) consequently has v2(H)=K_0+3, v3(H)=2.

Exact tests at 4, 8, 16 and 32 resets verify these values, the content
bound and the primitive pair. At length 32 the point/coefficient
heights are approximately 1039.74/1086.85 on the regular word and
9227.65/9740.16 on the burst word. The varying finite source heights
remain charged. The general obstruction is proved by (4)-(5), not
by extrapolating these values.

The failed link is small primitive targets: the first positive defect
survives at order 3^D c_k. Allowing cancellation among defects is a
repair outside this monotone class.

## Finite lookahead shifts a bank

For fixed r>=1 put q_i^[r]=E_(i,i+r)/3^D_(i,i+r). Then

```text
m_i+q_i^[r]=2^K_(i,i+r)m_(i+r)/3^D_(i,i+r),
b_i q_(i+1)^[r]+A_i-a_i q_i^[r]
 =2^K_(i,i+r) A_(i+r)/3^D_(i+1,i+r+1).              (6)
```

These follow by composing the same full bridge in the two orders.
The defect is a shifted toll, with the joining-bank price retained.
If every center ends at a common terminal k instead, all centered
coordinates are smooth multiples of the same bank m_k. Their exact
moving relations vanish, so they give neither nonzero target values
nor coherent independence. Lookaheads one through four on both complete
ramps pass 432 exact transport checks. No conclusion is asserted for
other moving forms.

## Backward centers pay the removed clock

For 0<j<k write D_t=D_(j,k), K_t=K_(j,k), E_t=E_(j,k), and take
q_0=0, q_k=-E_t/2^K_t. The complete suffix toll is odd, so the
reduced denominator is exactly 2^K_t. Full-prefix composition gives

```text
A=2^K_t 3^D M,
R=2^K_t 3^D_t E_(0,j).                              (7)
```

Full gcd division leaves exactly the primitive pair associated with
(3^D_(0,j) M,E_(0,j)); its dyadic clock is K_(0,j). At j=0 the
defect is zero, and the entire clock is paid at the boundary. A short
backward center therefore leaves the older unresolved coefficient,
while a long one pays the removed clock in its denominator.

There is a precise word-specific rational reconstruction test. For
q=c/d reduced with d>0, set W=d E_t+2^K_t c. Then

```text
2^K_t d(m_k+q)=3^D_t d m_j+W.
```

If 0<=r<=D_t is an integer and v3(m_k+q)>=r, then
3^(r+v3(d)) divides W. Consequently, if W!=0,

```text
3^(r+v3(d)) <= |W| <= H(q)(E_t+2^K_t).               (8)
```

If the left side is strictly larger than the rightmost bound, W=0,
so q is the exact backward center and H(q)>=2^K_t. Without that
strict comparison, no uniqueness follows. Both ramps and actual seeds
7 and 27 pass 216 exact suffix and reconstruction checks over 36 cuts.
General nonzero reconstruction remains outside this exact-cancellation
failure.

## Mixed real and ternary approximation

The finite construction uses H=2^floor(sqrt(K)) on the tested words.
Terminal candidates come from extended Euclidean reconstruction of
c+d m_k=0 modulo 3^r, through r=min(D,4 floor(sqrt(K))+12), together
with admissible backward centers and small explicit controls. Retain
only reduced centers of height at most H and positive centered banks.
For each, form theta as in the [residual account](rational_centers.md),
and use its real continued-fraction convergents, the last admissible
semiconvergent and the best denominator-bounded approximant when its
numerator also fits H. The algorithm includes 0 and the admissible
unit controls. Actual valuations are recomputed after reduction.

The ordering uses the exact rational number 2^N/(c_P c_Q), not a
floating logarithm. This is a constructive family, not exhaustive
optimization over all height-H centers.

| Complete test word | K | log_2 H | log_2 c_Q of best tested pair | sum log_2 A_i | Phi |
| --- | ---: | ---: | ---: | ---: | ---: |
| Regular, prefix 4 of the 8-reset source | 34 | 5 | 28.614 | 0 | -68.525 |
| Regular, prefix 8 | 84 | 9 | 79.316 | 0 | -79.648 |
| Burst, prefix 4 of the 8-reset source | 188 | 13 | 172.021 | 111.491 | -555.297 |
| Burst, prefix 8 | 568 | 23 | 627.037 | 326.172 | -623.435 |
| Actual seed 7, 12 resets | 27 | 5 | 12.804 | 4.392 | 6.196 |
| Actual seed 27, 12 resets | 49 | 7 | 36.031 | 5.977 | 9.969 |

These six cases contain 2276 tested nonzero pairs and no zero residual.
The ramp sources have logarithms 81.158 and 568.206. Their four-reset
prefixes retain the same original source as the corresponding eight-reset
word. These are finite controls with substantial source bills, not an
asymptotic counterexample to the H1-conditional upper bound.

A separate exhaustive search takes every reduced rational with numerator
absolute value and denominator at most eight at each boundary. The best
Phi values on the same six words are -60.421, -86.702, -557.861,
-638.040, 6.024 and 9.969. The two actual seeds attain the last two at
(q_0,q_k)=(5/2,-7/8) and (1/3,1/4). Positive finite margins are retained.

For a positive-cycle control take M=m_k=1,D=k,K=2k,
h=floor(sqrt(K)), q_0=2^h, q_k=2^(-h). For k=16,64,128 the exact
primitive pair is (3^k,2^(2k-h)-3^k), with coefficients
(1,2^(2k-h)-3^k) and residual clock 2k-h. The charged ratio exceeds
one but tends to one as k tends to infinity. Its coefficient height is
2k-h-o(1), not o(K). Rounding a logarithm to zero is not equality.
These cases add 81 constructive pairs to the exact search checks.

The failed inference is that continued-fraction accuracy alone pays the
primitive residual. Equation (7) of the residual account displays both
denominator contributions and all smooth/common content. The H1-specific
upper bound remains unknown; neither search proves a universal negative.

## Extracting the entire endpoint bank

For any positive integer b choose q_0=m_k/b-M and q_k=0. The centered
source is positive. Clearing b before reducing q_0 gives
A=3^D m_k, R=m_k(b2^K-3^D), Z=b2^K m_k. Reducing q_0 divides
all three by gcd(b,m_k); full primitive division removes the remaining
bank. The resulting pair is exactly the primitive version of

```text
(3^D, b2^K-3^D).                                   (9)
```

For K>=1 the remainder is nonzero. This succeeds at extracting the
whole bank, with no hidden outside cofactor. Its boundary price is

```text
H(q_0)=max(|m_k-bM|,b)/gcd(m_k,b).                   (10)
```

If 3^D/2^K>=1 and b is a nearest positive integer to that quotient,
positivity of E gives b<=2m_k/M and H(q_0)<=2m_k. This is cheap
only in a sublinear-bank regime. Nearest-integer rounding yields
|b2^K-3^D|<=2^(K-1), a constant lower margin, not a linear one.
The individual tolls have disappeared from this choice of b; no bound
on their product has thereby become a remainder bound.

The test considers up to six neighboring positive b at each of 8,16,32
resets of both ramps, plus seeds 7 and 27 and the positive 1-cycle.
Every bank factor cancels exactly. At length 32 the best tested residual
coefficient height/clock is 716.148/722 on the regular word and
6877.503/6882 on the burst word. Subtracting one hundredth of the
primitive point height from Phi gives -4.513 and -82.708. The respective
center heights, about 712 and 6879, are charged. Positive finite
margins at smaller prefixes and seed 27 also remain in the evidence.

The missing input is now an actual-word choice of b, or other centers,
whose primitive remainder fits the original toll budget. Formula (9)
constructs the output but does not supply that estimate.

## Large centers and exact repetitions

Large structured centers can make both output coefficients units. On the
positive 1-cycle set K=2k,D=k,J=2^(K-2), and

```text
q_0=3^(J-D)-1,      q_k=(3^J-1)/2^K-1.
```

For the tested K=6,8,12,16, the cleared pair is A=3^J,R=-1,
Z=3^J-1,g=1. Elementary lifting gives v2(Z)=K. All nonempty
subsums are nonzero and both coefficients are units. But the smooth
point height is J log_2(3), so the clock/height ratio tends to zero;
both boundary heights are of order J. This refutes a blanket coefficient
floor without a boundary-height hypothesis, while preserving its
precisely stated version in L3784.

Another structured candidate is a repeated complete block
b m_next=a m+A with a=3^D_b, b=2^K_b. Put w_i=(a-b)m_i+A.
For r repetitions, direct substitution yields

```text
b^r w_r=a^r w_0.                                   (11)
```

If a>b and A>0, then w_0>0, and
rK_b+v2(w_r)=v2(w_0)<=log_2 w_0. With odd banks and odd complete
toll, w_r is even. Thus the maximum possible repeat count is at most
floor((v2(w_0)-1)/K_b). This prices the same joining integer throughout.

Six exact tests use depths theta=2,5,10 and periods one and two, the
latter alternating theta,theta+1. One twelve-period realizer is held
fixed through prefixes of 1,2,4,8,12 periods. Each exact bound is twelve.
This does not exclude changing periods or nonperiodic approximation.

The zero centers cannot be removed: the rows
(a,b,A,M)=(3,4,1,1),(9,8,-1,1),(25,32,7,1) have w_0=0 and
persist through repeat counts 1,2,8,64. They are the positive 1-cycle,
the 3x-1 control and the multiplier-five control. A negative toll
permits the admissible zero even when a>b. It is positivity of A
together with expansion that supplies the nonzero w_0 in (11).

## Remaining link

All the displayed constructions and scoped inequalities have author
arguments and exact finite tests. Cheap homogeneous transport is false;
backward cancellation pays the removed prefix; monotone centers have an
expensive residual; large centers can lose the useful clock ratio;
exact repetition pays its joining integer. These statements do not
classify arbitrary centers or signed/interleaved grouping. The
[word-dependent primitive residual upper bound](rational_centers.md)
and the alternative growing-support loss remain open. No claim here
settles L527 or supplies a strictly weaker keystone.
