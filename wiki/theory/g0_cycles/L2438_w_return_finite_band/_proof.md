---
name: theory/g0_cycles/L2438_w_return_finite_band/_proof
desc: "An ordinary W height estimate, full local phase coding, and two explicit defect cases prove the restricted finite band."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2438_w_return_finite_band/_proof

Let m,X be the least and greatest odd states, A the exponent sum,
and Lambda=A log2-K log3>0. Write q_i=k_i-1, s_i=r_i+2 and
n for the number of literal returns. Thus q_i>=1,s_i>=2 and
sum s_i=K. The exact coordinates and guards of
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915]] are

\[
 Z_i=9(h_i+1)/4,\quad Y_i=Z_i+2^{q_i}-1,\quad
 Z_{i+1}=3^{s_i}t_i,
\]

with positive odd integers t_i, 3b<=Z_i<=9b/2 and 3b<=Y_i<6b.
Each completed homogeneous block has q_i divisions by four.
These same guards imply
(s_i-1)alpha<q_i<s_i alpha+1, alpha=log_2(3/2).

## Integer endpoint height

Multiplication around the source gives
Lambda=sum log(Y_i/Z_i). For S=sum(2^(q_i)-1), therefore,
3b Lambda<S. Since alpha<3/5 and 3^5<2^8,

\[
 2^{q_i}<2(3/2)^{s_i}<2\,3^{3s_i/8}.
\]

Sort s_i decreasingly. The first j corresponding endpoints are
distinct positive integer multiples of 3^(s_(j)), all at most
T=9b/2, so 3^(s_(j))<=T/j. This is the ordinary-source input;
positive rational endpoint quotients do not suffice. Integration gives

\[
 S<2T^{3/8}\sum_{j=1}^n j^{-3/8}
   \le\frac{16}{5}T^{3/8}n^{5/8}.
\]

Combining and taking eighth powers yields

\[
 b^5\Lambda^8<(16/15)^8(9/2)^3n^5<3^5n^5.
\]

Since X<4b and K>=2n,

\[
 X<6K\Lambda^{-8/5}.                              \tag{1}
\]

There is no gcd, frequency or small-defect hypothesis in (1).

## Complete phase language

There is no reset wrap in [3b,6b). On any bulk window of length L<=K,
the phase lifts have the form theta+j alpha+e_j, with nondecreasing
errors of range at most Lambda/log2. If

\[
 \Lambda/\log2<\min_{1\le d\le L}\|d\alpha\|,     \tag{2}
\]

at most one pure floor threshold lies across that error interval.
Choosing its appropriate side realizes the whole floor vector by one
shifted pure phase. Hence there are at most L+1 mechanical factors.

A W reset starts just after a division-by-four row, and consecutive
starts are never adjacent because s>=2. At H=1 the only possible
hole is 3, whose orbit 3,5,1 never returns, so a source has H>=2.
Its odd terminal coordinate Z' cannot equal the even number 9b/2.
Thus the division-by-two predecessor 2Z'/3 lies below 3b, whereas
the division-by-four predecessor 4Z'/3 lies in [4b,6b). The final
homogeneous row must divide by four. A mechanical word of slope
1/2<alpha<3/5 has no UU
and no three consecutive division-by-four letters. If a factor has
d division-by-four letters and r such runs, its independent reset
subsets number

\[
 2^{2r-d}3^{d-r}=(4/3)^r(3/2)^d.
\]

Using r<=L-d+1 and d<=alpha L+1 bounds this by (3/2)B^L,
where B=(4/3)(9/8)^alpha. In particular
B^15<(4/3)^15(9/8)^9=216<243, so B<3^(1/3).

For a physical window of length l, retain the bulk window from two
positions before its start through one position before its end. Its
length is L=l+1: an exit at p has its preceding terminal row at p-2.
All but the last visible exit have their next exit visible, so q is
recovered by the intervening division-by-four count. The last exit
has at most H+3 labels, since 2^k<=3x+1<2^(H+4). The unmarked
window is the all-one word. Both partial boundary runs and the cyclic
seam are thus counted. Under (2),

\[
 p(l)\le\tfrac32(l+2)(H+3)B^{l+1}.              \tag{3}
\]

Take l=floor(log_3 X)+1. Then 3^l>X and (3) implies

\[
 p(l)<4(H+3)(l+2)X^{1/3}.                       \tag{4}
\]

Two equal physical contexts have distinct terminal ordinary integers
whose difference is divisible by 3^l. Hence p(l)<K contradicts
primitivity. No normalized alias is assumed absent in this argument.

## The explicit defect cases

Let 2^d<=K<2^(d+1), d>=512. If Lambda>=K^(-1/4), (1) gives
X<6K^(7/5). Without any phase restriction, weight two choices for
each completed exit and keep the final label. The separated-mark
recurrence is f_0=1,f_1=3,f_l=f_(l-1)+2f_(l-2), so
f_l=(4*2^l-(-1)^l)/3<2^(l+1) and
p(l)<=1+(H+3)(f_l-1)/2< (H+3)2^l.
Thus p(l)<2(H+3)X^(2/3)<8(H+3)K^(14/15).
Here H+3<=log_2 X+2<8+2d. It suffices that

\[
 2^{45}(8+2d)^{15}<2^d.                          \tag{5}
\]

At d=512 the left exponent is less than 45+165<512; the ratio
of successive linear brackets to power 15 is below two there and
decreases. This excludes the entire large-defect case for K>=2^512,
without a continued-fraction premise.

Now suppose K<2^327680 and Lambda<K^(-1/4). The
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|retained
continued-fraction certificate]] supplies every required successor
digit below 2^32 through denominator (5/2)2^327680. With C=2^32+2,
the convergent bound and Legendre's contrapositive imply

\[
 \Lambda>\frac{\log2}{CK}>\frac{2^{-33}}K,
 \qquad \|t\alpha\|>\frac1{Ct}                 \tag{6}
\]

for every small denominator t used below. Reduction of A/K only
strengthens the first inequality: K/q^2>=1/K for q<=K. The
certificate fixes both parity classes of digits, so the second
inequality uses approximations from either side, not only upper ones.

Equation (1) gives X<2^56 K^(13/5). Both H+3 and l+2 are below
Q_d=60+3(d+1); in particular L<K. Since log2>2/3, (2) follows from

\[
 \tfrac32 C Q_d<2^{d/4}.                         \tag{7}
\]

The exact fourth-power comparison holds at d=512 and propagates
because ((Q_d+3)/Q_d)^4<2, with a decreasing ratio. The consumed
L values are far inside the certificate's denominator cap. Equations
(4) and (6) now give p(l)<4Q_d^2 2^(56/3)K^(13/15), which is
below K if

\[
 2^{310}Q_d^{30}<2^{2d}.                         \tag{8}
\]

At d=512, Q_d=1599<2^11 and 310+330<1024. The adjacent-bracket
ratio to power 30 is below four and decreases. This proves (8)
through the required band. Every base and propagation comparison
is retained as an exact integer check in the shared evidence.

## Exact remaining scope

K<2^512 remains open for the unrestricted W class. L2431's
large-exit exclusion and L2432's short-return frequency restriction
do not close this small range for every W word. At K>=2^327680
only the case Lambda<K^(-1/4) remains from this argument. Under
(2), equations (1) and (4) merely force
Lambda^(8/5)<384(H+3)^3(l+2)^3/K^2, not a contradiction with the
available general lower bound. No further finite cutoff is asserted.
