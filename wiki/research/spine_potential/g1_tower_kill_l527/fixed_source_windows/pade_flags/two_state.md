---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/two_state
desc: |
  Complete alternating native carries give a two-value theta series; two exact nonroot constructions leave their prices unpaid.
tags: []
sources: []
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T18:56:03Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/two_state

***

This is an author-recorded argument for one native grammar, not an
actual-H1 acquisition theorem. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/_index|retained alternating-gap fixture]]
has d_i=16+i and complete even gaps 3,1,3,1,... . Its 42 rows are
realized by one fixed positive 1660-bit source before all orders vary.

## Literal native series and its grouped recurrence

Put q=2/3, x=2^19/3^17, b_i=7 for even i and 2 for odd i, and
c_i=i(i-1)/2. The complete clocks are
K_i=c_i+19i+(i modulo 2), P_(i+1)=c_i+17i+16. Therefore

    3^16 C_N/3^P_N=F_N(x),
    F(X)=sum_(i>=0)b_i q^c_i X^i
        =(9 Theta(X)+5 Theta(-X))/2,
    Theta(X)=sum_(i>=0)q^c_i X^i.                (TS1)

The odd-index extra factor two comes from the binary clock. It cannot
be dropped from the coefficient just because the native carry is one.
The one-value affine theorem
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
does not by itself exclude the displayed rational combination.

Grouping consecutive pairs keeps every carry and gives

    D_i=33+4i, k_i=39+4i,
    A_i=7*3^17*9^i+2^20*4^i.

For a=7*3^17, b=2^20 and f_i=(a9^i+b4^i)q^[2i(i-1)],

    f_(i+2)=13q^(4i+4)f_(i+1)-36q^(8i+4)f_i.

Consequently the grouped generating function satisfies

    Fg(X)=a+b-(4a+9b)X+13X Fg(q^4 X)-36q^4 X^2 Fg(q^8 X).  (TS2)

The grouped evaluation point is 2^39/3^37. This exact two-state
identity supplies a new cancellation problem, not a price estimate.

The ungrouped series also satisfies the exact first-order identity

    F(X)=7+2X+qX^2 F(q^2 X).                      (TS2a)

This follows coefficientwise from b_(i+2)=b_i and
c_(i+2)=c_i+2i+1. For a denominator Q(X)=sum_j a_j X^j, write

    S(t)=sum_l a_(2l) q^c_(2l) t^l,
    U(t)=sum_l a_(2l+1) q^c_(2l+1) t^l, y=q^(1-k).

Then [X^k]QF divided by q^c_k is
7S(y^2)+2yU(y^2) at even k and 2S(y^2)+7yU(y^2) at odd k,
when k is at least degree Q. This is exactly the combined Padé
condition below on two parity grids. It introduces no new height
bound and does not remove the outside-cofactor cost.

## Joint even Gaussian filter

For m>=2n+1, n>=1, set

    Q(X)=sum_(j=0)^n (-1)^j q^[2(m-1)j-j^2]
                         [n choose j]_(q^2) X^(2j),
    P(X)=[Q(X)F(X)]_(degree<m).

Even shifts preserve b_(k-2j)=b_k. The finite Gaussian product gives
for k>=2n

    [X^k]QF=b_k q^c_k
                 product_(h=m)^(m+n-1)(1-q^[2(h-k)]).      (TS3)

Hence precisely the prescribed interval m,...,m+n-1 vanishes. At
k=m+n the product's binary order is -n(n+1), so the first evaluated
residual has order

    E=c_(m+n)-n(n+1)+19(m+n)+(m+n modulo 2).    (TS4)

For k>=m+n the order rises strictly: its successive difference is
k-2n+19 plus the alternating parity difference, hence positive.
This proves the residual order without an unproved cancellation claim.

The Gaussian polynomial has top q-degree 2j(n-j). A numerator term
at degree k<m and index j has top q-degree

    c_k+2(m+n-k)j-j^2-j.

After evaluation, add 17k to its ternary denominator exponent.
For fixed k this expression increases with admissible j, so use
j=min(n,floor(k/2)); along this upper boundary it strictly increases
with k. Its unique maximum is k=m-1,j=n, giving

    H=c_(m-1)+n(n+1)+17(m-1).                  (TS5)

The Gaussian leading coefficient is one and each b_i is a ternary
unit. Thus 3^H P(x) is a ternary unit. The maximal denominator
exponent of Q(x) is 2mn-n^2+32n, attained uniquely at j=n.
Writing t=m-2n, its difference from H+16 is t(t+31)/2>0.
Thus 3^(H+16)Q(x) is divisible by three. The whole primitive pair
excludes every integer root.

