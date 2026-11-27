---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/calibration
desc: Explicit arithmetic-ramp forms calibrate the prefix charge; perturbative, periodic and automatic extensions have sharply delimited failures.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/calibration

***

The arithmetic-ramp conclusion is already recorded in
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the ramp-seed irrationality lead]],
including arbitrary positive integer increments and eventual tails.
The argument here is an alternative explicit construction, not a new
excluded family. The
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/_index|resonant-comb lead]]
records the related two-value threshold obstruction; its external theorem
is not a premise of these calculations.

Throughout, $q=2/3$, $g\ge1$ is the number of intervening even steps,
and the suffix value $\alpha_D$ is a convergent **2-adic** series.
The same formal series can be evaluated over the reals to bound finite
coefficient expressions; its real value is not identified with its
2-adic value. The original bank is never restarted. Exact finite checks
regenerate the displayed forms; no negative sample is a universal
primitive-height bound.

## Arithmetic-ramp calibration

Write
q=2/3, Q=q^h, T_Q(x)=sum_(k>=0) Q^(k(k+1)/2)x^k, and x_D=2^g q^D.
At a ramp anchor of depth D,

    alpha_D=T_Q(x_D),
    y_anchor=-(2^g-1)q^D alpha_D,
    alpha_D=1+2^g q^(D+h) alpha_(D+h).

For a degree-N denominator b, the vanishing equations at N<k<=2N are
equivalent to roots Q^(-k) of
beta(z)=sum_i b_i Q^(i(i-1)/2)z^i. Therefore

    beta(z)=product_(j=N+1..2N)(1-Q^j z),
    b_i=(-1)^i [N,i]_Q Q^(i(N+1)).

For k>=2N+1,

    [B T_Q]_k = (-1)^N Q^(k(k+1)/2-Nk+N(3N+1)/2)
                    product_(s=k-2N..k-N-1)(1-Q^s).

Each product factor is a 2-adic unit. The valuation increment in k is
h(k+1-N)+g+D>0. The evaluated remainder R therefore has exact valuation

    V = h(3N+2)(N+1)/2 + (2N+1)(g+D).

The denominator exponent for b_i x_D^i is
h i(2N+1-i)+Di. In A=[BT_Q]_(<=N), a term with i+j<=N has exponent
h i(2N+1-i)+Di+h j(j+1)/2+Dj. This is maximized by taking j=N-i;
it then equals

    h N(N+1)+DN - h j(j+1)/2.

Thus Delta=3^(h N(N+1)+DN) clears both U=Delta B(x_D) and
V0=-Delta A(x_D). Both are odd; any common content is odd and cannot
alter the exact 2-adic valuation.

For size, the rational certificate

    product_(s=1..10)(1-q^s) (1-3q^11) > 1/16

implies (q;q)_infinity>1/16. The omitted product is bounded below by one
minus the sum of its omitted q^s. Hence [N,i]_Q<16. Once Q x_D<=1/2,
|B(x_D)|<=32 and |A(x_D)|<=64, so

    log2(|U|+|V0|) < log2 Delta+7.

This replaces the decimal constant 6.86 by an exact convenient constant.
Optimizing the concave quadratic in N, with integer rounding absorbed in O(D), gives

    V-log2(|U|+|V0|)
      >= [(2-w)^2/(4h(w-3/2))]D^2-O_(h,g)(D),  w=log2(3).

If alpha_(initial)=r/s with s positive odd, each later alpha_D=r_D/s
has the same odd denominator. Its 2-adic integrality clears the powers of
two in the exact recurrence. Eventually 3^D>=2^(g+D), and

    |r_(next)|+s <= 2 (|r_D|+s) 3^(D+h)/2^(g+D+h).

Summing gives

    log2(|r_D|+s) <= [(w-1)/(2h)]D^2+O_(h,g)(D)+O_(r,s)(1).

The nonzero integer U r_D+V0 s has valuation exactly V, since Delta and s
are odd. The inequalities conflict because
(2-w)^2/[4(w-3/2)]>(w-1)/2. This is w^2-w-1<0, certified by
3^5<2^8 and (8/5)^2-8/5-1=-1/25<0; also 3^2>2^3 gives w>3/2.

The fixed start and fixed odd denominator are essential. A different finite
realizer at each anchor does not obey this growth bound from one fixed r/s.

**Interface qualification.** These evaluated Padé forms give ordinary
two-coefficient affine forms after exact prefix pullback. No embedding into
the particular K_(n,N) weighted quotient with a matching D_n cost has been
proved here. The ordinary integer-height contradiction suffices for the ramp
family. Do not silently identify its coefficient norm with h_(n,N), or cite
the uniform carry-width theorem as if that identification had been made.

## 4. The next-family claim and the first perturbative repair

