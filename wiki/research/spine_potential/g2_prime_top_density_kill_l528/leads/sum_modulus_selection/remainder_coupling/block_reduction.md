---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/block_reduction
title: Paying long block delays in original coefficients
desc: |
  An even block substitution admits an integral retraction onto a smaller
  staggered remainder lattice. Its long delays have a reduced determinant
  cost, yielding a rate below five when the block length is at least the
  logarithm of the smaller order. Bounded block lengths still need reduction.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Paying long block delays in original coefficients

***

This is an elementary author argument by Plasma AI. It attempts to repair
the [delayed-character failure](phase_delay.md) by pricing the delay and
the determinant together. The result is an exact reduction and an original
height bound for the specified block class. It does not classify all sources
or prove the source-uniform selector.

## Actual jumps under an even block substitution

Let k=2l>=2, s>=2, and suppose the base signs b have an actual difference
jump after 2s-2 terms, with old normalized connection C of degree and order
s-1 over F_p. Center its coefficients, for p in {5,23}. Set

```text
Y=X^k,        S_k=1+X+...+X^(k-1),
a_j=b_(floor(j/k)+1),
G_b(Y)=(1-Y)C(Y),        G_a(X)=(1-X)C(X^k),
n=k(2s-2)+k-2,          r=k(s-1)+l.
```

The original generating functions and difference series satisfy

```text
F_a=S_k(F_b(Y)-b_0)/Y,        D_a=X^(k-2) D_b(Y).       (1)
```

The factor X^(k-2) is essential: omitting it misidentifies the actual jump
when k>2. If C D_b=P modulo Y^(2s-2), the substituted pair is
(C(X^k),X^(k-2)P(X^k)). Over F_p it is coprime, since C(0)=1 and
the old pair is coprime. Its denominator has degree L=k(s-1), and its
numerator has degree at most L-2. It matches n=2L+k-2 terms.
Any connection of order less than L would give a cross polynomial of
degree less than 2L, vanishing modulo X^n. This would force C(X^k) to
divide that smaller connection, a contradiction. The next discrepancy
is the old nonzero discrepancy. Thus n is an actual jump, the old order
is L, and the post order is L+k-1. The canonical chart has

```text
e=L+1<=r,           deg V<=ks-1,          pivot offset=1. (2)
```

All these statements use the modular prefix recurrence, not an assumed
exact rational recurrence of the integer signs. The canonical p-unit
pivot proves both original same-prime ranks by the
[construction argument](construction.md). Complexity surplus and the
low-score condition, when required by a consumer, remain separate
qualifications of the particular window.

## A complete retraction across a block of remainder coordinates

Write Q=sum_(t=0)^(k-1) X^t Q_t(Y), and likewise for R,V. The coefficient
of X^t in this decomposition of S_k Q is

```text
P_t=sum_(j<=t) Q_j + Y sum_(j>t) Q_j
   =sum_(j<=t) R_j + Y sum_(j>t) R_j-G_b V_t.            (3)
```

Every P_t has value Q(1) at Y=1. The original order interval is

```text
2r+1=k(2s-1)+1,             3r=k(3s-2)+l.
```

Using (1), its equations become [P_t F_b]_j=0 on the following exact
intervals:

| Phase t | Interval for j |
| --- | --- |
| 0 | 2s+1,...,3s-1 |
| 1,...,l | 2s,...,3s-1 |
| l+1,...,k-1 | 2s,...,3s-2 |

The subtracted term b_0 P_t has degree at most 2s-1 and therefore
contributes to none of these equations. In particular the phase t=l
sees the largest interval. Define, as in the paired case,

```text
Xi_h={A=U-G_b W : deg U<=h, deg W<=s-1, U,W integral,
                         [A F_b]_j=0 for 2s<=j<=3s-1}.
```

For every m=kh+j<e with 0<=j<=l, formula (3) gives

```text
pi_l:L_m -> Xi_h,       pi_l(Q)=P_l,
iota:Xi_h -> L_(kh),    iota(A)=A(X^k).                  (4)
```

The degree restriction on j makes the remainder in P_l have degree at
most h: phases above l then have degree at most h-1. Conversely choose
R=U(X^k), V=S_k W(X^k). Their degrees obey (2), and every phase P_t
of the resulting Q=A(X^k) is A. The smaller equation intervals in the
table are contained in the largest one, so this is an integral lift.
Consequently pi_l iota is the identity and

```text
L_m=iota(Xi_h) + ker pi_l,       an internal direct sum,
chi_p(Q)=chi_p(pi_l Q),          (ker pi_l)(1)=0,
H(pi_l Q)<=k H(Q),              ||pi_l Q||_2^2<=k||Q||_2^2,
H(iota A)=H(A),                 ||iota A||_2=||A||_2.     (5)
```

Each output coefficient of pi_l is a sum of at most k different original
coefficients, and each input coefficient occurs once. This proves both
norm bounds. For every prescribed nonzero residue c, (5) gives