Ordinary bounds also keep both columns positive. Since the Gaussian
coefficient at q^2 lies below the corresponding binomial coefficient,

    |Q(x)-1|<=(1+q^[2m-n-2]x^2)^n-1<1/4.

For m>=2n+1, n q^(3n)<=8/27. The same error times the positive
real series bounds P(x) minus its positive partial sum. More
explicitly F_real(x)<=7/(1-x)<8, the numerator perturbation is less
than 8/4=2, and its unperturbed partial sum is at least 7. Thus
P(x)>0. Also |P(x)|<10 whereas 3^16 Q(x)>3^16*3/4, so the
original A column dominates the height. The raw pair is odd in both
entries, and B is a ternary unit. Writing g for its entire gcd gives
the exact primitive gain

    E-alpha(H+16)-log2 Q(x)+log2 g, alpha=log2 3.          (TS6)

Every outside factor is retained in g. Set t=m-2n>=1. The exponent
before the bounded Q correction and the gcd refund is exactly

    -(3alpha-7/2)n^2-(2alpha-3)nt-(alpha-1)t^2/2
      +(109/2-32alpha)n+(37/2-31alpha/2)t
      +(m+n modulo 2).                          (TS7)

All quadratic terms are negative, since alpha>3/2. The coefficient
of t is negative as well. Thus this price is at most
-(3alpha-7/2)n^2+O(n), uniformly over admissible t. This filter needs
a positive quadratic outside-gcd refund to become useful. Such a
refund is **unknown**; no asymptotic upper bound on g is claimed.

The full test at m=3r+1,n=r, r=1,...,8, at the same original source
and same 42-row endpoint gives paid gains approximately
-10.117,-18.310,-29.937,-44.999,-63.495,-85.426,-107.332,-139.591.
The entire gcd is one except at r=7, where it is eleven.

## Combined-series Padé repair

Solve directly, without cancelling the two theta components separately,

    Q(0)=1, degree Q<=n,
    [X^k]QF=0 for m<k<=m+n, m>=n>=1,
    P=[QF]_(degree<=m).                         (TS8)

Strict convexity of c and the ternary units b_i make every required
tail minor nonzero, with unique reverse-matching least ternary order.
For the tail cofactor omitting column j, its largest denominator
exponent D_j obeys

    D_j-D_0=sum_(i=1)^j(m+n+1-2i)=j(m+n-j)=h_j.

Therefore every normalized coefficient q_j has v3(q_j)=-h_j.
In each numerator column the last term has least ternary order, and

    h_(j+1)+c_(m-j-1)-h_j-c_(m-j)=n-j>0.

The last column is the unique minimum. Consequently

    v3(P(x))=-H, H=[m(m-1)+n(n+1)]/2+17m,
    v3(3^16 Q(x))=16-n(m+17),
    H+16-n(m+17)=c_(m-n)+17(m-n)+16>0.          (TS9)

After all rational denominators and the full gcd are paid, 3|A and
3 not dividing B. Nonvanishing is proved for all these orders. Full
coefficient height, including every outside cofactor, remains **open**.

| r | paid precision | primitive log2 height | gain | outside coefficient denominator log2 |
| --- | --- | --- | --- | --- |
| 1 | 125 | 121.129 | 3.871 | 5.426 |
| 2 | 257 | 248.275 | 8.725 | 21.626 |
| 3 | 400 | 402.368 | -2.368 | 44.167 |
| 4 | 578 | 602.398 | -24.398 | 96.288 |
| 5 | 759 | 842.976 | -83.976 | 159.857 |
| 6 | 983 | 1149.382 | -166.382 | 272.897 |
| 7 | 1202 | 1492.455 | -290.455 | 402.001 |
| 8 | 1472 | 1926.795 | -454.795 | 601.767 |

These are m=3r,n=2r at the same fixed source and endpoint as the
joint filter. The whole gcd is nineteen at r=4 and one otherwise.
Every coefficient, denominator, primitive pair and both endpoint
residuals is retained in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/_index|the executable evidence]].
The table is a finite failed price test, not an asymptotic barrier to
all combined-series filters or modular relaxations.

The one-source integer consumer, native realization and full residuals
remain essential. Proving a useful price here would exclude the
specified negative-integer value of TS1; it would not prove general
two-value linear independence. No external theorem supplying that
price, no general H1 coverage, and no GE_bin or native block floor is
assumed. The negative-toll, quinary-chart and source-zero controls are
unchanged.