The bounded-increment family is still **open**. Its positive-integer
exclusion is a restriction of the L527 target. Extending the arithmetic-ramp conclusion literally
asks for irrationality of every seed in that family, a stronger conclusion
per word. L527 does not supply that rationality assertion. Neither a strict
weakness classification nor a K claim follows from merely restricting the
word family; No strict-weakness classification is made.

The proposed perturbative use of exact AP forms has an exact failure, not
only a negative sample. At an anchor of depth D compare the actual suffix
depth sums K_j with the AP template K'_j=jD+h j(j+1)/2, h=1 or 2. Let r be
the first index where they differ. Then

    v2(alpha_actual-alpha_template)=g r+min(K_r,K'_r).

The first differing term has this valuation, and every subsequent term of
either positive-depth series has strictly larger valuation. The AP Padé
denominator evaluated at x_D is a 2-adic unit. Whenever its template
remainder has larger valuation, its actual remainder therefore has exactly
the displayed valuation, independently of N. No future error cancellation
can restore the lost quadratic precision.

For the Thue–Morse increment sequence, the first mismatch with a constant
increment occurs by r<=3: three consecutive Thue–Morse bits cannot be equal.
Thus this repair supplies only O(D) local precision. For g=1, at anchors
12,20,40 (D=22,34,64), the exact valuations for h=1 versus h=2 are
respectively (49,24), (73,36), and (133,66), for N=2,4,8,16 in each case.
All 24 computed forms have negative original-x-seed surplus.

**Failure and repair.** A bounded perturbation of depth sums is not a small
2-adic perturbation at the precision needed by a long Padé form. This
refutes direct transplantation of the AP coefficients. A repair must encode
the changed coefficients in its annihilation equations, rather than bound
them as a tail error. This does not refute arbitrary forms on the perturbed
word or an unbounded-content choice outside this family.

## 5. Period-two warm-up: exact two-value forms, costly first tests

Take increments 1,2,1,2,... and an even-indexed anchor of depth D. Then

    K_(2l)=3l^2+(2D+1)l,
    K_(2l+1)=3l^2+(2D+4)l+D+1.

Put Q=q^6, x=2^(2g)q^(2D-2), c=2^g q^(D+1). Exactly,

    alpha_D=T_Q(x)+c T_Q(q^3 x).

For a balanced type-II form use degree 2N, numerator truncation at 2N, and

    beta(z)=product_(r=0,1) product_(j=2N+1..3N)(1-x q^(3r) Q^j z),
    b_i=[z^i]beta / Q^(i(i-1)/2).

The convolution with each value vanishes at degrees 2N+1,...,3N.
The first nonzero remainder of the first value has exact valuation

    21N^2+(6D+18+6g)N+2D+4+2g.

The second value, including its coefficient c, starts D+g+3N+4 bits
later. Hence the combined remainder is nonzero with the first valuation.
The code verifies this formula after complete coefficient-gcd division.

One common denominator is 3^E with
E=18N^2+(4D+11)N+D+1. The raw valuation-minus-denominator expression
has quadratic coefficient 21-18w<0 and ND coefficient 6-4w<0.
This shows that the obvious raw-height estimate supplies no positive
asymptotic margin. It is **not** a primitive-height upper bound: extra
numeric odd content could change the comparison and must be bounded before
making an impossibility claim.

The first tests do divide that content exactly. At original anchors
4,8,12, with D=10,16,22, all twelve type-II forms N=1,2,4,8 have negative
original-seed surplus. Examples, using exact bit intervals:

| D | N | valuation after pullback | primitive height bit length | surplus interval |
| --- | --- | --- | --- | --- |
| 10 | 1 | 169 | 182 | (-13,-12] |
| 16 | 4 | 950 | 1095 | (-145,-144] |
| 22 | 8 | 2820 | 3368 | (-548,-547] |

Direct scalar diagonal Padé on the period-two series was also tested at
N=4,8,12,16 at those anchors. The first small row has positive surplus,
but the larger tested orders become costly: D=22,N=16 has valuation 1562
and height bit length 2265 after pullback. This finite evidence does not
give an all-order upper bound. The matched AP rows remain useful positive
controls, so the implementation is not uniformly charging away every gain.

**Failure and repair.** Exact quadratic tracks alone do not preserve the scalar
Vandermonde saving. Their common-denominator approximation pays a genuine
second-track cost. A stronger joint construction or extra specialized odd
content remains open. Simply increasing the balanced orders is not justified
by these tests. The existing corpus already records a two-value threshold
obstruction for its published-theorem approach; no new external theorem was
used in the present calculation.

## 6. Thue–Morse block repair: corrected exact identity and finite failures

Let t_j be binary digit-sum parity and d_(i+1)=d_i+1+t_i, d_0=4.
The aligned block sum of increments is indeed exact, but that does not
remove the internal deposit sequence. Since

    d_(2m)=4+3m,       d_(2m+1)=5+3m+t_m,

take anchor n=4s, depth D=4+6s, and K_j=sum_(a=1..j)d_(n+a). Then

    K_(4l)   =12l^2+(4D+3)l,
    K_(4l+1) =12l^2+(4D+9)l+D+1+t_(s+l),
    K_(4l+2) =12l^2+(4D+15)l+2D+4+t_(s+l),
    K_(4l+3) =12l^2+(4D+21)l+3D+9.

These identities follow from t_(2j)=t_j, t_(2j+1)=1-t_j and
sum_(j<2m)t_j=m. They were checked at n=0,12,20,40 through 400 suffix
indices. Two tracks retain the nonperiodic bit. Thus the proposed reduction
to two **ordinary** ladder series is false as an algebraic regrouping.

An exact replacement is available. Put R=q^24, x=2^(4g)q^(4D-9),

    F_(R,s)(z)=sum_(l>=0)(-1)^t_(s+l) R^(l(l+1)/2)z^l,
    a1=2^g q^(D+1), a2=2^(2g)q^(2D+4), a3=2^(3g)q^(3D+9).

Because q^t=5/6+(-1)^t/6, the suffix is

    alpha_D = T_R(x)+a3 T_R(q^18 x)
       +(5/6)[a1 T_R(q^6 x)+a2 T_R(q^12 x)]
       +(1/6)[a1 F_(R,s)(q^6 x)+a2 F_(R,s)(q^12 x)].

This is a coupled ordinary/automatic theta problem, with the actual original
bank still specified. It is not a two-value Tschakaloff theorem.

To give the block proposal a direct first test despite its missing collapse,
formed exact grouped coefficients e_l=sum_(j=pl..p(l+1)-1)2^j q^(K_j),
for p=2 and 4. Their total remains alpha_D. Solved scalar diagonal Padé
at orders 2,4,8,12, at each required anchor 12,20,40. All 24 forms have
negative surplus after the whole original prefix and complete gcd. Examples:

| anchor | block size | order | global valuation | primitive height bits | surplus interval |
| --- | --- | --- | --- | --- | --- |
| 12 | 2 | 2 | 477 | 607 | (-130,-129] |
| 20 | 2 | 8 | 2281 | 3805 | (-1524,-1523] |
| 40 | 2 | 2 | 2150 | 3011 | (-861,-860] |
| 40 | 4 | 12 | 13637 | 32281 | (-18644,-18643] |

No positive integer root was discarded in any reported row. The complete
pullback gcd was one in these tests. This is finite evidence about these
selected Padé rows; it is not a bound on the complete primitive-image optimum.

**Failure and repair.** The internal automatic weights
are the missing input. Encoding the grouped series exactly repairs the
identity but not its height. A different construction must consume the
automatic recurrence rather than treat its coefficients as arbitrary.

## 7. A tested new structure, with its remaining height gap

For s=0 write F_R=F_(R,0). Direct even/odd splitting proves

    F_R(x)=F_(R^4)(x^2/R)-R x F_(R^4)(R x^2).

The ordinary T_R has the same formula with a plus sign. Twenty-four exact
modular checks at h=1,3,24, x=2q^D, D=25,40, and precisions 200,500
verify both identities. This is a quadratic, skew Mahler recurrence: its
two children have different arguments. It does not assert that either child
is rational when their parent combination is rational.

The first content test attacks a tempting repair of the lost Vandermonde
factor. For the matrix H_n(z)=[epsilon_(i+j) z^(ij)]_(i,j<n), where
epsilon_j=(-1)^t_j, computed the exact polynomial gcd of **all** cofactors
after removing each cofactor's monomial power of z. For n=3,...,8 that gcd
is one. For the ordinary epsilon=1 control its degrees are
1,4,10,20,35,56. Therefore a common polynomial factor of all these automatic
cofactors supplies no saving at the tested orders. At n=3 the signed
determinant itself is z(z+1)(z^3-z^2+z+1), already displaying a
non-Vandermonde factor.

This does not bound numeric content at z=2/3, the gcd of a particular
projected coefficient pair, or a coupled construction using the ordinary
and signed tracks together. It does not exclude every automatic recurrence
method. The precise live replacement is **coupled interpolation across the
skew recurrence**, preserving the special four ordinary and two signed
coefficients in section 6. It must produce a nonzero affine form in alpha_D
with primitive surplus exceeding the actual bank charge. The identity is
proved and the naive common-cofactor mechanism has a negative first test;
the coupled height estimate has no proof or successful supplier yet.

The exact coupled forms and their first tests are in
[the automatic-series account](automatic.md). They retain the six
components and the common multiplier; no separate rationality premise for
the component values is permitted.
