---
name: theory/g1_tower/L3759_quadratic_pd_circuits/_proof
desc: A fixed-scale signed credit is bounded by exact moments, and all positive integer realizers of the stated quadratic block circuit are classified.
tags: []
sources: []
created: 2026-10-28T22:58:58Z
updated: 2026-10-28T22:58:58Z
---

# theory/g1_tower/L3759_quadratic_pd_circuits/_proof

Author-recorded proof. A complete block begins at a shifted head
v=2^d u with u odd, consists of d odd steps and its following even step,
and ends at the next head (3^d u+1)/2. Depth-zero blocks are permitted.
Characters include time and all prime coordinates. All prefixes in each
assertion belong to one original positive integer.

## Actual globally present-dominated relation

For source 97 the first five block heads (time, shifted value, block length)
are

    (0,98,2), (2,74,2), (4,56,4), (8,95,1), (9,48,5).

A time t is globally pd when 3*d_t-2*t dominates every future score.
The time-9 head has depth four and is globally pd. The two-cycle starts
with x_74=2 and x_75=1; the suffix maximum at time 9 is its own score, -6.
Later repetitions of the cycle decrease each phase score by twice its
period, so this pre-cycle suffix check covers the infinite future.
With eta_j=s^{t_j} chi(v_j/98) and w=s chi(3/2),

    eta_4 = w eta_2^2,
    2*48*98 = 3*56^2,       9 = 1+2*4.

This is order-one dependence in the old **timed relative** lattice, not just
an absolute prime-rank deficit. The old w,eta_1,eta_2,eta_3 are independent:
the primes 37,19,7 successively eliminate eta_1,eta_3,eta_2 in any relation,
and w has nonzero 3-coordinate.

## Signed and complete prices

Put M_lambda(P)=integral log(1+lambda*|P|^2). Let B be the complete old
prefix through time 8 and Z its sum with all five rows from 9 through 13.
Let Z_free give just those five new rows an additional independent common
phase. Then

    kappa_bar(lambda)=M_lambda(Z)-M_lambda(Z_free)

is the integrated signed conditional correction. The freely marked sum is
a comparison device, not another source. Exact convolution gives:

| Power moment | Actual | Freely marked | Difference |
| --- | ---: | ---: | ---: |
| 2 | 14 | 14 | 0 |
| 4 | 822 | 714 | 108 |
| 6 | 79334 | 59144 | 20190 |
| 8 | 9216382 | 6056794 | 3159588 |

One fourth-moment collision pairs (0,98),(9,48) with (4,56),(5,84): both
time sums are 9 and both character products are 4704.
For every x>=0,

    0 <= log(1+x)-x+x^2/2 <= x^3/3.

Hence, without quadrature or a limiting premise,

    -54 lambda^2-(59144/3)lambda^3 <= kappa_bar(lambda)
      <= -54 lambda^2+(79334/3)lambda^3.

At lambda=1/1000 this proves

    -27643/375000000 <= kappa_bar <= -41333/1500000000 < 0.

Nevertheless the **complete** increment at this same scale is positive:

    M_lambda(Z)-M_lambda(B)
      >= 5 lambda-(822/2)lambda^2 = 4589/1000000 > 0,

using integral |B|^2=9. Thus an actual deep pd relation gives a genuine
credit that does not pay its block. This refutes a local nonpositive-price
assertion at this scale and head, not an eventual-H1 cumulative estimate.
Larger depth thresholds and later compensation remain possible. Fixed
positive scale is legitimate for the cofinal consumer, since for 0<lambda<=1,

    M_lambda <= M_1 <= M_lambda+log(1/lambda).

## Classification

Consider any positive 3x+1 source whose successive complete block depths are

    r, s, D, followed by q zero-depth blocks,