```text
h_c(Xi_h)/k <= h_c(L_m) <= h_c(Xi_h),
mu_c(Xi_h)/k <= mu_c(L_m) <= mu_c(Xi_h).                 (6)
```

Here h_c is minimum original height and mu_c is minimum squared norm.
The complete integral Xi_h has a p-unit square pivot of size s and rank
h+1. Its upper-diagonal coefficients [G_b F_b]_j, s+1<=j<2s,
vanish modulo p by the old recurrence, and its diagonal coefficient at
2s is the nonzero discrepancy. Thus its character is nontrivial and
these minima are finite. This is an exact whole-family reduction,
including all nonpivot variables in
L_m. It applies to the displayed half-blocks of coordinates; no assertion
is made for the other j without their additional endpoint bookkeeping.

## The quantitative compensation for a long delay

The constant-remainder subfamily Xi_0 already supplies an escaping
integer vector with

```text
H(A)<=2 s^(s/2) B^s <=2 (p-1)^s s^(3s/2),
B=||G_b||_1<=(p-1)s.                                  (7)
```

To prove (7), use its s by s pivot
T_s[i,j]=[G_b F_b]_(2s+i-j). Its entries have absolute value at most B,
its determinant D is a p-unit, and its constant-remainder right-hand
side has entries of absolute value one. Set U=D and use the adjugate
solution for W's polynomial coefficients. Hadamard's column bound gives
|D|<=s^(s/2)B^s and each adjugate numerator at most
s^(s/2)B^(s-1). Convolution with G_b therefore costs at most
s^(s/2)B^s, proving (7). Its value at one is D, so the integer vector
escapes at the same p. The lift in (4) costs nothing in height.

If k>=log_2 s, this pays the explicit rate

```text
H(iota A)<2^((9/2)r).                                  (8)
```

For s>=4 put x=log_2 s>=2 and use p-1<=22<2^(9/2).
The logarithm of (7) is less than 1+(3/2)sx+(9/2)s.
The difference between (9/2)(s-1/2)x and this expression is

```text
s(3x-9/2)-(9/4)x-1
  >=4(3x-9/2)-(9/4)x-1 >=1/2.
```

Since r=k(s-1/2), this proves (8). For s=2 use k>=2 and
2*22^2*2^3<2^(27/2). For s=3 use k>=2 and 3^3<2^5;
the logarithm of (7) is less than 22<(9/2)*5. There is no asymptotic
constant hidden in (8).

Thus a long delay of this exact type has a compensating small pivot:
the determinant cost is s log s, rather than r log r. Pricing the delay
alone would miss this improvement. No favorable reduced basis is assumed
in (7)--(8).

## The fixed-source boundary and the remaining attempt

For one fixed aperiodic source, arbitrarily large exact block lengths
anchored at its first sign are impossible. If such lengths were unbounded,
every finite initial segment would be constant, making the source constant.
Consequently (8) alone cannot supply the required unbounded levels on a
fixed source: bounded k and k>=log_2 s bound s as well.

For bounded k, (6) leaves the smaller staggered lattice Xi_h to be reduced.
A short FULL rational span in the base standard kernel is another
sufficient input for an original escape:
remove its constant coefficient by cross multiplication, divide by X,
and lift by X^k, exactly as in the
[paired transfer](phase_delay.md). A base height H gives an original
escape of height at most p(s+1)H^2. This uses the original equations,
without requiring that the transferred polynomials have an integral
remainder representation relative to a nonmonic G_b. In exponential units
this transfers rate c at s to any rate above 2c/k at r=k(s-1/2), for sufficiently
large s. A single arbitrary base escape does not supply that transverse
span or remove its constant coefficient at the stated cost. The weaker
two-vector condition q(0)u(1)-u(0)q(1)!=0 modulo p also suffices, with
height at most 2H^2, by the paired account's exact cross multiplication.
It is the concrete next transversality condition, with only two evaluations
to preserve rather than a full rational frame.

The failed step in the attempted general proof is now explicit. The two
source charges do not, by themselves, prove that every persistent expensive
character direction comes from a block substitution admitting (4).
Nor do they bound the anisotropy of Xi_h for a bounded block length.
Applying (7) at fixed k leaves log H/r of order log s/k, so it cannot
prove a rate below five eventually. These are the remaining classification
and quantitative obligations; a finite repair or a determinant product
is not substituted for either.

The next discriminating theorem would bound a paid character hit after
grouping only the coordinates that change the expensive quotient, with
its original pivot cost adjusted for any exact compression. It must cover
non-block resonances as well, or prove they have a paid alternative.
The present all-level block supplier has slack relative to the required
favorable-m, favorable-subsequence selector.

**Verification record.** Equations (1)--(8) are author proofs. Small exact
controls in the [evidence](evidence/_index.md) check the shifted jump,
all phase endpoints, complete-chart projection, integral lift and original
norms for several even block lengths. The large paired control remains a
separate fully qualified finite input. No source-uniform conclusion or
independent-review standing is asserted.