with arbitrary nonnegative integers r,s,D,q. Let v_0=n+1 and z=v_2, the
head after two blocks at time t_2=r+s+2. Let v_* be the final head, at
t_*=t_2+D+1+q. Require the exact relation

    eta_* = w^k eta_2^2,       k=t_*-2t_2=D+q-r-s-1.       (Q)

Then the only positive integer realizers in this class are

    n=97:  (r,s,D,q)=(1,1,3,1), k=1;
    n=146: (r,s,D,q)=(0,1,3,1), k=2.

Both final heads are 48, of depth four. Even permitting arbitrarily many
consecutive even steps cannot make this circuit's depth grow.

Proof, retaining the multiplier and toll until the sign estimate: for general
odd a and toll c, use the chart v=(a-2)x+c. Exact block recurrence gives

    z=A v_0+b,       A=a^{r+s}/2^{r+s+2},
    b=c(a^s+2^{s+1})/2^{s+2},
    v_*=C z+e,       C=a^D/2^{D+q+1},
    e=c(1-2^{-(q+1)}).

The character relation is v_*v_0=(a/2)^k z^2. Substitute v_0=(z-b)/A:

    C(1-a^{q-1})z^2+(e-Cb)z-eb=0.                       (Q1)

Now put a=3,c=+1, so b,e>0. Original-source integrality supplies

    V=(z-b)2^{s+2}/3^s=3^r u_0,
    v_0=2^r u_0,       u_0 positive odd.

Thus V is an odd integer and V>=3 for n>0.

If q=0, (Q1) has exactly one positive root, and evaluation at b and 3b/2
places it strictly between them. Consequently

    0<V<1/2+(2/3)^s<=3/2,

contradicting V>=3. This excludes all q=0, not a bounded search.

If q>=2, put K=3^{q-1}, Y=Cb/e. Since b>=3/4 and (3/2)^D>=1,

    Y>=3/[4(2^{q+1}-1)].

For Y>=1 every coefficient of (Q1) is nonpositive, with negative constant,
so there is no positive root. For 0<Y<1 the discriminant requires

    (1-Y)^2>=4(K-1)Y,
    Y<=alpha(K)=(sqrt(K)-sqrt(K-1))^2.

For q=2, 3/28>alpha(3)=5-2sqrt(6), as certified by
(3/28)^2-10(3/28)+1=-47/784<0. For q>=3,

    alpha(K)<1/(4K-3)<=3/[4(2^{q+1}-1)],

where the last inequality follows from 3^q-2^{q+1}>=5/4, true at q=3
and increasing thereafter. Both cases contradict the lower bound on Y.
Thus q=1.

For q=1 the quadratic coefficient vanishes, giving

    z=3b/[3-(3/2)^D b],       b=1/2+(1/4)(3/2)^s.

Positivity forces (3/2)^D b<3. Hence D<=3 and s<=5, leaving only 24
pairs. Sixteen have positive denominator. Their exact V values are

    s=0: 1, 9/5, 27/7, 81/5;
    s=1: 49/51, 49/27, 49/11, 147;
    s=2: 289/279, 289/135, 289/39;
    s=3: 1849/1431, 1849/567;
    s=4: 12769/6399, 12769/1215;
    s=5: 94249/18711.

Only V=147 is an odd integer at least three. Here (s,D)=(1,3), z=56,
and 147=3^r u_0 permits r=0 or r=1. These yield n=146 or 97.
Direct actual-step checks verify both patterns and (Q), completing the proof.

For c=-1, b,e are negative and the positive-root exclusions do not follow.
For a=5, equation (Q1) and the numerical bounds change. This theorem makes
no assertion against either control's orbits or periodic multipliers.
No estimate paying
the unrestricted complementary norm has been extracted from (Q1).

The finite residual table and the global pd certificate are recomputed
from the original integer by the evidence. The no-positive-root arguments,
not an unbounded numerical search, cover q=0 and every q>=2. The classification
is limited to (Q); it places no bound on the depth of arbitrary dependent heads.
No independent verification or claim about a whole pillar is made.
